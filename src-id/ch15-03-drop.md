## Menjalankan Kode saat Pembersihan dengan Trait `Drop`

Trait kedua yang penting untuk pola smart pointer adalah `Drop`, yang memungkinkan
kamu menyesuaikan apa yang terjadi ketika sebuah nilai akan keluar dari scope. Kamu bisa
memberikan implementasi untuk trait `Drop` pada tipe apa pun, dan kode tersebut bisa
digunakan untuk melepaskan sumber daya seperti file atau koneksi jaringan.

Kita memperkenalkan `Drop` dalam konteks smart pointer karena
fungsionalitas trait `Drop` hampir selalu digunakan saat mengimplementasikan
smart pointer. Sebagai contoh, ketika sebuah `Box<T>` di-drop, ia akan membebaskan
ruang di heap yang ditunjuk oleh box tersebut.

Di beberapa bahasa, untuk beberapa tipe, programmer harus memanggil kode untuk membebaskan memori
atau sumber daya setiap kali mereka selesai menggunakan instance dari tipe tersebut. Contohnya
termasuk file handle, socket, dan lock. Jika programmer lupa, sistem
mungkin menjadi kelebihan beban dan crash. Di Rust, kamu bisa menentukan bahwa bagian kode tertentu
dijalankan setiap kali sebuah nilai keluar dari scope, dan compiler akan
menyisipkan kode ini secara otomatis. Hasilnya, kamu tidak perlu berhati-hati tentang
menempatkan kode pembersihan di mana-mana dalam program di mana sebuah instance dari tipe tertentu
selesai digunakan—kamu tetap tidak akan membocorkan sumber daya!

Kamu menentukan kode yang akan dijalankan ketika sebuah nilai keluar dari scope dengan mengimplementasikan
trait `Drop`. Trait `Drop` mengharuskan kamu mengimplementasikan satu method bernama
`drop` yang menerima mutable reference ke `self`. Untuk melihat kapan Rust memanggil `drop`,
mari kita implementasikan `drop` dengan statement `println!` untuk sekarang.

Listing 15-14 menunjukkan struct `CustomSmartPointer` yang satu-satunya
fungsionalitas kustomnya adalah ia akan mencetak `Dropping CustomSmartPointer!` ketika
instance keluar dari scope, untuk menunjukkan kapan Rust menjalankan method `drop`.

<Listing number="15-14" file-name="src/main.rs" caption="Struct `CustomSmartPointer` yang mengimplementasikan trait `Drop` di mana kita akan menaruh kode pembersihan kita">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-14/src/main.rs}}
```

</Listing>

Trait `Drop` termasuk dalam prelude, jadi kita tidak perlu membawanya ke
scope. Kita mengimplementasikan trait `Drop` pada `CustomSmartPointer` dan memberikan
implementasi untuk method `drop` yang memanggil `println!`. Body dari
method `drop` adalah tempat kamu akan menaruh logika apa pun yang ingin kamu jalankan ketika
instance dari tipe kamu keluar dari scope. Kita mencetak beberapa teks di sini untuk
mendemonstrasikan secara visual kapan Rust akan memanggil `drop`.

Di `main`, kita membuat dua instance dari `CustomSmartPointer` lalu mencetak
`CustomSmartPointers created`. Di akhir `main`, instance `CustomSmartPointer` kita
akan keluar dari scope, dan Rust akan memanggil kode yang kita taruh
di method `drop`, mencetak pesan terakhir kita. Perhatikan bahwa kita tidak perlu
memanggil method `drop` secara eksplisit.

Ketika kita menjalankan program ini, kita akan melihat output berikut:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-14/output.txt}}
```

Rust secara otomatis memanggil `drop` untuk kita ketika instance kita keluar dari scope,
memanggil kode yang kita tentukan. Variable di-drop dalam urutan terbalik dari
pembuatannya, jadi `d` di-drop sebelum `c`. Tujuan contoh ini adalah untuk
memberimu panduan visual tentang bagaimana method `drop` bekerja; biasanya kamu akan
menentukan kode pembersihan yang perlu dijalankan oleh tipe kamu daripada pesan
cetak.

<!-- Old headings. Do not remove or links may break. -->

<a id="dropping-a-value-early-with-std-mem-drop"></a>

Sayangnya, tidak mudah untuk menonaktifkan fungsionalitas `drop`
otomatis. Menonaktifkan `drop` biasanya tidak diperlukan; inti dari
trait `Drop` adalah bahwa ia ditangani secara otomatis. Namun, kadang-kadang,
kamu mungkin ingin membersihkan sebuah nilai lebih awal. Salah satu contohnya adalah ketika menggunakan smart
pointer yang mengelola lock: Kamu mungkin ingin memaksa method `drop` yang
melepaskan lock agar kode lain dalam scope yang sama bisa mendapatkan lock tersebut.
Rust tidak mengizinkan kamu memanggil method `drop` dari trait `Drop` secara manual; sebagai gantinya,
kamu harus memanggil function `std::mem::drop` yang disediakan oleh standard library
jika kamu ingin memaksa sebuah nilai di-drop sebelum akhir scope-nya.

Mencoba memanggil method `drop` dari trait `Drop` secara manual dengan memodifikasi
function `main` dari Listing 15-14 tidak akan berhasil, seperti yang ditunjukkan pada Listing 15-15.

<Listing number="15-15" file-name="src/main.rs" caption="Mencoba memanggil method `drop` dari trait `Drop` secara manual untuk membersihkan lebih awal">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-15/src/main.rs:here}}
```

</Listing>

Ketika kita mencoba meng-compile kode ini, kita akan mendapatkan error ini:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-15/output.txt}}
```

Pesan error ini menyatakan bahwa kita tidak diizinkan untuk secara eksplisit memanggil `drop`. Pesan
error tersebut menggunakan istilah _destructor_, yang merupakan istilah pemrograman umum
untuk sebuah function yang membersihkan sebuah instance. Sebuah _destructor_ analog dengan
_constructor_, yang membuat sebuah instance. Function `drop` di Rust adalah salah satu
destructor tertentu.

Rust tidak mengizinkan kita memanggil `drop` secara eksplisit, karena Rust akan tetap
secara otomatis memanggil `drop` pada nilai tersebut di akhir `main`. Ini akan menyebabkan
error double free karena Rust akan mencoba membersihkan nilai yang sama dua kali.

Kita tidak bisa menonaktifkan penyisipan otomatis `drop` ketika sebuah nilai keluar dari
scope, dan kita tidak bisa memanggil method `drop` secara eksplisit. Jadi, jika kita perlu memaksa
sebuah nilai dibersihkan lebih awal, kita menggunakan function `std::mem::drop`.

Function `std::mem::drop` berbeda dari method `drop` di trait `Drop`.
Kita memanggilnya dengan memberikan sebagai argumen nilai yang ingin kita paksa-drop.
Function ini ada di prelude, jadi kita bisa memodifikasi `main` di Listing 15-15 untuk
memanggil function `drop`, seperti yang ditunjukkan pada Listing 15-16.

<Listing number="15-16" file-name="src/main.rs" caption="Memanggil `std::mem::drop` untuk secara eksplisit men-drop sebuah nilai sebelum ia keluar dari scope">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-16/src/main.rs:here}}
```

</Listing>

Menjalankan kode ini akan mencetak berikut:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-16/output.txt}}
```

Teks ``Dropping CustomSmartPointer with data `some data`!`` dicetak
di antara teks `CustomSmartPointer created` dan `CustomSmartPointer dropped before
the end of main`, menunjukkan bahwa kode method `drop` dipanggil untuk men-drop
`c` pada titik tersebut.

Kamu bisa menggunakan kode yang ditentukan dalam implementasi trait `Drop` dengan banyak cara untuk
membuat pembersihan menjadi nyaman dan aman: Sebagai contoh, kamu bisa menggunakannya untuk membuat
memory allocator milikmu sendiri! Dengan trait `Drop` dan sistem ownership Rust, kamu
tidak perlu mengingat untuk membersihkan, karena Rust melakukannya secara otomatis.

Kamu juga tidak perlu khawatir tentang masalah yang timbul dari secara tidak sengaja
membersihkan nilai yang masih digunakan: Sistem ownership yang memastikan
reference selalu valid juga memastikan bahwa `drop` hanya dipanggil sekali ketika
nilai tersebut tidak lagi digunakan.

Sekarang setelah kita memeriksa `Box<T>` dan beberapa karakteristik dari smart
pointer, mari kita lihat beberapa smart pointer lain yang didefinisikan di standard
library.
