## Concise Control Flow with `if let` and `let...else`

Sintaks `if let` memungkinkanmu menggabungkan `if` dan `let` menjadi cara yang lebih ringkas untuk menangani nilai yang cocok dengan satu pattern sambil mengabaikan sisanya. Perhatikan program di Listing 6-6 yang melakukan match pada nilai `Option<u8>` di variabel `config_max` tetapi hanya ingin menjalankan kode jika nilainya adalah varian `Some`.

<Listing number="6-6" caption="Sebuah `match` yang hanya peduli untuk menjalankan kode ketika nilainya adalah `Some`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-06/src/main.rs:here}}
```

</Listing>

Jika nilainya adalah `Some`, kita mencetak nilai di varian `Some` dengan mengikat nilai tersebut ke variabel `max` di pattern. Kita tidak ingin melakukan apa pun dengan nilai `None`. Untuk memenuhi ekspresi `match`, kita harus menambahkan `_ => ()` setelah memproses hanya satu varian, yang merupakan boilerplate code yang menjengkelkan untuk ditambahkan.

Sebagai gantinya, kita bisa menulisnya dengan cara yang lebih singkat menggunakan `if let`. Kode berikut berperilaku sama seperti `match` di Listing 6-6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-12-if-let/src/main.rs:here}}
```

Sintaks `if let` mengambil sebuah pattern dan sebuah ekspresi yang dipisahkan oleh tanda sama dengan. Ini bekerja dengan cara yang sama seperti `match`, di mana ekspresi diberikan ke `match` dan pattern adalah arm pertamanya. Dalam kasus ini, pattern-nya adalah `Some(max)`, dan `max` terikat ke nilai di dalam `Some`. Kita kemudian bisa menggunakan `max` di body blok `if let` dengan cara yang sama seperti kita menggunakan `max` di arm `match` yang sesuai. Kode di blok `if let` hanya berjalan jika nilainya cocok dengan pattern.

Menggunakan `if let` berarti lebih sedikit mengetik, lebih sedikit indentasi, dan lebih sedikit boilerplate code. Namun, kamu kehilangan pemeriksaan menyeluruh yang dipaksakan `match` yang memastikan kamu tidak lupa menangani kasus apa pun. Memilih antara `match` dan `if let` bergantung pada apa yang kamu lakukan dalam situasi tertentu dan apakah mendapatkan keringkasan adalah trade-off yang tepat untuk kehilangan pemeriksaan menyeluruh.

Dengan kata lain, kamu bisa menganggap `if let` sebagai syntax sugar untuk sebuah `match` yang menjalankan kode ketika nilainya cocok dengan satu pattern lalu mengabaikan semua nilai lainnya.

Kita bisa menyertakan `else` dengan `if let`. Blok kode yang menyertai `else` sama dengan blok kode yang akan menyertai kasus `_` dalam ekspresi `match` yang setara dengan `if let` dan `else`. Ingat kembali definisi enum `Coin` di Listing 6-4, di mana varian `Quarter` juga menyimpan nilai `UsState`. Jika kita ingin menghitung semua koin non-quarter yang kita lihat sambil juga mengumumkan state dari quarter, kita bisa melakukannya dengan ekspresi `match`, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-13-count-and-announce-match/src/main.rs:here}}
```

Atau kita bisa menggunakan ekspresi `if let` dan `else`, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-14-count-and-announce-if-let-else/src/main.rs:here}}
```

## Staying on the “Happy Path” with `let...else`

Pattern yang umum adalah melakukan beberapa komputasi ketika sebuah nilai ada dan mengembalikan nilai default jika tidak. Melanjutkan contoh kita tentang koin dengan nilai `UsState`, jika kita ingin mengatakan sesuatu yang lucu tergantung pada seberapa tua state pada quarter tersebut, kita mungkin memperkenalkan sebuah method pada `UsState` untuk memeriksa usia sebuah state, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:state}}
```

Kemudian, kita mungkin menggunakan `if let` untuk melakukan match pada tipe koin, memperkenalkan variabel `state` di dalam body kondisi, seperti di Listing 6-7.

<Listing number="6-7" caption="Memeriksa apakah sebuah state sudah ada pada tahun 1900 dengan menggunakan kondisional yang bersarang di dalam `if let`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-07/src/main.rs:describe}}
```

</Listing>

Itu menyelesaikan pekerjaannya, tetapi itu telah mendorong pekerjaan ke dalam body statement `if let`, dan jika pekerjaan yang harus dilakukan lebih rumit, mungkin akan sulit untuk mengikuti dengan tepat bagaimana cabang-cabang tingkat atas saling berhubungan. Kita juga bisa memanfaatkan fakta bahwa ekspresi menghasilkan sebuah nilai baik untuk menghasilkan `state` dari `if let` atau untuk return lebih awal, seperti di Listing 6-8. (Kamu juga bisa melakukan hal serupa dengan `match`.)

<Listing number="6-8" caption="Menggunakan `if let` untuk menghasilkan sebuah nilai atau return lebih awal">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-08/src/main.rs:describe}}
```

</Listing>

Ini agak menjengkelkan untuk diikuti dengan caranya sendiri, sih! Satu cabang dari `if let` menghasilkan sebuah nilai, dan cabang lainnya return dari function sepenuhnya.

Untuk membuat pattern umum ini lebih enak diekspresikan, Rust memiliki `let...else`. Sintaks `let...else` mengambil sebuah pattern di sisi kiri dan sebuah ekspresi di sisi kanan, sangat mirip dengan `if let`, tetapi tidak memiliki cabang `if`, hanya cabang `else`. Jika pattern cocok, ia akan mengikat nilai dari pattern di scope luar. Jika pattern _tidak_ cocok, program akan mengalir ke arm `else`, yang harus return dari function.

Di Listing 6-9, kamu bisa melihat bagaimana Listing 6-8 terlihat ketika menggunakan `let...else` sebagai pengganti `if let`.

<Listing number="6-9" caption="Menggunakan `let...else` untuk memperjelas alur melalui function">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-09/src/main.rs:describe}}
```

</Listing>

Perhatikan bahwa dengan cara ini ia tetap berada di “happy path” di body utama function, tanpa memiliki alur kontrol yang sangat berbeda untuk dua cabang seperti yang dilakukan `if let`.

Jika kamu memiliki situasi di mana programmu memiliki logika yang terlalu bertele-tele untuk diekspresikan menggunakan `match`, ingatlah bahwa `if let` dan `let...else` juga ada di toolbox Rust-mu.

## Ringkasan

Sekarang kita sudah membahas cara menggunakan enum untuk membuat tipe kustom yang bisa berupa salah satu dari sekumpulan nilai yang telah dienumerasi. Kita juga sudah melihat bagaimana tipe `Option<T>` dari standard library membantu kita memanfaatkan sistem tipe untuk mencegah error. Ketika nilai enum memiliki data di dalamnya, kita bisa menggunakan `match` atau `if let` untuk mengekstrak dan menggunakan nilai-nilai tersebut, tergantung berapa banyak kasus yang perlu kita tangani.

Program Rust kita sekarang bisa mengekspresikan konsep-konsep di domain kita menggunakan struct dan enum. Membuat tipe kustom untuk digunakan di API kita memastikan type safety: compiler akan memastikan fungsi-fungsi kita hanya menerima nilai dengan tipe yang diharapkan oleh masing-masing fungsi.

Supaya bisa menyediakan API yang tertata rapi untuk pengguna kita, mudah digunakan, dan hanya mengekspos apa yang benar-benar dibutuhkan pengguna, mari kita beralih ke module di Rust.
