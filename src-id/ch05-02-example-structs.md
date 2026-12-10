## Contoh Program yang Menggunakan Struct

Untuk memahami kapan kita mungkin ingin menggunakan struct, mari kita tulis sebuah program yang menghitung luas persegi panjang. Kita akan mulai dengan menggunakan variabel tunggal lalu me-refactor program tersebut sampai kita menggunakan struct.

Mari kita buat proyek binary baru dengan Cargo bernama _rectangles_ yang akan mengambil lebar dan tinggi persegi panjang yang ditentukan dalam piksel dan menghitung luas persegi panjang tersebut. Listing 5-8 menunjukkan program singkat dengan salah satu cara untuk melakukan hal itu di _src/main.rs_ proyek kita.

<Listing number="5-8" file-name="src/main.rs" caption="Menghitung luas persegi panjang yang ditentukan oleh variabel lebar dan tinggi terpisah">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:all}}
```

</Listing>

Sekarang, jalankan program ini menggunakan `cargo run`:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/output.txt}}
```

Kode ini berhasil mengetahui luas persegi panjang dengan memanggil fungsi `area` dengan setiap dimensi, tetapi kita bisa melakukan lebih banyak untuk membuat kode ini jelas dan mudah dibaca.

Masalah dengan kode ini terlihat jelas pada signature `area`:

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-08/src/main.rs:here}}
```

Fungsi `area` seharusnya menghitung luas satu persegi panjang, tetapi fungsi yang kita tulis memiliki dua parameter, dan tidak jelas di mana pun dalam program kita bahwa parameter-parameter tersebut saling terkait. Akan lebih mudah dibaca dan lebih mudah dikelola untuk mengelompokkan lebar dan tinggi bersama-sama. Kita sudah membahas satu cara yang mungkin kita lakukan di bagian [“The Tuple Type”][the-tuple-type]<!-- ignore --> pada Bab 3: dengan menggunakan tuple.

### Refactoring dengan Tuple

Listing 5-9 menunjukkan versi lain dari program kita yang menggunakan tuple.

<Listing number="5-9" file-name="src/main.rs" caption="Menentukan lebar dan tinggi persegi panjang dengan tuple">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-09/src/main.rs}}
```

</Listing>

Dalam satu hal, program ini lebih baik. Tuple memungkinkan kita menambahkan sedikit struktur, dan kita sekarang hanya mengoper satu argumen. Tetapi dalam hal lain, versi ini kurang jelas: Tuple tidak memberi nama pada elemen-elemennya, jadi kita harus mengindeks ke bagian-bagian tuple, membuat perhitungan kita kurang jelas.

Menukar lebar dan tinggi tidak akan berpengaruh pada perhitungan luas, tetapi jika kita ingin menggambar persegi panjang di layar, itu akan berpengaruh! Kita harus mengingat bahwa `width` adalah indeks tuple `0` dan `height` adalah indeks tuple `1`. Ini akan lebih sulit lagi bagi orang lain untuk memahami dan mengingatnya jika mereka menggunakan kode kita. Karena kita belum menyampaikan makna data kita dalam kode, sekarang lebih mudah untuk menimbulkan error.

<!-- Old headings. Do not remove or links may break. -->

<a id="refactoring-with-structs-adding-more-meaning"></a>

### Refactoring dengan Struct

Kita menggunakan struct untuk menambahkan makna dengan memberi label pada data. Kita dapat mengubah tuple yang kita gunakan menjadi struct dengan nama untuk keseluruhan serta nama untuk bagian-bagiannya, seperti yang ditunjukkan pada Listing 5-10.

<Listing number="5-10" file-name="src/main.rs" caption="Mendefinisikan struct `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-10/src/main.rs}}
```

</Listing>

Di sini, kita telah mendefinisikan sebuah struct dan menamainya `Rectangle`. Di dalam kurung kurawal, kita mendefinisikan field sebagai `width` dan `height`, keduanya bertipe `u32`. Kemudian, di `main`, kita membuat instance tertentu dari `Rectangle` yang memiliki lebar `30` dan tinggi `50`.

Fungsi `area` kita sekarang didefinisikan dengan satu parameter, yang kita beri nama `rectangle`, yang tipenya adalah borrow immutable dari instance struct `Rectangle`. Seperti yang disebutkan di Bab 4, kita ingin meminjam struct tersebut daripada mengambil ownership-nya. Dengan cara ini, `main` mempertahankan ownership-nya dan dapat terus menggunakan `rect1`, yang merupakan alasan kita menggunakan `&` pada signature fungsi dan di tempat kita memanggil fungsi tersebut.

Fungsi `area` mengakses field `width` dan `height` dari instance `Rectangle` (perhatikan bahwa mengakses field dari instance struct yang dipinjam tidak memindahkan nilai field, itulah sebabnya kamu sering melihat borrow dari struct). Signature fungsi kita untuk `area` sekarang menyatakan dengan tepat apa yang kita maksud: Hitung luas `Rectangle`, menggunakan field `width` dan `height`-nya. Ini menyampaikan bahwa lebar dan tinggi saling terkait, dan memberikan nama deskriptif pada nilai-nilai tersebut daripada menggunakan nilai indeks tuple `0` dan `1`. Ini adalah kemenangan untuk kejelasan.

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-useful-functionality-with-derived-traits"></a>

### Menambahkan Fungsionalitas dengan Derived Trait

Akan berguna untuk dapat mencetak instance `Rectangle` saat kita men-debug program kita dan melihat nilai semua field-nya. Listing 5-11 mencoba menggunakan [`println!` macro][println]<!-- ignore --> seperti yang telah kita gunakan di bab-bab sebelumnya. Namun, ini tidak akan berhasil.

<Listing number="5-11" file-name="src/main.rs" caption="Mencoba mencetak instance `Rectangle`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/src/main.rs}}
```

</Listing>

Ketika kita meng-compile kode ini, kita mendapatkan error dengan pesan inti ini:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:3}}
```

Macro `println!` dapat melakukan banyak jenis formatting, dan secara default, kurung kurawal memberi tahu `println!` untuk menggunakan formatting yang dikenal sebagai `Display`: output yang ditujukan untuk konsumsi langsung pengguna akhir. Tipe-tipe primitif yang telah kita lihat sejauh ini mengimplementasikan `Display` secara default karena hanya ada satu cara kamu ingin menampilkan `1` atau tipe primitif lainnya kepada pengguna. Tetapi dengan struct, cara `println!` harus memformat output kurang jelas karena ada lebih banyak kemungkinan tampilan: Apakah kamu ingin koma atau tidak? Apakah kamu ingin mencetak kurung kurawal? Haruskah semua field ditampilkan? Karena ambiguitas ini, Rust tidak mencoba menebak apa yang kita inginkan, dan struct tidak memiliki implementasi `Display` yang disediakan untuk digunakan dengan `println!` dan placeholder `{}`.

Jika kita terus membaca error-nya, kita akan menemukan catatan yang membantu ini:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-11/output.txt:9:10}}
```

Mari kita coba! Pemanggilan macro `println!` sekarang akan terlihat seperti `println!("rect1 is {rect1:?}");`. Menempatkan specifier `:?` di dalam kurung kurawal memberi tahu `println!` bahwa kita ingin menggunakan format output yang disebut `Debug`. Trait `Debug` memungkinkan kita mencetak struct kita dengan cara yang berguna bagi developer sehingga kita dapat melihat nilainya saat kita men-debug kode kita.

Compile kode dengan perubahan ini. Sial! Kita masih mendapatkan error:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:3}}
```

Tapi sekali lagi, compiler memberi kita catatan yang membantu:

```text
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-01-debug/output.txt:9:10}}
```

Rust _memang_ menyertakan fungsionalitas untuk mencetak informasi debugging, tetapi kita harus secara eksplisit memilih untuk membuat fungsionalitas itu tersedia bagi struct kita. Untuk melakukannya, kita menambahkan outer attribute `#[derive(Debug)]` tepat sebelum definisi struct, seperti yang ditunjukkan pada Listing 5-12.

<Listing number="5-12" file-name="src/main.rs" caption="Menambahkan attribute untuk menurunkan trait `Debug` dan mencetak instance `Rectangle` menggunakan debug formatting">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/src/main.rs}}
```

</Listing>

Sekarang ketika kita menjalankan program, kita tidak akan mendapatkan error apa pun, dan kita akan melihat output berikut:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/listing-05-12/output.txt}}
```

Bagus! Ini bukan output yang paling indah, tetapi ini menunjukkan nilai semua field untuk instance ini, yang pasti akan membantu saat debugging. Ketika kita memiliki struct yang lebih besar, akan berguna untuk memiliki output yang sedikit lebih mudah dibaca; dalam kasus tersebut, kita dapat menggunakan `{:#?}` alih-alih `{:?}` dalam string `println!`. Dalam contoh ini, menggunakan gaya `{:#?}` akan menghasilkan output berikut:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/output-only-02-pretty-debug/output.txt}}
```

Cara lain untuk mencetak nilai menggunakan format `Debug` adalah dengan menggunakan [`dbg!` macro][dbg]<!-- ignore -->, yang mengambil ownership dari sebuah expression (berbeda dengan `println!`, yang mengambil reference), mencetak nama file dan nomor baris di mana pemanggilan macro `dbg!` tersebut terjadi dalam kode kamu beserta nilai hasil dari expression tersebut, dan mengembalikan ownership dari nilai tersebut.

> Catatan: Memanggil macro `dbg!` mencetak ke stream konsol standard error
> (`stderr`), berbeda dengan `println!`, yang mencetak ke stream konsol
> standard output (`stdout`). Kita akan membahas lebih lanjut tentang `stderr` dan `stdout` di
> [bagian “Redirecting Errors to Standard Error” di Bab
> 12][err]<!-- ignore -->.

Berikut adalah contoh di mana kita tertarik pada nilai yang diberikan ke field `width`, serta nilai keseluruhan struct di `rect1`:

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/src/main.rs}}
```

Kita dapat menempatkan `dbg!` di sekitar expression `30 * scale` dan, karena `dbg!` mengembalikan ownership dari nilai expression tersebut, field `width` akan mendapatkan nilai yang sama seperti jika kita tidak memiliki pemanggilan `dbg!` di sana. Kita tidak ingin `dbg!` mengambil ownership dari `rect1`, jadi kita menggunakan reference ke `rect1` pada pemanggilan berikutnya. Berikut adalah tampilan output dari contoh ini:

```console
{{#include ../listings/ch05-using-structs-to-structure-related-data/no-listing-05-dbg-macro/output.txt}}
```

Kita dapat melihat bagian pertama output berasal dari _src/main.rs_ baris 10 di mana kita men-debug expression `30 * scale`, dan nilai hasilnya adalah `60` (formatting `Debug` yang diimplementasikan untuk integer adalah hanya mencetak nilainya). Pemanggilan `dbg!` pada baris 14 _src/main.rs_ menghasilkan nilai `&rect1`, yaitu struct `Rectangle`. Output ini menggunakan pretty `Debug` formatting dari tipe `Rectangle`. Macro `dbg!` bisa sangat membantu ketika kamu mencoba mencari tahu apa yang dilakukan kode kamu!

Selain trait `Debug`, Rust telah menyediakan sejumlah trait untuk kita gunakan dengan attribute `derive` yang dapat menambahkan perilaku berguna pada tipe kustom kita. Trait-trait tersebut dan perilakunya tercantum di [Appendix C][app-c]<!-- ignore -->. Kita akan membahas cara mengimplementasikan trait-trait ini dengan perilaku kustom serta cara membuat trait kamu sendiri di Bab 10. Ada juga banyak attribute selain `derive`; untuk informasi lebih lanjut, lihat [bagian “Attributes” dari Rust Reference][attributes].

Fungsi `area` kita sangat spesifik: Fungsi ini hanya menghitung luas persegi panjang. Akan berguna untuk mengikat perilaku ini lebih erat dengan struct `Rectangle` kita karena fungsi ini tidak akan bekerja dengan tipe lain. Mari kita lihat bagaimana kita dapat terus me-refactor kode ini dengan mengubah fungsi `area` menjadi method `area` yang didefinisikan pada tipe `Rectangle` kita.

[the-tuple-type]: ch03-02-data-types.html#the-tuple-type
[app-c]: appendix-03-derivable-traits.md
[println]: ../std/macro.println.html
[dbg]: ../std/macro.dbg.html
[err]: ch12-06-writing-to-stderr-instead-of-stdout.html
[attributes]: ../reference/attributes.html
