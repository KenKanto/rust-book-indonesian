## Data Types

Setiap value di Rust punya _data type_ tertentu, yang memberi tahu Rust jenis data apa yang sedang ditentukan supaya Rust tahu cara bekerja dengan data tersebut. Kita akan melihat dua subset data type: scalar dan compound.

Ingat bahwa Rust adalah bahasa yang _statically typed_, artinya Rust harus mengetahui tipe dari semua variable saat compile time. Compiler biasanya bisa menyimpulkan tipe apa yang ingin kita gunakan berdasarkan value dan cara kita memakainya. Dalam kasus ketika banyak tipe yang mungkin, seperti saat kita mengonversi `String` ke tipe numerik menggunakan `parse` di bagian [“Comparing the Guess to the Secret Number”][comparing-the-guess-to-the-secret-number]<!-- ignore --> di Bab 2, kita harus menambahkan type annotation, seperti ini:

```rust
let guess: u32 = "42".parse().expect("Not a number!");
```

Kalau kita tidak menambahkan type annotation `: u32` seperti yang ditunjukkan pada kode sebelumnya, Rust akan menampilkan error berikut, yang berarti compiler butuh informasi lebih dari kita untuk mengetahui tipe mana yang ingin kita gunakan:

```console
{{#include ../listings/ch03-common-programming-concepts/output-only-01-no-type-annotations/output.txt}}
```

Kamu akan melihat type annotation yang berbeda untuk data type lainnya.

### Scalar Types

Tipe _scalar_ merepresentasikan satu value tunggal. Rust punya empat tipe scalar utama: integer, floating-point number, Boolean, dan character. Kamu mungkin mengenalinya dari bahasa pemrograman lain. Mari kita langsung lihat bagaimana mereka bekerja di Rust.

#### Integer Types

Sebuah _integer_ adalah angka tanpa komponen pecahan. Kita menggunakan satu tipe integer di Bab 2, yaitu tipe `u32`. Deklarasi tipe ini menunjukkan bahwa value yang terkait dengannya harus berupa unsigned integer (tipe signed integer dimulai dengan `i` bukan `u`) yang memakan ruang 32 bit. Tabel 3-1 menunjukkan tipe integer bawaan di Rust. Kita bisa menggunakan varian mana pun dari ini untuk mendeklarasikan tipe dari sebuah nilai integer.

<span class="caption">Tabel 3-1: Integer Types di Rust</span>

| Length  | Signed  | Unsigned |
| ------- | ------- | -------- |
| 8-bit   | `i8`    | `u8`     |
| 16-bit  | `i16`   | `u16`    |
| 32-bit  | `i32`   | `u32`    |
| 64-bit  | `i64`   | `u64`    |
| 128-bit | `i128`  | `u128`   |
| Architecture-dependent | `isize` | `usize`  |

Setiap varian bisa berupa signed atau unsigned dan punya ukuran yang eksplisit. _Signed_ dan _unsigned_ merujuk pada apakah angka tersebut mungkin bernilai negatif—dengan kata lain, apakah angka tersebut perlu memiliki tanda (signed) atau apakah angka tersebut hanya akan selalu positif sehingga bisa direpresentasikan tanpa tanda (unsigned). Ini seperti menulis angka di kertas: ketika tandanya penting, sebuah angka ditulis dengan tanda plus atau minus; namun, ketika aman untuk mengasumsikan angkanya positif, angka tersebut ditulis tanpa tanda. Angka signed disimpan menggunakan representasi [two’s complement][twos-complement]<!-- ignore -->.

Setiap varian signed bisa menyimpan angka dari −(2<sup>n − 1</sup>) sampai 2<sup>n − 1</sup> − 1 inklusif, di mana _n_ adalah jumlah bit yang digunakan varian tersebut. Jadi, sebuah `i8` bisa menyimpan angka dari −(2<sup>7</sup>) sampai 2<sup>7</sup> − 1, yang sama dengan −128 sampai 127. Varian unsigned bisa menyimpan angka dari 0 sampai 2<sup>n</sup> − 1, jadi sebuah `u8` bisa menyimpan angka dari 0 sampai 2<sup>8</sup> − 1, yang sama dengan 0 sampai 255.

Selain itu, tipe `isize` dan `usize` bergantung pada arsitektur komputer tempat program kamu berjalan: 64 bit jika kamu berada di arsitektur 64-bit dan 32 bit jika kamu berada di arsitektur 32-bit.

Kamu bisa menulis integer literal dalam bentuk apa pun yang ditunjukkan di Tabel 3-2. Perhatikan bahwa number literal yang bisa berupa beberapa tipe numerik memperbolehkan type suffix, seperti `57u8`, untuk menandakan tipenya. Number literal juga bisa menggunakan `_` sebagai pemisah visual untuk membuat angka lebih mudah dibaca, seperti `1_000`, yang akan memiliki value yang sama seperti jika kamu menuliskan `1000`.

<span class="caption">Tabel 3-2: Integer Literals di Rust</span>

| Number literals  | Example       |
| ---------------- | ------------- |
| Decimal          | `98_222`      |
| Hex              | `0xff`        |
| Octal            | `0o77`        |
| Binary           | `0b1111_0000` |
| Byte (`u8` only) | `b'A'`        |

Jadi bagaimana kamu tahu tipe integer mana yang harus digunakan? Kalau kamu tidak yakin, default dari Rust umumnya adalah tempat yang baik untuk memulai: tipe integer default-nya adalah `i32`. Situasi utama di mana kamu akan menggunakan `isize` atau `usize` adalah saat mengindeks semacam collection.

> ##### Integer Overflow
>
> Katakanlah kamu punya variable bertipe `u8` yang bisa menampung nilai antara 0 dan 255. Kalau kamu mencoba mengubah variable tersebut ke nilai di luar rentang itu, seperti 256, _integer overflow_ akan terjadi, yang bisa menghasilkan salah satu dari dua perilaku. Saat kamu mengompilasi dalam debug mode, Rust menyertakan pengecekan integer overflow yang menyebabkan program kamu _panic_ saat runtime jika perilaku ini terjadi. Rust menggunakan istilah _panicking_ ketika sebuah program keluar dengan error; kita akan membahas panic lebih dalam di bagian [“Unrecoverable Errors with `panic!`”][unrecoverable-errors-with-panic]<!-- ignore --> di Bab 9.
>
> Saat kamu mengompilasi dalam release mode dengan flag `--release`, Rust _tidak_ menyertakan pengecekan integer overflow yang menyebabkan panic. Sebagai gantinya, jika overflow terjadi, Rust melakukan _two’s complement wrapping_. Singkatnya, nilai yang lebih besar dari nilai maksimum yang bisa ditampung tipe tersebut “berputar kembali” ke nilai minimum yang bisa ditampung tipe tersebut. Dalam kasus `u8`, nilai 256 menjadi 0, nilai 257 menjadi 1, dan seterusnya. Program tidak akan panic, tetapi variable tersebut akan memiliki nilai yang mungkin bukan yang kamu harapkan. Mengandalkan perilaku wrapping dari integer overflow dianggap sebuah error.
>
> Untuk secara eksplisit menangani kemungkinan overflow, kamu bisa menggunakan keluarga method berikut yang disediakan standard library untuk tipe numerik primitif:
>
> - Wrap di semua mode kompilasi dengan method `wrapping_*`, seperti `wrapping_add`.
> - Mengembalikan value `None` jika terjadi overflow dengan method `checked_*`.
> - Mengembalikan value dan Boolean yang menunjukkan apakah terjadi overflow dengan method `overflowing_*`.
> - Saturate pada nilai minimum atau maksimum value tersebut dengan method `saturating_*`.

#### Floating-Point Types

Rust juga punya dua tipe primitif untuk _floating-point number_, yaitu angka dengan titik desimal. Tipe floating-point di Rust adalah `f32` dan `f64`, yang masing-masing berukuran 32 bit dan 64 bit. Tipe default-nya adalah `f64` karena pada CPU modern, kecepatannya kira-kira sama dengan `f32` tetapi mampu memberikan presisi lebih. Semua tipe floating-point adalah signed.

Berikut contoh yang menunjukkan floating-point number beraksi:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-06-floating-point/src/main.rs}}
```

Floating-point number direpresentasikan sesuai standar IEEE-754.

#### Numeric Operations

Rust mendukung operasi matematika dasar yang kamu harapkan untuk semua tipe angka: penjumlahan, pengurangan, perkalian, pembagian, dan remainder. Pembagian integer memotong ke arah nol ke integer terdekat. Kode berikut menunjukkan bagaimana kamu menggunakan setiap operasi numerik dalam statement `let`:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-07-numeric-operations/src/main.rs}}
```

Setiap expression dalam statement ini menggunakan operator matematika dan dievaluasi menjadi satu value, yang kemudian diikat ke sebuah variable. [Appendix B][appendix_b]<!-- ignore --> berisi daftar semua operator yang disediakan Rust.

#### The Boolean Type

Seperti di sebagian besar bahasa pemrograman lain, tipe Boolean di Rust punya dua kemungkinan value: `true` dan `false`. Boolean berukuran satu byte. Tipe Boolean di Rust ditentukan menggunakan `bool`. Contohnya:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-08-boolean/src/main.rs}}
```

Cara utama menggunakan value Boolean adalah melalui conditional, seperti expression `if`. Kita akan membahas bagaimana expression `if` bekerja di Rust di bagian [“Control Flow”][control-flow]<!-- ignore -->.

#### The Character Type

Tipe `char` di Rust adalah tipe alfabetik paling primitif dalam bahasa ini. Berikut beberapa contoh mendeklarasikan value `char`:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-09-char/src/main.rs}}
```

Perhatikan bahwa kita menentukan literal `char` dengan tanda kutip tunggal, berbeda dengan string literal yang menggunakan tanda kutip ganda. Tipe `char` di Rust berukuran 4 byte dan merepresentasikan Unicode scalar value, yang berarti bisa merepresentasikan jauh lebih banyak daripada sekadar ASCII. Huruf beraksen; karakter Tionghoa, Jepang, dan Korea; emoji; dan zero-width space semuanya adalah value `char` yang valid di Rust. Unicode scalar value berkisar dari `U+0000` sampai `U+D7FF` dan `U+E000` sampai `U+10FFFF` inklusif. Namun, “character” sebenarnya bukan konsep dalam Unicode, jadi intuisi manusia kamu tentang apa itu “character” mungkin tidak cocok dengan apa itu `char` di Rust. Kita akan membahas topik ini secara detail di [“Storing UTF-8 Encoded Text with Strings”][strings]<!-- ignore --> di Bab 8.

### Compound Types

_Compound type_ bisa mengelompokkan beberapa value ke dalam satu tipe. Rust punya dua tipe compound primitif: tuple dan array.

#### The Tuple Type

Sebuah _tuple_ adalah cara umum untuk mengelompokkan sejumlah value dengan berbagai tipe ke dalam satu compound type. Tuple punya panjang tetap: setelah dideklarasikan, mereka tidak bisa bertambah atau menyusut ukurannya.

Kita membuat tuple dengan menulis daftar value yang dipisahkan koma di dalam tanda kurung. Setiap posisi dalam tuple punya tipe, dan tipe dari value yang berbeda dalam tuple tidak harus sama. Kita telah menambahkan type annotation opsional dalam contoh ini:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-10-tuples/src/main.rs}}
```

Variable `tup` mengikat ke seluruh tuple karena tuple dianggap sebagai satu elemen compound tunggal. Untuk mengambil value individual dari sebuah tuple, kita bisa menggunakan pattern matching untuk mendestrukturisasi value tuple, seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-11-destructuring-tuples/src/main.rs}}
```

Program ini pertama-tama membuat sebuah tuple dan mengikatnya ke variable `tup`. Kemudian menggunakan sebuah pattern dengan `let` untuk mengambil `tup` dan mengubahnya menjadi tiga variable terpisah, `x`, `y`, dan `z`. Ini disebut _destructuring_ karena memecah tuple tunggal menjadi tiga bagian. Terakhir, program mencetak value dari `y`, yaitu `6.4`.

Kita juga bisa mengakses elemen tuple secara langsung dengan menggunakan titik (`.`) diikuti oleh indeks dari value yang ingin kita akses. Contohnya:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-12-tuple-indexing/src/main.rs}}
```

Program ini membuat tuple `x` dan kemudian mengakses setiap elemen tuple menggunakan indeksnya masing-masing. Seperti di sebagian besar bahasa pemrograman, indeks pertama dalam tuple adalah 0.

Tuple tanpa value apa pun punya nama khusus, yaitu _unit_. Value ini dan tipe yang sesuai keduanya ditulis `()` dan merepresentasikan value kosong atau return type kosong. Expression secara implisit mengembalikan value unit jika mereka tidak mengembalikan value lain.

#### The Array Type

Cara lain untuk memiliki collection berisi banyak value adalah dengan _array_. Berbeda dengan tuple, setiap elemen array harus memiliki tipe yang sama. Berbeda dengan array di beberapa bahasa lain, array di Rust punya panjang tetap.

Kita menulis value dalam array sebagai daftar yang dipisahkan koma di dalam tanda kurung siku:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-13-arrays/src/main.rs}}
```

Array berguna ketika kamu ingin data kamu dialokasikan di stack, sama seperti tipe lain yang telah kita lihat sejauh ini, bukan di heap (kita akan membahas stack dan heap lebih lanjut di [Bab 4][stack-and-heap]<!-- ignore -->) atau ketika kamu ingin memastikan bahwa kamu selalu memiliki jumlah elemen yang tetap. Namun, array tidak sefleksibel tipe vector. Vector adalah tipe collection serupa yang disediakan standard library yang _diperbolehkan_ bertambah atau menyusut ukurannya karena isinya berada di heap. Kalau kamu tidak yakin apakah harus menggunakan array atau vector, kemungkinan besar kamu harus menggunakan vector. [Bab 8][vectors]<!-- ignore --> membahas vector lebih detail.

Namun, array lebih berguna ketika kamu tahu jumlah elemennya tidak perlu berubah. Misalnya, jika kamu menggunakan nama-nama bulan dalam sebuah program, kamu mungkin akan menggunakan array daripada vector karena kamu tahu array tersebut akan selalu berisi 12 elemen:

```rust
let months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"];
```

Kamu menulis tipe array menggunakan tanda kurung siku dengan tipe dari setiap elemen, sebuah titik koma, dan kemudian jumlah elemen dalam array, seperti ini:

```rust
let a: [i32; 5] = [1, 2, 3, 4, 5];
```

Di sini, `i32` adalah tipe dari setiap elemen. Setelah titik koma, angka `5` menunjukkan bahwa array berisi lima elemen.

Kamu juga bisa menginisialisasi array agar berisi value yang sama untuk setiap elemen dengan menentukan value awal, diikuti titik koma, dan kemudian panjang array di dalam tanda kurung siku, seperti yang ditunjukkan di sini:

```rust
let a = [3; 5];
```

Array bernama `a` akan berisi `5` elemen yang semuanya akan diatur ke value `3` pada awalnya. Ini sama dengan menulis `let a = [3, 3, 3, 3, 3];` tetapi dengan cara yang lebih ringkas.

<!-- Old headings. Do not remove or links may break. -->
<a id="accessing-array-elements"></a>

#### Array Element Access

Array adalah satu potongan memori dengan ukuran tetap yang diketahui yang bisa dialokasikan di stack. Kamu bisa mengakses elemen array menggunakan indexing, seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-14-array-indexing/src/main.rs}}
```

Dalam contoh ini, variable bernama `first` akan mendapatkan value `1` karena itulah value pada indeks `[0]` dalam array. Variable bernama `second` akan mendapatkan value `2` dari indeks `[1]` dalam array.

#### Invalid Array Element Access

Mari kita lihat apa yang terjadi jika kamu mencoba mengakses elemen array yang melewati akhir array. Katakanlah kamu menjalankan kode ini, mirip dengan guessing game di Bab 2, untuk mendapatkan indeks array dari user:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,panics
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access/src/main.rs}}
```

Kode ini berhasil dikompilasi. Jika kamu menjalankan kode ini menggunakan `cargo run` dan memasukkan `0`, `1`, `2`, `3`, atau `4`, program akan mencetak value yang sesuai pada indeks tersebut dalam array. Jika kamu malah memasukkan angka yang melewati akhir array, seperti `10`, kamu akan melihat output seperti ini:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-15-invalid-array-access
cargo run
10
-->

```console
thread 'main' panicked at src/main.rs:19:19:
index out of bounds: the len is 5 but the index is 10
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Program tersebut menghasilkan runtime error pada titik penggunaan value yang tidak valid dalam operasi indexing. Program keluar dengan pesan error dan tidak mengeksekusi statement `println!` terakhir. Ketika kamu mencoba mengakses elemen menggunakan indexing, Rust akan memeriksa bahwa indeks yang kamu tentukan kurang dari panjang array. Jika indeks lebih besar dari atau sama dengan panjangnya, Rust akan panic. Pengecekan ini harus terjadi saat runtime, terutama dalam kasus ini, karena compiler tidak mungkin mengetahui value apa yang akan dimasukkan user ketika mereka menjalankan kode nanti.

Ini adalah contoh prinsip memory safety Rust dalam aksi. Di banyak bahasa low-level, pengecekan semacam ini tidak dilakukan, dan ketika kamu memberikan indeks yang salah, memori yang tidak valid bisa diakses. Rust melindungi kamu dari error semacam ini dengan segera keluar alih-alih membiarkan akses memori tersebut dan melanjutkan. Bab 9 membahas lebih banyak tentang error handling di Rust dan bagaimana kamu bisa menulis kode yang mudah dibaca dan aman yang tidak panic maupun membiarkan akses memori yang tidak valid.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[twos-complement]: https://en.wikipedia.org/wiki/Two%27s_complement
[control-flow]: ch03-05-control-flow.html#control-flow
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[stack-and-heap]: ch04-01-what-is-ownership.html#the-stack-and-the-heap
[vectors]: ch08-01-vectors.html
[unrecoverable-errors-with-panic]: ch09-01-unrecoverable-errors-with-panic.html
[appendix_b]: appendix-02-operators.md
