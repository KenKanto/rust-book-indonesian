## Menggunakan `Box<T>` untuk Menunjuk ke Data di Heap

Smart pointer yang paling sederhana adalah box, yang tipenya ditulis
`Box<T>`. _Box_ memungkinkan kamu menyimpan data di heap alih-alih di stack.
Yang tersisa di stack adalah pointer ke data di heap. Lihat kembali Bab 4
untuk mengulas perbedaan antara stack dan heap.

Box tidak memiliki overhead performa, selain menyimpan datanya di
heap alih-alih di stack. Tapi box juga tidak punya banyak kemampuan tambahan.
Kamu akan paling sering menggunakannya dalam situasi berikut:

- Ketika kamu punya tipe yang ukurannya tidak bisa diketahui saat compile time, dan kamu ingin
  menggunakan nilai dari tipe tersebut dalam konteks yang membutuhkan ukuran pasti
- Ketika kamu punya data dalam jumlah besar, dan kamu ingin memindahkan ownership tetapi
  memastikan bahwa data tersebut tidak disalin saat kamu melakukannya
- Ketika kamu ingin memiliki sebuah nilai, dan kamu hanya peduli bahwa itu adalah tipe yang
  mengimplementasikan trait tertentu alih-alih bertipe spesifik

Kita akan mendemonstrasikan situasi pertama di [“Enabling Recursive Types with
Boxes”](#enabling-recursive-types-with-boxes)<!-- ignore -->. Pada kasus kedua,
memindahkan ownership dari data dalam jumlah besar bisa memakan waktu lama
karena data disalin di sekitar stack. Untuk meningkatkan performa dalam
situasi ini, kita bisa menyimpan data dalam jumlah besar di heap dalam sebuah box. Kemudian,
hanya data pointer yang kecil yang disalin di sekitar stack, sementara
data yang direferensikannya tetap di satu tempat di heap. Kasus ketiga dikenal sebagai
_trait object_, dan [“Using Trait Objects to Abstract over Shared
Behavior”][trait-objects]<!-- ignore --> di Bab 18 dikhususkan untuk topik
tersebut. Jadi, apa yang kamu pelajari di sini akan kamu terapkan lagi di bagian itu!

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-store-data-on-the-heap"></a>

### Menyimpan Data di Heap

Sebelum kita membahas kasus penggunaan penyimpanan heap untuk `Box<T>`, kita akan membahas
sintaks dan cara berinteraksi dengan nilai yang disimpan di dalam `Box<T>`.

Listing 15-1 menunjukkan cara menggunakan box untuk menyimpan nilai `i32` di heap.

<Listing number="15-1" file-name="src/main.rs" caption="Menyimpan nilai `i32` di heap menggunakan box">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-01/src/main.rs}}
```

</Listing>

Kita mendefinisikan variabel `b` dengan nilai sebuah `Box` yang menunjuk ke
nilai `5`, yang dialokasikan di heap. Program ini akan mencetak `b = 5`; dalam
kasus ini, kita bisa mengakses data di dalam box serupa dengan cara kita mengaksesnya jika
data ini berada di stack. Sama seperti nilai yang dimiliki (owned value) lainnya, ketika sebuah box keluar dari
scope, seperti yang dilakukan `b` di akhir `main`, box tersebut akan didealokasi. Deallokasi
terjadi baik untuk box (yang disimpan di stack) maupun data yang
ditunjuknya (yang disimpan di heap).

Menempatkan satu nilai di heap tidak terlalu berguna, jadi kamu tidak akan sering menggunakan box
sendirian dengan cara ini. Memiliki nilai seperti satu `i32` di
stack, tempat penyimpanan defaultnya, lebih tepat dalam sebagian besar
situasi. Mari kita lihat kasus di mana box memungkinkan kita mendefinisikan tipe yang
tidak akan bisa kita definisikan jika kita tidak memiliki box.

### Mengaktifkan Tipe Rekursif dengan Box

Sebuah nilai dari _recursive type_ (tipe rekursif) bisa memiliki nilai lain dari tipe yang sama sebagai bagian dari
dirinya sendiri. Tipe rekursif menimbulkan masalah karena Rust perlu mengetahui saat compile time
berapa banyak ruang yang dibutuhkan sebuah tipe. Namun, penyarangan nilai dari tipe rekursif
secara teoretis bisa berlanjut tanpa batas, sehingga Rust tidak bisa mengetahui berapa banyak ruang
yang dibutuhkan nilai tersebut. Karena box memiliki ukuran yang diketahui, kita bisa mengaktifkan tipe rekursif
dengan menyisipkan box dalam definisi tipe rekursif.

Sebagai contoh tipe rekursif, mari kita jelajahi cons list. Ini adalah tipe data
yang umum ditemukan dalam bahasa pemrograman fungsional. Tipe cons list
yang akan kita definisikan sangatlah lugas kecuali untuk rekursinya; oleh karena itu, konsep
dalam contoh yang akan kita kerjakan akan berguna kapan pun kamu menghadapi
situasi yang lebih kompleks yang melibatkan tipe rekursif.

<!-- Old headings. Do not remove or links may break. -->

<a id="more-information-about-the-cons-list"></a>

#### Memahami Cons List

Sebuah _cons list_ adalah struktur data yang berasal dari bahasa pemrograman Lisp
dan dialek-dialeknya, tersusun dari pasangan-pasangan bersarang, dan merupakan versi Lisp dari
linked list. Namanya berasal dari fungsi `cons` (singkatan dari _construct
function_) di Lisp yang membangun pasangan baru dari dua argumennya. Dengan
memanggil `cons` pada sebuah pasangan yang terdiri dari sebuah nilai dan pasangan lain, kita bisa
membangun cons list yang tersusun dari pasangan-pasangan rekursif.

Sebagai contoh, berikut adalah representasi pseudocode dari sebuah cons list yang berisi
list `1, 2, 3` dengan setiap pasangan dalam tanda kurung:

```text
(1, (2, (3, Nil)))
```

Setiap item dalam cons list berisi dua elemen: nilai dari item saat ini
dan item berikutnya. Item terakhir dalam list hanya berisi nilai yang disebut
`Nil` tanpa item berikutnya. Sebuah cons list dihasilkan dengan memanggil fungsi
`cons` secara rekursif. Nama kanonik untuk menyatakan base case dari rekursi adalah
`Nil`. Perhatikan bahwa ini tidak sama dengan konsep “null” atau “nil” yang dibahas
di Bab 6, yang merupakan nilai tidak valid atau tidak ada.

Cons list bukanlah struktur data yang umum digunakan di Rust. Sebagian besar waktu
ketika kamu memiliki daftar item di Rust, `Vec<T>` adalah pilihan yang lebih baik untuk digunakan.
Tipe data rekursif lain yang lebih kompleks _memang_ berguna dalam berbagai situasi,
tetapi dengan memulai dari cons list di bab ini, kita bisa menjelajahi bagaimana box
memungkinkan kita mendefinisikan tipe data rekursif tanpa banyak gangguan.

Listing 15-2 berisi definisi enum untuk sebuah cons list. Perhatikan bahwa kode ini
belum akan compile, karena tipe `List` tidak memiliki ukuran yang diketahui, yang
akan kita demonstrasikan.

<Listing number="15-2" file-name="src/main.rs" caption="Percobaan pertama mendefinisikan enum untuk merepresentasikan struktur data cons list dari nilai `i32`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-02/src/main.rs:here}}
```

</Listing>

> Catatan: Kita mengimplementasikan cons list yang hanya menyimpan nilai `i32` untuk
> keperluan contoh ini. Kita bisa saja mengimplementasikannya menggunakan generic, seperti yang kita
> bahas di Bab 10, untuk mendefinisikan tipe cons list yang bisa menyimpan nilai dari
> tipe apa pun.

Menggunakan tipe `List` untuk menyimpan list `1, 2, 3` akan terlihat seperti kode di
Listing 15-3.

<Listing number="15-3" file-name="src/main.rs" caption="Menggunakan enum `List` untuk menyimpan list `1, 2, 3`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-03/src/main.rs:here}}
```

</Listing>

Nilai `Cons` pertama menyimpan `1` dan nilai `List` lainnya. Nilai `List` ini adalah
nilai `Cons` lain yang menyimpan `2` dan nilai `List` lainnya. Nilai `List` ini
adalah satu lagi nilai `Cons` yang menyimpan `3` dan sebuah nilai `List`, yang akhirnya
adalah `Nil`, varian non-rekursif yang menandakan akhir dari list.

Jika kita mencoba meng-compile kode di Listing 15-3, kita akan mendapatkan error yang ditunjukkan di
Listing 15-4.

<Listing number="15-4" caption="Error yang kita dapatkan saat mencoba mendefinisikan enum rekursif">

```console
{{#include ../listings/ch15-smart-pointers/listing-15-03/output.txt}}
```

</Listing>

Error tersebut menunjukkan bahwa tipe ini “has infinite size.” Alasannya adalah kita telah mendefinisikan
`List` dengan varian yang rekursif: Varian tersebut menyimpan nilai lain dari dirinya sendiri
secara langsung. Akibatnya, Rust tidak bisa menentukan berapa banyak ruang yang dibutuhkan untuk menyimpan
nilai `List`. Mari kita uraikan mengapa kita mendapatkan error ini. Pertama, kita akan melihat bagaimana
Rust memutuskan berapa banyak ruang yang dibutuhkan untuk menyimpan nilai dari tipe non-rekursif.

#### Menghitung Ukuran Tipe Non-Rekursif

Ingat kembali enum `Message` yang kita definisikan di Listing 6-2 ketika kita membahas definisi enum
di Bab 6:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```

Untuk menentukan berapa banyak ruang yang dialokasikan untuk sebuah nilai `Message`, Rust memeriksa
setiap varian untuk melihat varian mana yang membutuhkan ruang paling banyak. Rust
melihat bahwa `Message::Quit` tidak membutuhkan ruang apa pun, `Message::Move` membutuhkan cukup
ruang untuk menyimpan dua nilai `i32`, dan seterusnya. Karena hanya satu varian yang akan
digunakan, ruang paling banyak yang dibutuhkan sebuah nilai `Message` adalah ruang yang diperlukan untuk
menyimpan varian terbesarnya.

Bandingkan ini dengan apa yang terjadi ketika Rust mencoba menentukan berapa banyak ruang yang dibutuhkan
tipe rekursif seperti enum `List` di Listing 15-2. Compiler mulai
dengan melihat varian `Cons`, yang menyimpan nilai bertipe `i32` dan nilai
bertipe `List`. Oleh karena itu, `Cons` membutuhkan jumlah ruang yang sama dengan ukuran
sebuah `i32` ditambah ukuran sebuah `List`. Untuk menentukan berapa banyak memori yang dibutuhkan
tipe `List`, compiler melihat varian-variannya, dimulai dengan varian `Cons`.
Varian `Cons` menyimpan nilai bertipe `i32` dan nilai bertipe
`List`, dan proses ini berlanjut tanpa batas, seperti yang ditunjukkan pada Gambar 15-1.

<img alt="An infinite Cons list: a rectangle labeled 'Cons' split into two smaller rectangles. The first smaller rectangle holds the label 'i32', and the second smaller rectangle holds the label 'Cons' and a smaller version of the outer 'Cons' rectangle. The 'Cons' rectangles continue to hold smaller and smaller versions of themselves until the smallest comfortably sized rectangle holds an infinity symbol, indicating that this repetition goes on forever." src="img/trpl15-01.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 15-1: Sebuah `List` tak hingga yang terdiri dari varian
`Cons` tak hingga</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="using-boxt-to-get-a-recursive-type-with-a-known-size"></a>

#### Mendapatkan Tipe Rekursif dengan Ukuran yang Diketahui

Karena Rust tidak bisa menentukan berapa banyak ruang yang dialokasikan untuk tipe yang didefinisikan secara
rekursif, compiler memberikan error dengan saran yang membantu ini:

<!-- manual-regeneration
after doing automatic regeneration, look at listings/ch15-smart-pointers/listing-15-03/output.txt and copy the relevant line
-->

```text
help: insert some indirection (e.g., a `Box`, `Rc`, or `&`) to break the cycle
  |
2 |     Cons(i32, Box<List>),
  |               ++++    +
```

Dalam saran ini, _indirection_ berarti bahwa alih-alih menyimpan nilai
secara langsung, kita harus mengubah struktur data untuk menyimpan nilai secara tidak langsung dengan
menyimpan pointer ke nilai tersebut.

Karena `Box<T>` adalah sebuah pointer, Rust selalu mengetahui berapa banyak ruang yang dibutuhkan
`Box<T>`: Ukuran sebuah pointer tidak berubah berdasarkan jumlah data yang
ditunjuknya. Ini berarti kita bisa menempatkan `Box<T>` di dalam varian `Cons` alih-alih
nilai `List` lain secara langsung. `Box<T>` akan menunjuk ke nilai `List`
berikutnya yang akan berada di heap alih-alih di dalam varian `Cons`.
Secara konseptual, kita masih memiliki sebuah list, yang dibuat dengan list yang menyimpan list lain, tetapi
implementasi ini sekarang lebih seperti menempatkan item-item berdampingan
alih-alih di dalam satu sama lain.

Kita bisa mengubah definisi enum `List` di Listing 15-2 dan penggunaan
`List` di Listing 15-3 menjadi kode di Listing 15-5, yang akan compile.

<Listing number="15-5" file-name="src/main.rs" caption="Definisi `List` yang menggunakan `Box<T>` agar memiliki ukuran yang diketahui">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-05/src/main.rs}}
```

</Listing>

Varian `Cons` membutuhkan ukuran sebuah `i32` ditambah ruang untuk menyimpan data pointer
box tersebut. Varian `Nil` tidak menyimpan nilai apa pun, jadi ia membutuhkan lebih sedikit ruang di
stack daripada varian `Cons`. Sekarang kita tahu bahwa nilai `List` apa pun akan memakan
ukuran sebuah `i32` ditambah ukuran data pointer sebuah box. Dengan menggunakan box,
kita telah memutus rantai rekursif yang tak hingga, sehingga compiler bisa menentukan ukuran
yang dibutuhkan untuk menyimpan nilai `List`. Gambar 15-2 menunjukkan seperti apa varian `Cons`
sekarang.

<img alt="A rectangle labeled 'Cons' split into two smaller rectangles. The first smaller rectangle holds the label 'i32', and the second smaller rectangle holds the label 'Box' with one inner rectangle that contains the label 'usize', representing the finite size of the box's pointer." src="img/trpl15-02.svg" class="center" />

<span class="caption">Gambar 15-2: Sebuah `List` yang tidak berukuran tak hingga,
karena `Cons` menyimpan sebuah `Box`</span>

Box hanya menyediakan indirection dan alokasi heap; box tidak memiliki
kemampuan khusus lainnya, seperti yang akan kita lihat pada tipe smart pointer
lainnya. Box juga tidak memiliki overhead performa yang ditimbulkan oleh kemampuan khusus
tersebut, sehingga box bisa berguna dalam kasus seperti cons list di mana
indirection adalah satu-satunya fitur yang kita butuhkan. Kita akan melihat lebih banyak kasus penggunaan box
di Bab 18.

Tipe `Box<T>` adalah smart pointer karena mengimplementasikan trait `Deref`,
yang memungkinkan nilai `Box<T>` diperlakukan seperti reference. Ketika sebuah nilai `Box<T>`
keluar dari scope, data heap yang ditunjuk box tersebut juga dibersihkan
karena implementasi trait `Drop`. Kedua trait ini akan menjadi
bahkan lebih penting bagi fungsionalitas yang disediakan oleh tipe smart pointer lain yang
akan kita bahas di sisa bab ini. Mari kita jelajahi kedua trait ini
lebih detail.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
