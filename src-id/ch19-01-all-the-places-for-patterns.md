## Semua Tempat Pattern Bisa Digunakan

Pattern muncul di banyak tempat di Rust, dan kamu sudah sering menggunakannya tanpa sadar! Bagian ini membahas semua tempat di mana pattern valid.

### Arm `match`

Seperti yang dibahas di Bab 6, kita menggunakan pattern di arm-arm ekspresi `match`. Secara formal, ekspresi `match` didefinisikan sebagai keyword `match`, sebuah nilai untuk dicocokkan, dan satu atau lebih match arm yang terdiri dari sebuah pattern dan sebuah ekspresi untuk dijalankan jika nilainya cocok dengan pattern arm tersebut, seperti ini:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre><code>match <em>VALUE</em> {
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
    <em>PATTERN</em> => <em>EXPRESSION</em>,
}</code></pre>

Sebagai contoh, berikut adalah ekspresi `match` dari Listing 6-5 yang mencocokkan nilai `Option<i32>` di variabel `x`:

```rust,ignore
match x {
    None => None,
    Some(i) => Some(i + 1),
}
```

Pattern dalam ekspresi `match` ini adalah `None` dan `Some(i)` di sebelah kiri setiap panah.

Salah satu syarat untuk ekspresi `match` adalah ekspresi tersebut harus exhaustive dalam arti semua kemungkinan nilai dalam ekspresi `match` harus diperhitungkan. Salah satu cara untuk memastikan kamu telah mencakup setiap kemungkinan adalah dengan memiliki catch-all pattern untuk arm terakhir: Sebagai contoh, sebuah nama variabel yang mencocokkan nilai apa pun tidak akan pernah gagal dan dengan demikian mencakup setiap kasus yang tersisa.

Pattern khusus `_` akan mencocokkan apa pun, tetapi tidak pernah terikat ke sebuah variabel, jadi sering digunakan di match arm terakhir. Pattern `_` bisa berguna ketika kamu ingin mengabaikan nilai apa pun yang tidak disebutkan, misalnya. Kita akan membahas pattern `_` lebih detail di [“Ignoring Values in a Pattern”][ignoring-values-in-a-pattern]<!-- ignore --> nanti di bab ini.

### Statement `let`

Sebelum bab ini, kita hanya secara eksplisit membahas penggunaan pattern dengan `match` dan `if let`, tetapi sebenarnya kita telah menggunakan pattern di tempat lain juga, termasuk di statement `let`. Sebagai contoh, perhatikan penugasan variabel sederhana dengan `let` ini:

```rust
let x = 5;
```

Setiap kali kamu menggunakan statement `let` seperti ini, kamu telah menggunakan pattern, meskipun mungkin kamu tidak menyadarinya! Secara lebih formal, statement `let` terlihat seperti ini:

<!--
  Manually formatted rather than using Markdown intentionally: Markdown does not
  support italicizing code in the body of a block like this!
-->

<pre>
<code>let <em>PATTERN</em> = <em>EXPRESSION</em>;</code>
</pre>

Dalam statement seperti `let x = 5;` dengan nama variabel di slot PATTERN, nama variabel hanyalah bentuk pattern yang sangat sederhana. Rust membandingkan ekspresi dengan pattern dan menetapkan nama apa pun yang ditemukannya. Jadi, dalam contoh `let x = 5;`, `x` adalah sebuah pattern yang berarti “ikat apa pun yang cocok di sini ke variabel `x`.” Karena nama `x` adalah keseluruhan pattern, pattern ini secara efektif berarti “ikat semuanya ke variabel `x`, apa pun nilainya.”

Untuk melihat aspek pattern-matching dari `let` lebih jelas, perhatikan Listing 19-1, yang menggunakan pattern dengan `let` untuk mendestrukturisasi sebuah tuple.


<Listing number="19-1" caption="Using a pattern to destructure a tuple and create three variables at once">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-01/src/main.rs:here}}
```

</Listing>

Di sini, kita mencocokkan sebuah tuple dengan sebuah pattern. Rust membandingkan nilai `(1, 2, 3)` dengan pattern `(x, y, z)` dan melihat bahwa nilainya cocok dengan pattern tersebut—yaitu, ia melihat bahwa jumlah elemennya sama di keduanya—sehingga Rust mengikat `1` ke `x`, `2` ke `y`, dan `3` ke `z`. Kamu bisa membayangkan pattern tuple ini sebagai tiga pattern variabel individual yang bersarang di dalamnya.

Jika jumlah elemen dalam pattern tidak cocok dengan jumlah elemen dalam tuple, keseluruhan tipe tidak akan cocok dan kita akan mendapatkan error compiler. Sebagai contoh, Listing 19-2 menunjukkan upaya untuk mendestrukturisasi tuple dengan tiga elemen menjadi dua variabel, yang tidak akan berhasil.

<Listing number="19-2" caption="Incorrectly constructing a pattern whose variables don’t match the number of elements in the tuple">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-02/src/main.rs:here}}
```

</Listing>

Mencoba meng-compile kode ini menghasilkan type error ini:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-02/output.txt}}
```

Untuk memperbaiki error tersebut, kita bisa mengabaikan satu atau lebih nilai dalam tuple menggunakan `_` atau `..`, seperti yang akan kamu lihat di bagian [“Ignoring Values in a Pattern”][ignoring-values-in-a-pattern]<!-- ignore -->. Jika masalahnya adalah kita memiliki terlalu banyak variabel dalam pattern, solusinya adalah membuat tipenya cocok dengan menghapus variabel sehingga jumlah variabel sama dengan jumlah elemen dalam tuple.

### Ekspresi `if let` Bersyarat

Di Bab 6, kita membahas cara menggunakan ekspresi `if let` terutama sebagai cara yang lebih singkat untuk menulis padanan dari `match` yang hanya mencocokkan satu kasus. Secara opsional, `if let` bisa memiliki `else` yang sesuai berisi kode untuk dijalankan jika pattern di `if let` tidak cocok.

Listing 19-3 menunjukkan bahwa kita juga bisa mencampur dan mencocokkan ekspresi `if let`, `else if`, dan `else if let`. Melakukan hal ini memberi kita lebih banyak fleksibilitas daripada ekspresi `match` di mana kita hanya bisa mengekspresikan satu nilai untuk dibandingkan dengan pattern. Selain itu, Rust tidak mengharuskan kondisi-kondisi dalam rangkaian arm `if let`, `else if`, dan `else if let` saling berhubungan.

Kode di Listing 19-3 menentukan warna apa yang akan dibuat untuk background-mu berdasarkan serangkaian pemeriksaan untuk beberapa kondisi. Untuk contoh ini, kita telah membuat variabel dengan nilai hardcoded yang mungkin diterima program nyata dari input pengguna.

<Listing number="19-3" file-name="src/main.rs" caption="Mixing `if let`, `else if`, `else if let`, and `else`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-03/src/main.rs}}
```

</Listing>

Jika pengguna menentukan warna favorit, warna itu digunakan sebagai background. Jika tidak ada warna favorit yang ditentukan dan hari ini adalah hari Selasa, warna background-nya hijau. Jika tidak, jika pengguna menentukan usia mereka sebagai string dan kita bisa mem-parse-nya sebagai angka dengan berhasil, warnanya adalah ungu atau oranye tergantung pada nilai angkanya. Jika tidak ada kondisi ini yang berlaku, warna background-nya biru.

Struktur bersyarat ini memungkinkan kita mendukung kebutuhan yang kompleks. Dengan nilai hardcoded yang kita miliki di sini, contoh ini akan mencetak `Using purple as the background color`.

Kamu bisa melihat bahwa `if let` juga bisa memperkenalkan variabel baru yang men-shadow variabel yang sudah ada dengan cara yang sama seperti arm `match`: Baris `if let Ok(age) = age` memperkenalkan variabel `age` baru yang berisi nilai di dalam varian `Ok`, men-shadow variabel `age` yang sudah ada. Ini berarti kita perlu menempatkan kondisi `if age > 30` di dalam blok tersebut: Kita tidak bisa menggabungkan kedua kondisi ini menjadi `if let Ok(age) = age && age > 30`. `age` baru yang ingin kita bandingkan dengan 30 belum valid sampai scope baru dimulai dengan kurung kurawal.

Kekurangan menggunakan ekspresi `if let` adalah compiler tidak memeriksa exhaustiveness, sedangkan dengan ekspresi `match` ia memeriksanya. Jika kita menghilangkan blok `else` terakhir dan karena itu melewatkan penanganan beberapa kasus, compiler tidak akan memperingatkan kita tentang kemungkinan bug logika tersebut.

### Loop Bersyarat `while let`

Mirip dalam konstruksinya dengan `if let`, loop bersyarat `while let` memungkinkan loop `while` berjalan selama sebuah pattern terus cocok. Di Listing 19-4, kita menunjukkan loop `while let` yang menunggu pesan yang dikirim antar thread, tetapi dalam kasus ini memeriksa `Result` alih-alih `Option`.

<Listing number="19-4" caption="Using a `while let` loop to print values for as long as `rx.recv()` returns `Ok`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-04/src/main.rs:here}}
```

</Listing>

Contoh ini mencetak `1`, `2`, lalu `3`. Method `recv` mengambil pesan pertama dari sisi receiver channel dan mengembalikan `Ok(value)`. Ketika kita pertama kali melihat `recv` di Bab 16, kita langsung meng-unwrap error-nya, atau kita berinteraksi dengannya sebagai iterator menggunakan loop `for`. Namun, seperti yang ditunjukkan Listing 19-4, kita juga bisa menggunakan `while let`, karena method `recv` mengembalikan `Ok` setiap kali sebuah pesan tiba, selama sender masih ada, dan kemudian menghasilkan `Err` setelah sisi sender terputus.

### Loop `for`

Dalam loop `for`, nilai yang langsung mengikuti keyword `for` adalah sebuah pattern. Sebagai contoh, dalam `for x in y`, `x` adalah pattern-nya. Listing 19-5 mendemonstrasikan cara menggunakan pattern dalam loop `for` untuk mendestrukturisasi, atau memecah, sebuah tuple sebagai bagian dari loop `for`.


<Listing number="19-5" caption="Using a pattern in a `for` loop to destructure a tuple">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-05/src/main.rs:here}}
```

</Listing>

Kode di Listing 19-5 akan mencetak yang berikut:


```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-05/output.txt}}
```

Kita mengadaptasi sebuah iterator menggunakan method `enumerate` sehingga ia menghasilkan sebuah nilai dan indeks untuk nilai tersebut, ditempatkan ke dalam sebuah tuple. Nilai pertama yang dihasilkan adalah tuple `(0, 'a')`. Ketika nilai ini dicocokkan dengan pattern `(index, value)`, index akan bernilai `0` dan value akan bernilai `'a'`, mencetak baris pertama dari output.


### Parameter Function

Parameter function juga bisa berupa pattern. Kode di Listing 19-6, yang mendeklarasikan function bernama `foo` yang mengambil satu parameter bernama `x` bertipe `i32`, seharusnya sekarang sudah terlihat familiar.

<Listing number="19-6" caption="A function signature using patterns in the parameters">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-06/src/main.rs:here}}
```

</Listing>

Bagian `x` adalah sebuah pattern! Seperti yang kita lakukan dengan `let`, kita bisa mencocokkan sebuah tuple di argumen function dengan pattern. Listing 19-7 memecah nilai-nilai dalam sebuah tuple saat kita meneruskannya ke sebuah function.

<Listing number="19-7" file-name="src/main.rs" caption="A function with parameters that destructure a tuple">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-07/src/main.rs}}
```

</Listing>

Kode ini mencetak `Current location: (3, 5)`. Nilai `&(3, 5)` cocok dengan pattern `&(x, y)`, jadi `x` adalah nilai `3` dan `y` adalah nilai `5`.

Kita juga bisa menggunakan pattern di daftar parameter closure dengan cara yang sama seperti di daftar parameter function karena closure mirip dengan function, seperti yang dibahas di Bab 13.

Pada titik ini, kamu telah melihat beberapa cara menggunakan pattern, tetapi pattern tidak bekerja sama di setiap tempat kita bisa menggunakannya. Di beberapa tempat, pattern harus irrefutable; dalam keadaan lain, pattern bisa refutable. Kita akan membahas dua konsep ini selanjutnya.

[ignoring-values-in-a-pattern]: ch19-03-pattern-syntax.html#ignoring-values-in-a-pattern
