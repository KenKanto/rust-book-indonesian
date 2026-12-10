<!-- Old headings. Do not remove or links may break. -->

<a id="treating-smart-pointers-like-regular-references-with-the-deref-trait"></a>
<a id="treating-smart-pointers-like-regular-references-with-deref"></a>

## Memperlakukan Smart Pointer Seperti Reference Biasa

Mengimplementasikan trait `Deref` memungkinkan kamu menyesuaikan perilaku
_operator dereference_ `*` (jangan tertukar dengan operator perkalian atau glob).
Dengan mengimplementasikan `Deref` sedemikian rupa sehingga sebuah smart pointer
bisa diperlakukan seperti reference biasa, kamu bisa menulis kode yang beroperasi
pada reference dan menggunakan kode itu dengan smart pointer juga.

Mari kita lihat dulu bagaimana operator dereference bekerja dengan reference
biasa. Lalu, kita akan mencoba mendefinisikan tipe kustom yang berperilaku
seperti `Box<T>` dan melihat kenapa operator dereference tidak bekerja seperti
pada reference untuk tipe baru yang kita definisikan. Kita akan mengeksplorasi
bagaimana mengimplementasikan trait `Deref` memungkinkan smart pointer bekerja
dengan cara yang mirip dengan reference. Setelah itu, kita akan melihat fitur
deref coercion di Rust dan bagaimana fitur ini memungkinkan kita bekerja dengan
reference maupun smart pointer.

<!-- Old headings. Do not remove or links may break. -->

<a id="following-the-pointer-to-the-value-with-the-dereference-operator"></a>
<a id="following-the-pointer-to-the-value"></a>

### Mengikuti Reference ke Nilainya

Reference biasa adalah salah satu jenis pointer, dan salah satu cara memikirkan
pointer adalah sebagai panah ke sebuah nilai yang disimpan di tempat lain. Di
Listing 15-6, kita membuat reference ke sebuah nilai `i32` lalu menggunakan
operator dereference untuk mengikuti reference tersebut ke nilainya.

<Listing number="15-6" file-name="src/main.rs" caption="Menggunakan operator dereference untuk mengikuti reference ke sebuah nilai `i32`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-06/src/main.rs}}
```

</Listing>

Variabel `x` menyimpan nilai `i32` yaitu `5`. Kita set `y` sama dengan reference
ke `x`. Kita bisa memastikan bahwa `x` sama dengan `5`. Namun, kalau kita ingin
membuat assertion tentang nilai di `y`, kita harus menggunakan `*y` untuk
mengikuti reference ke nilai yang ditunjuknya (makanya disebut _dereference_)
supaya compiler bisa membandingkan nilai sebenarnya. Setelah kita melakukan
dereference pada `y`, kita punya akses ke nilai integer yang ditunjuk `y` yang
bisa kita bandingkan dengan `5`.

Kalau kita mencoba menulis `assert_eq!(5, y);` sebagai gantinya, kita akan
mendapatkan error kompilasi ini:

```console
{{#include ../listings/ch15-smart-pointers/output-only-01-comparing-to-reference/output.txt}}
```

Membandingkan sebuah angka dengan reference ke sebuah angka tidak diperbolehkan
karena keduanya tipe yang berbeda. Kita harus menggunakan operator dereference
untuk mengikuti reference ke nilai yang ditunjuknya.

### Menggunakan `Box<T>` Seperti Reference

Kita bisa menulis ulang kode di Listing 15-6 untuk menggunakan `Box<T>` alih-alih
reference; operator dereference yang digunakan pada `Box<T>` di Listing 15-7
berfungsi dengan cara yang sama seperti operator dereference yang digunakan pada
reference di Listing 15-6.

<Listing number="15-7" file-name="src/main.rs" caption="Menggunakan operator dereference pada sebuah `Box<i32>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-07/src/main.rs}}
```

</Listing>

Perbedaan utama antara Listing 15-7 dan Listing 15-6 adalah di sini kita set `y`
menjadi instance dari box yang menunjuk ke nilai salinan dari `x`, bukan
reference yang menunjuk ke nilai `x`. Di assertion terakhir, kita bisa
menggunakan operator dereference untuk mengikuti pointer milik box dengan cara
yang sama seperti saat `y` adalah reference. Selanjutnya, kita akan
mengeksplorasi apa yang istimewa dari `Box<T>` sehingga memungkinkan kita
menggunakan operator dereference dengan mendefinisikan tipe box kita sendiri.

### Mendefinisikan Smart Pointer Kita Sendiri

Mari kita bangun tipe wrapper yang mirip dengan tipe `Box<T>` yang disediakan
standard library untuk merasakan bagaimana tipe smart pointer berperilaku
berbeda dari reference secara default. Lalu, kita akan melihat bagaimana
menambahkan kemampuan untuk menggunakan operator dereference.

> Catatan: Ada satu perbedaan besar antara tipe `MyBox<T>` yang akan kita bangun
> dan `Box<T>` yang asli: versi kita tidak akan menyimpan datanya di heap. Kita
> memfokuskan contoh ini pada `Deref`, jadi di mana data sebenarnya disimpan
> kurang penting dibandingkan perilaku mirip pointer-nya.

Tipe `Box<T>` pada akhirnya didefinisikan sebagai tuple struct dengan satu
elemen, jadi Listing 15-8 mendefinisikan tipe `MyBox<T>` dengan cara yang sama.
Kita juga akan mendefinisikan function `new` untuk menyesuaikan function `new`
yang didefinisikan pada `Box<T>`.

<Listing number="15-8" file-name="src/main.rs" caption="Mendefinisikan tipe `MyBox<T>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-08/src/main.rs:here}}
```

</Listing>

Kita mendefinisikan struct bernama `MyBox` dan mendeklarasikan parameter generic
`T` karena kita ingin tipe kita bisa menyimpan nilai dari tipe apa pun. Tipe
`MyBox` adalah tuple struct dengan satu elemen bertipe `T`. Function
`MyBox::new` menerima satu parameter bertipe `T` dan mengembalikan instance
`MyBox` yang menyimpan nilai yang diberikan.

Mari kita coba menambahkan function `main` di Listing 15-7 ke Listing 15-8 dan
mengubahnya untuk menggunakan tipe `MyBox<T>` yang telah kita definisikan
alih-alih `Box<T>`. Kode di Listing 15-9 tidak akan compile, karena Rust tidak
tahu bagaimana melakukan dereference pada `MyBox`.

<Listing number="15-9" file-name="src/main.rs" caption="Mencoba menggunakan `MyBox<T>` dengan cara yang sama seperti kita menggunakan reference dan `Box<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-09/src/main.rs:here}}
```

</Listing>

Berikut error kompilasi yang dihasilkan:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-09/output.txt}}
```

Tipe `MyBox<T>` kita tidak bisa di-dereference karena kita belum
mengimplementasikan kemampuan itu pada tipe kita. Untuk mengaktifkan
dereferencing dengan operator `*`, kita mengimplementasikan trait `Deref`.

<!-- Old headings. Do not remove or links may break. -->

<a id="treating-a-type-like-a-reference-by-implementing-the-deref-trait"></a>

### Mengimplementasikan Trait `Deref`

Seperti yang dibahas di [“Implementing a Trait on a Type”][impl-trait]<!-- ignore --> di
Bab 10, untuk mengimplementasikan sebuah trait kita perlu menyediakan
implementasi untuk method-method yang dibutuhkan trait tersebut. Trait `Deref`,
yang disediakan standard library, mengharuskan kita mengimplementasikan satu
method bernama `deref` yang meminjam `self` dan mengembalikan reference ke data
di dalamnya. Listing 15-10 berisi implementasi `Deref` untuk ditambahkan ke
definisi `MyBox<T>`.

<Listing number="15-10" file-name="src/main.rs" caption="Mengimplementasikan `Deref` pada `MyBox<T>`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-10/src/main.rs:here}}
```

</Listing>

Sintaks `type Target = T;` mendefinisikan associated type untuk digunakan oleh
trait `Deref`. Associated type adalah cara yang sedikit berbeda untuk
mendeklarasikan parameter generic, tapi kamu tidak perlu mengkhawatirkannya
sekarang; kita akan membahasnya lebih detail di Bab 20.

Kita mengisi body method `deref` dengan `&self.0` sehingga `deref` mengembalikan
reference ke nilai yang ingin kita akses dengan operator `*`; ingat dari
[“Creating Different Types with Tuple Structs”][tuple-structs]<!--
ignore --> di Bab 5 bahwa `.0` mengakses nilai pertama dalam tuple struct.
Function `main` di Listing 15-9 yang memanggil `*` pada nilai `MyBox<T>` sekarang
sudah compile, dan assertion-nya lolos!

Tanpa trait `Deref`, compiler hanya bisa melakukan dereference pada reference
`&`. Method `deref` memberi compiler kemampuan untuk mengambil nilai dari tipe
apa pun yang mengimplementasikan `Deref` dan memanggil method `deref` untuk
mendapatkan reference yang ia tahu cara melakukan dereference-nya.

Saat kita menulis `*y` di Listing 15-9, di balik layar Rust sebenarnya
menjalankan kode ini:

```rust,ignore
*(y.deref())
```

Rust mengganti operator `*` dengan pemanggilan method `deref` lalu dereference
biasa supaya kita tidak perlu memikirkan apakah kita perlu memanggil method
`deref` atau tidak. Fitur Rust ini memungkinkan kita menulis kode yang
berfungsi identik baik kita punya reference biasa maupun tipe yang
mengimplementasikan `Deref`.

Alasan method `deref` mengembalikan reference ke sebuah nilai, dan bahwa
dereference biasa di luar tanda kurung dalam `*(y.deref())` masih diperlukan,
berkaitan dengan ownership system. Kalau method `deref` mengembalikan nilai
secara langsung alih-alih reference ke nilai tersebut, nilainya akan di-move
keluar dari `self`. Kita tidak ingin mengambil ownership atas nilai di dalam
`MyBox<T>` dalam kasus ini atau di sebagian besar kasus saat kita menggunakan
operator dereference.

Perhatikan bahwa operator `*` diganti dengan pemanggilan method `deref` lalu
pemanggilan operator `*` hanya sekali, setiap kali kita menggunakan `*` di kode
kita. Karena penggantian operator `*` tidak berulang secara tak terbatas, kita
akhirnya mendapatkan data bertipe `i32`, yang cocok dengan `5` di `assert_eq!`
pada Listing 15-9.

<!-- Old headings. Do not remove or links may break. -->

<a id="implicit-deref-coercions-with-functions-and-methods"></a>
<a id="using-deref-coercions-in-functions-and-methods"></a>

### Menggunakan Deref Coercion di Function dan Method

_Deref coercion_ mengonversi reference ke sebuah tipe yang mengimplementasikan
trait `Deref` menjadi reference ke tipe lain. Sebagai contoh, deref coercion
bisa mengonversi `&String` menjadi `&str` karena `String` mengimplementasikan
trait `Deref` sedemikian rupa sehingga mengembalikan `&str`. Deref coercion
adalah kemudahan yang dilakukan Rust pada argumen function dan method, dan ini
hanya bekerja pada tipe yang mengimplementasikan trait `Deref`. Ini terjadi
secara otomatis saat kita memberikan reference ke nilai dari tipe tertentu
sebagai argumen ke function atau method yang tipe parameternya tidak cocok
dengan definisi function atau method tersebut. Rangkaian pemanggilan method
`deref` mengonversi tipe yang kita berikan menjadi tipe yang dibutuhkan
parameter.

Deref coercion ditambahkan ke Rust supaya programmer yang menulis pemanggilan
function dan method tidak perlu menambahkan terlalu banyak reference dan
dereference eksplisit dengan `&` dan `*`. Fitur deref coercion juga memungkinkan
kita menulis lebih banyak kode yang bisa bekerja untuk reference maupun smart
pointer.

Untuk melihat deref coercion beraksi, mari kita gunakan tipe `MyBox<T>` yang
kita definisikan di Listing 15-8 serta implementasi `Deref` yang kita tambahkan
di Listing 15-10. Listing 15-11 menunjukkan definisi sebuah function yang punya
parameter string slice.

<Listing number="15-11" file-name="src/main.rs" caption="Function `hello` yang punya parameter `name` bertipe `&str`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-11/src/main.rs:here}}
```

</Listing>

Kita bisa memanggil function `hello` dengan string slice sebagai argumen, seperti
`hello("Rust");`, misalnya. Deref coercion memungkinkan kita memanggil `hello`
dengan reference ke nilai bertipe `MyBox<String>`, seperti yang ditunjukkan di
Listing 15-12.

<Listing number="15-12" file-name="src/main.rs" caption="Memanggil `hello` dengan reference ke nilai `MyBox<String>`, yang berfungsi karena deref coercion">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-12/src/main.rs:here}}
```

</Listing>

Di sini kita memanggil function `hello` dengan argumen `&m`, yang merupakan
reference ke nilai `MyBox<String>`. Karena kita mengimplementasikan trait
`Deref` pada `MyBox<T>` di Listing 15-10, Rust bisa mengubah `&MyBox<String>`
menjadi `&String` dengan memanggil `deref`. Standard library menyediakan
implementasi `Deref` pada `String` yang mengembalikan string slice, dan ini ada
di dokumentasi API untuk `Deref`. Rust memanggil `deref` lagi untuk mengubah
`&String` menjadi `&str`, yang cocok dengan definisi function `hello`.

Kalau Rust tidak mengimplementasikan deref coercion, kita harus menulis kode di
Listing 15-13 alih-alih kode di Listing 15-12 untuk memanggil `hello` dengan
nilai bertipe `&MyBox<String>`.

<Listing number="15-13" file-name="src/main.rs" caption="Kode yang harus kita tulis kalau Rust tidak punya deref coercion">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-13/src/main.rs:here}}
```

</Listing>

`(*m)` melakukan dereference pada `MyBox<String>` menjadi `String`. Lalu, `&`
dan `[..]` mengambil string slice dari `String` yang sama dengan seluruh string
untuk menyesuaikan signature `hello`. Kode tanpa deref coercion ini lebih sulit
dibaca, ditulis, dan dipahami dengan semua simbol yang terlibat. Deref coercion
memungkinkan Rust menangani konversi-konversi ini untuk kita secara otomatis.

Saat trait `Deref` didefinisikan untuk tipe-tipe yang terlibat, Rust akan
menganalisis tipe-tipe tersebut dan menggunakan `Deref::deref` sebanyak yang
diperlukan untuk mendapatkan reference yang cocok dengan tipe parameter.
Berapa kali `Deref::deref` perlu disisipkan diselesaikan saat compile time, jadi
tidak ada penalti runtime untuk memanfaatkan deref coercion!

<!-- Old headings. Do not remove or links may break. -->

<a id="how-deref-coercion-interacts-with-mutability"></a>

### Menangani Deref Coercion dengan Mutable Reference

Mirip dengan bagaimana kamu menggunakan trait `Deref` untuk menimpa operator `*`
pada immutable reference, kamu bisa menggunakan trait `DerefMut` untuk menimpa
operator `*` pada mutable reference.

Rust melakukan deref coercion saat ia menemukan tipe dan implementasi trait
dalam tiga kasus:

1. Dari `&T` ke `&U` saat `T: Deref<Target=U>`
2. Dari `&mut T` ke `&mut U` saat `T: DerefMut<Target=U>`
3. Dari `&mut T` ke `&U` saat `T: Deref<Target=U>`

Dua kasus pertama sama kecuali yang kedua mengimplementasikan mutability. Kasus
pertama menyatakan bahwa kalau kamu punya `&T`, dan `T` mengimplementasikan
`Deref` ke suatu tipe `U`, kamu bisa mendapatkan `&U` secara transparan. Kasus
kedua menyatakan bahwa deref coercion yang sama terjadi untuk mutable reference.

Kasus ketiga lebih rumit: Rust juga akan meng-coerce mutable reference menjadi
immutable reference. Tapi kebalikannya _tidak_ mungkin: immutable reference
tidak akan pernah di-coerce menjadi mutable reference. Karena aturan borrowing,
kalau kamu punya mutable reference, mutable reference itu harus menjadi
satu-satunya reference ke data tersebut (kalau tidak, programnya tidak akan
compile). Mengonversi satu mutable reference menjadi satu immutable reference
tidak akan pernah melanggar aturan borrowing. Mengonversi immutable reference
menjadi mutable reference akan mengharuskan bahwa immutable reference awal
adalah satu-satunya immutable reference ke data tersebut, tapi aturan borrowing
tidak menjamin itu. Oleh karena itu, Rust tidak bisa membuat asumsi bahwa
mengonversi immutable reference menjadi mutable reference itu mungkin.

[impl-trait]: ch10-02-traits.html#implementing-a-trait-on-a-type
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
