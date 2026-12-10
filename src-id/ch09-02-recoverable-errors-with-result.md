## Recoverable Errors with `Result`

Sebagian besar error tidak cukup serius untuk membuat program berhenti sepenuhnya. Kadang-kadang ketika sebuah function gagal, penyebabnya adalah sesuatu yang bisa kamu pahami dan tanggapi dengan mudah. Misalnya, jika kamu mencoba membuka sebuah file dan operasi itu gagal karena file tersebut tidak ada, kamu mungkin ingin membuat file tersebut alih-alih menghentikan proses.

Ingat dari [“Handling Potential Failure with `Result`”][handle_failure]<!--
ignore --> di Bab 2 bahwa enum `Result` didefinisikan memiliki dua varian, `Ok` dan `Err`, sebagai berikut:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

`T` dan `E` adalah generic type parameter: Kita akan membahas generic lebih detail di Bab 10. Yang perlu kamu ketahui sekarang adalah bahwa `T` merepresentasikan tipe nilai yang akan dikembalikan dalam kasus sukses di dalam varian `Ok`, dan `E` merepresentasikan tipe error yang akan dikembalikan dalam kasus gagal di dalam varian `Err`. Karena `Result` memiliki generic type parameter ini, kita bisa menggunakan tipe `Result` dan function-function yang didefinisikan padanya dalam banyak situasi berbeda di mana nilai sukses dan nilai error yang ingin kita kembalikan mungkin berbeda.

Mari kita panggil sebuah function yang mengembalikan nilai `Result` karena function tersebut bisa gagal. Di Listing 9-3, kita mencoba membuka sebuah file.

<Listing number="9-3" file-name="src/main.rs" caption="Opening a file">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-03/src/main.rs}}
```

</Listing>

Return type dari `File::open` adalah `Result<T, E>`. Generic parameter `T` telah diisi oleh implementasi `File::open` dengan tipe nilai sukses, `std::fs::File`, yang merupakan file handle. Tipe `E` yang digunakan dalam nilai error adalah `std::io::Error`. Return type ini berarti pemanggilan `File::open` mungkin berhasil dan mengembalikan file handle yang bisa kita baca atau tulis. Pemanggilan function tersebut juga mungkin gagal: Misalnya, file tersebut mungkin tidak ada, atau kita mungkin tidak memiliki izin untuk mengakses file tersebut. Function `File::open` perlu memiliki cara untuk memberi tahu kita apakah berhasil atau gagal dan pada saat yang sama memberi kita baik file handle maupun informasi error. Informasi ini persis seperti yang disampaikan oleh enum `Result`.

Dalam kasus di mana `File::open` berhasil, nilai dalam variable `greeting_file_result` akan menjadi instance dari `Ok` yang berisi file handle. Dalam kasus di mana gagal, nilai dalam `greeting_file_result` akan menjadi instance dari `Err` yang berisi lebih banyak informasi tentang jenis error yang terjadi.

Kita perlu menambahkan ke kode di Listing 9-3 untuk mengambil tindakan berbeda tergantung pada nilai yang dikembalikan `File::open`. Listing 9-4 menunjukkan salah satu cara untuk menangani `Result` menggunakan alat dasar, ekspresi `match` yang kita bahas di Bab 6.

<Listing number="9-4" file-name="src/main.rs" caption="Using a `match` expression to handle the `Result` variants that might be returned">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-04/src/main.rs}}
```

</Listing>

Perhatikan bahwa, seperti enum `Option`, enum `Result` dan varian-variannya telah dibawa ke scope oleh prelude, jadi kita tidak perlu menentukan `Result::` sebelum varian `Ok` dan `Err` di arm `match`.

Ketika hasilnya adalah `Ok`, kode ini akan mengembalikan nilai `file` di dalam varian `Ok`, dan kita kemudian menetapkan nilai file handle tersebut ke variable `greeting_file`. Setelah `match`, kita bisa menggunakan file handle tersebut untuk membaca atau menulis.

Arm `match` lainnya menangani kasus di mana kita mendapatkan nilai `Err` dari `File::open`. Dalam contoh ini, kita memilih untuk memanggil macro `panic!`. Jika tidak ada file bernama _hello.txt_ di direktori saat ini dan kita menjalankan kode ini, kita akan melihat output berikut dari macro `panic!`:

```console
{{#include ../listings/ch09-error-handling/listing-09-04/output.txt}}
```

Seperti biasa, output ini memberi tahu kita persis apa yang salah.

### Matching on Different Errors

Kode di Listing 9-4 akan `panic!` terlepas dari mengapa `File::open` gagal. Namun, kita ingin mengambil tindakan berbeda untuk alasan kegagalan yang berbeda. Jika `File::open` gagal karena file tidak ada, kita ingin membuat file tersebut dan mengembalikan handle ke file baru. Jika `File::open` gagal karena alasan lain—misalnya, karena kita tidak memiliki izin untuk membuka file—kita tetap ingin kode tersebut `panic!` dengan cara yang sama seperti di Listing 9-4. Untuk ini, kita menambahkan ekspresi `match` di dalam, yang ditunjukkan di Listing 9-5.

<Listing number="9-5" file-name="src/main.rs" caption="Handling different kinds of errors in different ways">

<!-- ignore this test because otherwise it creates hello.txt which causes other
tests to fail lol -->

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-05/src/main.rs}}
```

</Listing>

Tipe nilai yang dikembalikan `File::open` di dalam varian `Err` adalah `io::Error`, yang merupakan struct yang disediakan oleh standard library. Struct ini memiliki method, `kind`, yang bisa kita panggil untuk mendapatkan nilai `io::ErrorKind`. Enum `io::ErrorKind` disediakan oleh standard library dan memiliki varian-varian yang merepresentasikan berbagai jenis error yang mungkin dihasilkan dari operasi `io`. Varian yang ingin kita gunakan adalah `ErrorKind::NotFound`, yang menunjukkan bahwa file yang kita coba buka belum ada. Jadi, kita melakukan match pada `greeting_file_result`, tetapi kita juga memiliki match di dalam pada `error.kind()`.

Kondisi yang ingin kita periksa di match di dalam adalah apakah nilai yang dikembalikan oleh `error.kind()` adalah varian `NotFound` dari enum `ErrorKind`. Jika ya, kita mencoba membuat file dengan `File::create`. Namun, karena `File::create` juga bisa gagal, kita memerlukan arm kedua di ekspresi `match` di dalam. Ketika file tidak bisa dibuat, pesan error yang berbeda akan dicetak. Arm kedua dari `match` luar tetap sama, jadi program akan panic pada error apa pun selain error file yang hilang.

> #### Alternatives to Using `match` with `Result<T, E>`
>
> Itu banyak sekali `match`! Ekspresi `match` sangat berguna tetapi juga sangat primitif. Di Bab 13, kamu akan belajar tentang closure, yang digunakan dengan banyak method yang didefinisikan pada `Result<T, E>`. Method-method ini bisa lebih ringkas daripada menggunakan `match` saat menangani nilai `Result<T, E>` di kode kamu.
>
> Misalnya, berikut adalah cara lain untuk menulis logika yang sama seperti yang ditunjukkan di Listing 9-5, kali ini menggunakan closure dan method `unwrap_or_else`:
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore
> use std::fs::File;
> use std::io::ErrorKind;
>
> fn main() {
>     let greeting_file = File::open("hello.txt").unwrap_or_else(|error| {
>         if error.kind() == ErrorKind::NotFound {
>             File::create("hello.txt").unwrap_or_else(|error| {
>                 panic!("Problem creating the file: {error:?}");
>             })
>         } else {
>             panic!("Problem opening the file: {error:?}");
>         }
>     });
> }
> ```
>
> Meskipun kode ini memiliki perilaku yang sama dengan Listing 9-5, kode ini tidak mengandung ekspresi `match` apa pun dan lebih bersih untuk dibaca. Kembalilah ke contoh ini setelah kamu membaca Bab 13 dan cari method `unwrap_or_else` di dokumentasi standard library. Banyak lagi method seperti ini yang bisa merapikan ekspresi `match` besar dan bersarang saat kamu menangani error.

<!-- Old headings. Do not remove or links may break. -->

<a id="shortcuts-for-panic-on-error-unwrap-and-expect"></a>

#### Shortcuts for Panic on Error

Menggunakan `match` bekerja dengan cukup baik, tetapi bisa agak bertele-tele dan tidak selalu menyampaikan maksud dengan baik. Tipe `Result<T, E>` memiliki banyak helper method yang didefinisikan padanya untuk melakukan berbagai tugas yang lebih spesifik. Method `unwrap` adalah method pintasan yang diimplementasikan persis seperti ekspresi `match` yang kita tulis di Listing 9-4. Jika nilai `Result` adalah varian `Ok`, `unwrap` akan mengembalikan nilai di dalam `Ok`. Jika `Result` adalah varian `Err`, `unwrap` akan memanggil macro `panic!` untuk kita. Berikut adalah contoh `unwrap` dalam aksi:

<Listing file-name="src/main.rs">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-04-unwrap/src/main.rs}}
```

</Listing>

Jika kita menjalankan kode ini tanpa file _hello.txt_, kita akan melihat pesan error dari pemanggilan `panic!` yang dilakukan oleh method `unwrap`:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-04-unwrap
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:4:49:
called `Result::unwrap()` on an `Err` value: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

Serupa dengan itu, method `expect` memungkinkan kita juga memilih pesan error `panic!`. Menggunakan `expect` alih-alih `unwrap` dan memberikan pesan error yang baik dapat menyampaikan maksud kamu dan memudahkan pelacakan sumber panic. Sintaks `expect` terlihat seperti ini:

<Listing file-name="src/main.rs">

```rust,should_panic
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-05-expect/src/main.rs}}
```

</Listing>

Kita menggunakan `expect` dengan cara yang sama seperti `unwrap`: untuk mengembalikan file handle atau memanggil macro `panic!`. Pesan error yang digunakan oleh `expect` dalam pemanggilan `panic!`-nya akan menjadi parameter yang kita berikan ke `expect`, bukan pesan `panic!` default yang digunakan `unwrap`. Berikut tampilannya:

<!-- manual-regeneration
cd listings/ch09-error-handling/no-listing-05-expect
cargo run
copy and paste relevant text
-->

```text
thread 'main' panicked at src/main.rs:5:10:
hello.txt should be included in this project: Os { code: 2, kind: NotFound, message: "No such file or directory" }
```

Dalam kode berkualitas produksi, sebagian besar Rustacean memilih `expect` daripada `unwrap` dan memberikan lebih banyak konteks tentang mengapa operasi tersebut diharapkan selalu berhasil. Dengan begitu, jika asumsi kamu ternyata salah, kamu memiliki lebih banyak informasi untuk digunakan dalam debugging.

### Propagating Errors

Ketika implementasi sebuah function memanggil sesuatu yang mungkin gagal, alih-alih menangani error di dalam function itu sendiri, kamu bisa mengembalikan error tersebut ke kode pemanggil sehingga kode tersebut dapat memutuskan apa yang harus dilakukan. Ini dikenal sebagai _propagating_ error dan memberikan lebih banyak kontrol kepada kode pemanggil, di mana mungkin ada lebih banyak informasi atau logika yang menentukan bagaimana error harus ditangani daripada yang tersedia dalam konteks kode kamu.

Misalnya, Listing 9-6 menunjukkan sebuah function yang membaca username dari sebuah file. Jika file tidak ada atau tidak bisa dibaca, function ini akan mengembalikan error tersebut ke kode yang memanggil function tersebut.

<Listing number="9-6" file-name="src/main.rs" caption="A function that returns errors to the calling code using `match`">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-06/src/main.rs:here}}
```

</Listing>

Function ini bisa ditulis dengan cara yang jauh lebih singkat, tetapi kita akan mulai dengan melakukan banyak hal secara manual untuk mengeksplorasi error handling; pada akhirnya, kita akan menunjukkan cara yang lebih singkat. Mari kita lihat return type dari function ini terlebih dahulu: `Result<String, io::Error>`. Ini berarti function tersebut mengembalikan nilai dengan tipe `Result<T, E>`, di mana generic parameter `T` telah diisi dengan tipe konkret `String` dan generic type `E` telah diisi dengan tipe konkret `io::Error`.

Jika function ini berhasil tanpa masalah apa pun, kode yang memanggil function ini akan menerima nilai `Ok` yang berisi `String`—`username` yang dibaca function ini dari file. Jika function ini menemui masalah apa pun, kode pemanggil akan menerima nilai `Err` yang berisi instance dari `io::Error` yang mengandung lebih banyak informasi tentang apa masalahnya. Kita memilih `io::Error` sebagai return type dari function ini karena kebetulan itu adalah tipe nilai error yang dikembalikan dari kedua operasi yang kita panggil di body function ini yang mungkin gagal: function `File::open` dan method `read_to_string`.

Body function dimulai dengan memanggil function `File::open`. Kemudian, kita menangani nilai `Result` dengan `match` yang mirip dengan `match` di Listing 9-4. Jika `File::open` berhasil, file handle di pattern variable `file` menjadi nilai dalam variable mutable `username_file` dan function berlanjut. Dalam kasus `Err`, alih-alih memanggil `panic!`, kita menggunakan keyword `return` untuk kembali lebih awal dari function sepenuhnya dan meneruskan nilai error dari `File::open`, sekarang di pattern variable `e`, kembali ke kode pemanggil sebagai nilai error function ini.

Jadi, jika kita memiliki file handle di `username_file`, function kemudian membuat `String` baru di variable `username` dan memanggil method `read_to_string` pada file handle di `username_file` untuk membaca isi file ke dalam `username`. Method `read_to_string` juga mengembalikan `Result` karena bisa gagal, meskipun `File::open` berhasil. Jadi, kita memerlukan `match` lain untuk menangani `Result` tersebut: Jika `read_to_string` berhasil, maka function kita telah berhasil, dan kita mengembalikan username dari file yang sekarang ada di `username` yang dibungkus dalam `Ok`. Jika `read_to_string` gagal, kita mengembalikan nilai error dengan cara yang sama seperti kita mengembalikan nilai error di `match` yang menangani return value dari `File::open`. Namun, kita tidak perlu secara eksplisit menyebutkan `return`, karena ini adalah ekspresi terakhir dalam function.

Kode yang memanggil kode ini kemudian akan menangani mendapatkan baik nilai `Ok` yang berisi username maupun nilai `Err` yang berisi `io::Error`. Terserah kode pemanggil untuk memutuskan apa yang harus dilakukan dengan nilai-nilai tersebut. Jika kode pemanggil mendapatkan nilai `Err`, ia bisa memanggil `panic!` dan membuat program crash, menggunakan username default, atau mencari username dari tempat lain selain file, misalnya. Kita tidak memiliki cukup informasi tentang apa yang sebenarnya ingin dilakukan kode pemanggil, jadi kita menyebarkan semua informasi sukses atau error ke atas untuk ditangani dengan tepat.

Pola propagating error ini sangat umum di Rust sehingga Rust menyediakan operator tanda tanya `?` untuk mempermudahnya.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-shortcut-for-propagating-errors-the--operator"></a>

#### The `?` Operator Shortcut

Listing 9-7 menunjukkan implementasi `read_username_from_file` yang memiliki fungsionalitas yang sama seperti di Listing 9-6, tetapi implementasi ini menggunakan operator `?`.

<Listing number="9-7" file-name="src/main.rs" caption="A function that returns errors to the calling code using the `?` operator">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-07/src/main.rs:here}}
```

</Listing>

`?` yang ditempatkan setelah nilai `Result` didefinisikan bekerja hampir sama dengan ekspresi `match` yang kita definisikan untuk menangani nilai `Result` di Listing 9-6. Jika nilai `Result` adalah `Ok`, nilai di dalam `Ok` akan dikembalikan dari ekspresi ini, dan program akan berlanjut. Jika nilainya adalah `Err`, `Err` akan dikembalikan dari seluruh function seolah-olah kita telah menggunakan keyword `return` sehingga nilai error tersebut disebarkan ke kode pemanggil.

Ada perbedaan antara apa yang dilakukan ekspresi `match` dari Listing 9-6 dan apa yang dilakukan operator `?`: Nilai error yang dipanggil operator `?` padanya melewati function `from`, yang didefinisikan dalam trait `From` di standard library, yang digunakan untuk mengonversi nilai dari satu tipe ke tipe lain. Ketika operator `?` memanggil function `from`, tipe error yang diterima dikonversi menjadi tipe error yang didefinisikan dalam return type dari function saat ini. Ini berguna ketika sebuah function mengembalikan satu tipe error untuk merepresentasikan semua cara sebuah function mungkin gagal, bahkan jika bagian-bagiannya mungkin gagal karena banyak alasan berbeda.

Misalnya, kita bisa mengubah function `read_username_from_file` di Listing 9-7 untuk mengembalikan tipe error kustom bernama `OurError` yang kita definisikan. Jika kita juga mendefinisikan `impl From<io::Error> for OurError` untuk membangun instance dari `OurError` dari `io::Error`, maka pemanggilan operator `?` di body `read_username_from_file` akan memanggil `from` dan mengonversi tipe error tanpa perlu menambahkan kode lagi ke function.

Dalam konteks Listing 9-7, `?` di akhir pemanggilan `File::open` akan mengembalikan nilai di dalam `Ok` ke variable `username_file`. Jika terjadi error, operator `?` akan kembali lebih awal dari seluruh function dan memberikan nilai `Err` apa pun ke kode pemanggil. Hal yang sama berlaku untuk `?` di akhir pemanggilan `read_to_string`.

Operator `?` menghilangkan banyak boilerplate dan membuat implementasi function ini lebih sederhana. Kita bahkan bisa memperpendek kode ini lebih jauh dengan merangkai pemanggilan method langsung setelah `?`, seperti yang ditunjukkan di Listing 9-8.

<Listing number="9-8" file-name="src/main.rs" caption="Chaining method calls after the `?` operator">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-08/src/main.rs:here}}
```

</Listing>

Kita telah memindahkan pembuatan `String` baru di `username` ke awal function; bagian itu tidak berubah. Alih-alih membuat variable `username_file`, kita telah merangkai pemanggilan `read_to_string` langsung ke hasil `File::open("hello.txt")?`. Kita masih memiliki `?` di akhir pemanggilan `read_to_string`, dan kita masih mengembalikan nilai `Ok` yang berisi `username` ketika `File::open` dan `read_to_string` sama-sama berhasil alih-alih mengembalikan error. Fungsionalitasnya lagi-lagi sama seperti di Listing 9-6 dan Listing 9-7; ini hanya cara yang berbeda dan lebih ergonomis untuk menulisnya.

Listing 9-9 menunjukkan cara untuk membuat ini bahkan lebih singkat menggunakan `fs::read_to_string`.

<Listing number="9-9" file-name="src/main.rs" caption="Using `fs::read_to_string` instead of opening and then reading the file">

<!-- Deliberately not using rustdoc_include here; the `main` function in the
file panics. We do want to include it for reader experimentation purposes, but
don't want to include it for rustdoc testing purposes. -->

```rust
{{#include ../listings/ch09-error-handling/listing-09-09/src/main.rs:here}}
```

</Listing>

Membaca file ke dalam string adalah operasi yang cukup umum, jadi standard library menyediakan function `fs::read_to_string` yang praktis yang membuka file, membuat `String` baru, membaca isi file, menempatkan isi tersebut ke dalam `String` itu, dan mengembalikannya. Tentu saja, menggunakan `fs::read_to_string` tidak memberi kita kesempatan untuk menjelaskan semua error handling, jadi kita melakukannya dengan cara yang lebih panjang terlebih dahulu.

<!-- Old headings. Do not remove or links may break. -->

<a id="where-the--operator-can-be-used"></a>

#### Where to Use the `?` Operator

Operator `?` hanya bisa digunakan dalam function yang return type-nya kompatibel dengan nilai yang digunakan `?` padanya. Ini karena operator `?` didefinisikan untuk melakukan early return sebuah nilai dari function, dengan cara yang sama seperti ekspresi `match` yang kita definisikan di Listing 9-6. Di Listing 9-6, `match` menggunakan nilai `Result`, dan arm early return mengembalikan nilai `Err(e)`. Return type dari function harus berupa `Result` agar kompatibel dengan `return` ini.

Di Listing 9-10, mari kita lihat error yang akan kita dapatkan jika kita menggunakan operator `?` di function `main` dengan return type yang tidak kompatibel dengan tipe nilai yang kita gunakan `?` padanya.

<Listing number="9-10" file-name="src/main.rs" caption="Attempting to use the `?` in the `main` function that returns `()` won’t compile.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-10/src/main.rs}}
```

</Listing>

Kode ini membuka sebuah file, yang mungkin gagal. Operator `?` mengikuti nilai `Result` yang dikembalikan oleh `File::open`, tetapi function `main` ini memiliki return type `()`, bukan `Result`. Ketika kita mengompilasi kode ini, kita mendapatkan pesan error berikut:

```console
{{#include ../listings/ch09-error-handling/listing-09-10/output.txt}}
```

Error ini menunjukkan bahwa kita hanya diperbolehkan menggunakan operator `?` dalam function yang mengembalikan `Result`, `Option`, atau tipe lain yang mengimplementasikan `FromResidual`.

Untuk memperbaiki error tersebut, kamu memiliki dua pilihan. Salah satu pilihan adalah mengubah return type function kamu agar kompatibel dengan nilai yang kamu gunakan operator `?` padanya selama kamu tidak memiliki batasan yang mencegahnya. Pilihan lainnya adalah menggunakan `match` atau salah satu method `Result<T, E>` untuk menangani `Result<T, E>` dengan cara apa pun yang sesuai.

Pesan error juga menyebutkan bahwa `?` bisa digunakan dengan nilai `Option<T>` juga. Seperti halnya menggunakan `?` pada `Result`, kamu hanya bisa menggunakan `?` pada `Option` dalam function yang mengembalikan `Option`. Perilaku operator `?` ketika dipanggil pada `Option<T>` mirip dengan perilakunya ketika dipanggil pada `Result<T, E>`: Jika nilainya adalah `None`, `None` akan dikembalikan lebih awal dari function pada titik tersebut. Jika nilainya adalah `Some`, nilai di dalam `Some` adalah nilai hasil dari ekspresi tersebut, dan function berlanjut. Listing 9-11 memiliki contoh function yang menemukan karakter terakhir dari baris pertama dalam teks yang diberikan.

<Listing number="9-11" caption="Using the `?` operator on an `Option<T>` value">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-11/src/main.rs:here}}
```

</Listing>

Function ini mengembalikan `Option<char>` karena mungkin ada karakter di sana, tetapi juga mungkin tidak ada. Kode ini mengambil argumen string slice `text` dan memanggil method `lines` padanya, yang mengembalikan iterator atas baris-baris dalam string. Karena function ini ingin memeriksa baris pertama, ia memanggil `next` pada iterator untuk mendapatkan nilai pertama dari iterator. Jika `text` adalah string kosong, pemanggilan `next` ini akan mengembalikan `None`, dalam hal ini kita menggunakan `?` untuk berhenti dan mengembalikan `None` dari `last_char_of_first_line`. Jika `text` bukan string kosong, `next` akan mengembalikan nilai `Some` yang berisi string slice dari baris pertama di `text`.

`?` mengekstrak string slice tersebut, dan kita bisa memanggil `chars` pada string slice itu untuk mendapatkan iterator dari karakter-karakternya. Kita tertarik pada karakter terakhir di baris pertama ini, jadi kita memanggil `last` untuk mengembalikan item terakhir dalam iterator. Ini adalah `Option` karena mungkin saja baris pertama adalah string kosong; misalnya, jika `text` dimulai dengan baris kosong tetapi memiliki karakter di baris lain, seperti pada `"\nhi"`. Namun, jika ada karakter terakhir di baris pertama, itu akan dikembalikan dalam varian `Some`. Operator `?` di tengah memberi kita cara ringkas untuk mengekspresikan logika ini, memungkinkan kita mengimplementasikan function dalam satu baris. Jika kita tidak bisa menggunakan operator `?` pada `Option`, kita harus mengimplementasikan logika ini menggunakan lebih banyak pemanggilan method atau ekspresi `match`.

Perhatikan bahwa kamu bisa menggunakan operator `?` pada `Result` dalam function yang mengembalikan `Result`, dan kamu bisa menggunakan operator `?` pada `Option` dalam function yang mengembalikan `Option`, tetapi kamu tidak bisa mencampur dan mencocokkan. Operator `?` tidak akan secara otomatis mengonversi `Result` menjadi `Option` atau sebaliknya; dalam kasus tersebut, kamu bisa menggunakan method seperti method `ok` pada `Result` atau method `ok_or` pada `Option` untuk melakukan konversi secara eksplisit.

Sejauh ini, semua function `main` yang kita gunakan mengembalikan `()`. Function `main` istimewa karena ia adalah titik masuk dan titik keluar dari program yang dapat dieksekusi, dan ada batasan pada apa return type-nya agar program berperilaku seperti yang diharapkan.

Untungnya, `main` juga bisa mengembalikan `Result<(), E>`. Listing 9-12 memiliki kode dari Listing 9-10, tetapi kita telah mengubah return type `main` menjadi `Result<(), Box<dyn Error>>` dan menambahkan return value `Ok(())` di akhir. Kode ini sekarang akan dikompilasi.

<Listing number="9-12" file-name="src/main.rs" caption="Changing `main` to return `Result<(), E>` allows the use of the `?` operator on `Result` values.">

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-12/src/main.rs}}
```

</Listing>

Tipe `Box<dyn Error>` adalah trait object, yang akan kita bahas di [“Using Trait Objects to Abstract over Shared Behavior”][trait-objects]<!-- ignore --> di Bab 18. Untuk sekarang, kamu bisa membaca `Box<dyn Error>` sebagai “error jenis apa pun.” Menggunakan `?` pada nilai `Result` dalam function `main` dengan tipe error `Box<dyn Error>` diperbolehkan karena memungkinkan nilai `Err` apa pun dikembalikan lebih awal. Meskipun body function `main` ini hanya akan mengembalikan error bertipe `std::io::Error`, dengan menentukan `Box<dyn Error>`, signature ini akan tetap benar bahkan jika lebih banyak kode yang mengembalikan error lain ditambahkan ke body `main`.

Ketika function `main` mengembalikan `Result<(), E>`, program yang dapat dieksekusi akan keluar dengan nilai `0` jika `main` mengembalikan `Ok(())` dan akan keluar dengan nilai bukan nol jika `main` mengembalikan nilai `Err`. Program yang dapat dieksekusi yang ditulis dalam C mengembalikan integer ketika mereka keluar: Program yang keluar dengan sukses mengembalikan integer `0`, dan program yang error mengembalikan integer selain `0`. Rust juga mengembalikan integer dari program yang dapat dieksekusi agar kompatibel dengan konvensi ini.

Function `main` boleh mengembalikan tipe apa pun yang mengimplementasikan [trait `std::process::Termination`][termination]<!-- ignore -->, yang berisi function `report` yang mengembalikan `ExitCode`. Konsultasikan dokumentasi standard library untuk informasi lebih lanjut tentang mengimplementasikan trait `Termination` untuk tipe kamu sendiri.

Sekarang setelah kita membahas detail pemanggilan `panic!` atau mengembalikan `Result`, mari kita kembali ke topik bagaimana memutuskan mana yang tepat untuk digunakan dalam kasus mana.

[handle_failure]: ch02-00-guessing-game-tutorial.html#handling-potential-failure-with-result
[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[termination]: ../std/process/trait.Termination.html
