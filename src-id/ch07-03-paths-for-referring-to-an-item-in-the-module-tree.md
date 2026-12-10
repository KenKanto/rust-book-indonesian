## Path untuk Merujuk Item di Pohon Module

Untuk menunjukkan ke Rust di mana menemukan sebuah item di pohon module, kita menggunakan path dengan cara yang sama seperti kita menggunakan path saat menavigasi filesystem. Untuk memanggil sebuah function, kita perlu tahu path-nya.

Sebuah path bisa berbentuk dua macam:

- Sebuah _absolute path_ adalah path lengkap yang dimulai dari crate root; untuk kode dari crate eksternal, absolute path dimulai dengan nama crate, dan untuk kode dari crate saat ini, path dimulai dengan literal `crate`.
- Sebuah _relative path_ dimulai dari module saat ini dan menggunakan `self`, `super`, atau sebuah identifier di module saat ini.

Baik absolute maupun relative path diikuti oleh satu atau lebih identifier yang dipisahkan oleh double colon (`::`).

Kembali ke Listing 7-1, misalkan kita ingin memanggil function `add_to_waitlist`. Ini sama dengan bertanya: Apa path dari function `add_to_waitlist`? Listing 7-3 berisi Listing 7-1 dengan beberapa module dan function yang dihapus.

Kita akan menunjukkan dua cara untuk memanggil function `add_to_waitlist` dari sebuah function baru, `eat_at_restaurant`, yang didefinisikan di crate root. Path-path ini benar, tapi masih ada masalah lain yang akan mencegah contoh ini di-compile apa adanya. Kita akan jelaskan alasannya sebentar lagi.

Function `eat_at_restaurant` adalah bagian dari public API library crate kita, jadi kita menandainya dengan keyword `pub`. Di bagian [“Exposing Paths with the `pub` Keyword”][pub]<!-- ignore -->, kita akan membahas lebih detail tentang `pub`.

<Listing number="7-3" file-name="src/lib.rs" caption="Memanggil function `add_to_waitlist` menggunakan absolute dan relative path">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-03/src/lib.rs}}
```

</Listing>

Pertama kali kita memanggil function `add_to_waitlist` di `eat_at_restaurant`, kita menggunakan absolute path. Function `add_to_waitlist` didefinisikan di crate yang sama dengan `eat_at_restaurant`, yang berarti kita bisa menggunakan keyword `crate` untuk memulai sebuah absolute path. Kita lalu menyertakan setiap module berikutnya sampai kita tiba di `add_to_waitlist`. Kamu bisa membayangkan sebuah filesystem dengan struktur yang sama: Kita akan menentukan path `/front_of_house/hosting/add_to_waitlist` untuk menjalankan program `add_to_waitlist`; menggunakan nama `crate` untuk memulai dari crate root itu seperti menggunakan `/` untuk memulai dari filesystem root di shell kamu.

Kedua kalinya kita memanggil `add_to_waitlist` di `eat_at_restaurant`, kita menggunakan relative path. Path-nya dimulai dengan `front_of_house`, nama module yang didefinisikan pada level yang sama di pohon module dengan `eat_at_restaurant`. Di sini padanan filesystem-nya adalah menggunakan path `front_of_house/hosting/add_to_waitlist`. Memulai dengan nama module berarti path tersebut bersifat relative.

Memilih apakah akan menggunakan relative atau absolute path adalah keputusan yang kamu buat berdasarkan proyek kamu, dan itu tergantung pada apakah kamu lebih mungkin memindahkan kode definisi item secara terpisah dari atau bersama dengan kode yang menggunakan item tersebut. Sebagai contoh, jika kita memindahkan module `front_of_house` dan function `eat_at_restaurant` ke dalam module bernama `customer_experience`, kita perlu memperbarui absolute path ke `add_to_waitlist`, tapi relative path-nya masih tetap valid. Namun, jika kita memindahkan function `eat_at_restaurant` secara terpisah ke dalam module bernama `dining`, absolute path ke pemanggilan `add_to_waitlist` akan tetap sama, tapi relative path-nya perlu diperbarui. Preferensi kita secara umum adalah menentukan absolute path karena lebih mungkin kita ingin memindahkan definisi kode dan pemanggilan item secara independen satu sama lain.

Mari kita coba compile Listing 7-3 dan cari tahu kenapa belum bisa di-compile! Error yang kita dapatkan ditunjukkan di Listing 7-4.

<Listing number="7-4" caption="Error compiler dari build kode di Listing 7-3">

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-03/output.txt}}
```

</Listing>

Pesan error-nya mengatakan bahwa module `hosting` bersifat private. Dengan kata lain, kita punya path yang benar untuk module `hosting` dan function `add_to_waitlist`, tapi Rust tidak mengizinkan kita menggunakannya karena Rust tidak punya akses ke bagian yang private. Di Rust, semua item (function, method, struct, enum, module, dan konstanta) bersifat private terhadap parent module secara default. Jika kamu ingin membuat sebuah item seperti function atau struct menjadi private, kamu menaruhnya di dalam sebuah module.

Item di parent module tidak bisa menggunakan item private di dalam child module, tapi item di child module bisa menggunakan item di module leluhurnya. Ini karena child module membungkus dan menyembunyikan detail implementasinya, tapi child module bisa melihat konteks di mana mereka didefinisikan. Untuk melanjutkan metafora kita, anggap aturan privacy itu seperti ruang belakang sebuah restoran: Apa yang terjadi di sana bersifat private bagi pelanggan restoran, tapi manajer kantor bisa melihat dan melakukan segalanya di restoran yang mereka kelola.

Rust memilih membuat sistem module berfungsi seperti ini supaya menyembunyikan detail implementasi bagian dalam menjadi default. Dengan begitu, kamu tahu bagian mana dari kode dalam yang bisa kamu ubah tanpa merusak kode luar. Namun, Rust memberi kamu opsi untuk mengekspos bagian dalam dari kode child module ke module leluhur luar dengan menggunakan keyword `pub` untuk membuat sebuah item menjadi public.

### Mengekspos Path dengan Keyword `pub`

Mari kita kembali ke error di Listing 7-4 yang memberi tahu kita bahwa module `hosting` bersifat private. Kita ingin function `eat_at_restaurant` di parent module punya akses ke function `add_to_waitlist` di child module, jadi kita menandai module `hosting` dengan keyword `pub`, seperti yang ditunjukkan di Listing 7-5.

<Listing number="7-5" file-name="src/lib.rs" caption="Mendeklarasikan module `hosting` sebagai `pub` agar bisa digunakan dari `eat_at_restaurant`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-05/src/lib.rs:here}}
```

</Listing>

Sayangnya, kode di Listing 7-5 masih menghasilkan error compiler, seperti yang ditunjukkan di Listing 7-6.

<Listing number="7-6" caption="Error compiler dari build kode di Listing 7-5">

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-05/output.txt}}
```

</Listing>

Apa yang terjadi? Menambahkan keyword `pub` di depan `mod hosting` membuat module tersebut menjadi public. Dengan perubahan ini, jika kita bisa mengakses `front_of_house`, kita bisa mengakses `hosting`. Tapi _isi_ dari `hosting` masih bersifat private; membuat module menjadi public tidak membuat isinya menjadi public. Keyword `pub` pada sebuah module hanya mengizinkan kode di module leluhurnya untuk merujuk ke module itu, bukan mengakses kode di dalamnya. Karena module adalah container, tidak banyak yang bisa kita lakukan hanya dengan membuat module menjadi public; kita perlu melangkah lebih jauh dan memilih untuk membuat satu atau lebih item di dalam module tersebut menjadi public juga.

Error di Listing 7-6 mengatakan bahwa function `add_to_waitlist` bersifat private. Aturan privacy berlaku untuk struct, enum, function, dan method sama seperti untuk module.

Mari kita juga membuat function `add_to_waitlist` menjadi public dengan menambahkan keyword `pub` sebelum definisinya, seperti di Listing 7-7.

<Listing number="7-7" file-name="src/lib.rs" caption="Menambahkan keyword `pub` ke `mod hosting` dan `fn add_to_waitlist` memungkinkan kita memanggil function tersebut dari `eat_at_restaurant`.">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-07/src/lib.rs:here}}
```

</Listing>

Sekarang kode tersebut akan di-compile! Untuk melihat kenapa menambahkan keyword `pub` memungkinkan kita menggunakan path-path ini di `eat_at_restaurant` sesuai dengan aturan privacy, mari kita lihat absolute dan relative path-nya.

Di absolute path, kita mulai dengan `crate`, root dari pohon module crate kita. Module `front_of_house` didefinisikan di crate root. Meskipun `front_of_house` tidak public, karena function `eat_at_restaurant` didefinisikan di module yang sama dengan `front_of_house` (yaitu, `eat_at_restaurant` dan `front_of_house` adalah sibling), kita bisa merujuk ke `front_of_house` dari `eat_at_restaurant`. Berikutnya adalah module `hosting` yang ditandai dengan `pub`. Kita bisa mengakses parent module dari `hosting`, jadi kita bisa mengakses `hosting`. Terakhir, function `add_to_waitlist` ditandai dengan `pub`, dan kita bisa mengakses parent module-nya, jadi pemanggilan function ini berhasil!

Di relative path, logikanya sama dengan absolute path kecuali untuk langkah pertama: Alih-alih memulai dari crate root, path-nya dimulai dari `front_of_house`. Module `front_of_house` didefinisikan di dalam module yang sama dengan `eat_at_restaurant`, jadi relative path yang dimulai dari module tempat `eat_at_restaurant` didefinisikan berhasil. Lalu, karena `hosting` dan `add_to_waitlist` ditandai dengan `pub`, sisa path-nya berhasil, dan pemanggilan function ini valid!

Jika kamu berencana membagikan library crate kamu supaya proyek lain bisa menggunakan kode kamu, public API kamu adalah kontrak kamu dengan pengguna crate kamu yang menentukan bagaimana mereka bisa berinteraksi dengan kode kamu. Ada banyak pertimbangan seputar mengelola perubahan pada public API kamu agar lebih mudah bagi orang lain untuk bergantung pada crate kamu. Pertimbangan-pertimbangan ini di luar cakupan buku ini; jika kamu tertarik dengan topik ini, lihat [the Rust API Guidelines][api-guidelines].

> #### Praktik Terbaik untuk Package dengan Binary dan Library
>
> Kita sudah menyebutkan bahwa sebuah package bisa berisi crate root binary _src/main.rs_ sekaligus crate root library _src/lib.rs_, dan kedua crate tersebut akan memiliki nama package secara default. Biasanya, package dengan pola yang berisi library dan binary crate ini akan memiliki kode secukupnya di binary crate untuk memulai sebuah executable yang memanggil kode yang didefinisikan di library crate. Ini memungkinkan proyek lain memanfaatkan sebagian besar fungsionalitas yang disediakan package tersebut karena kode library crate-nya bisa dibagikan.
>
> Pohon module sebaiknya didefinisikan di _src/lib.rs_. Lalu, item public apa pun bisa digunakan di binary crate dengan memulai path dengan nama package. Binary crate menjadi pengguna library crate sama seperti crate yang sepenuhnya eksternal akan menggunakan library crate: Binary crate hanya bisa menggunakan public API. Ini membantu kamu merancang API yang baik; kamu bukan hanya penulisnya, tapi kamu juga kliennya!
>
> Di [Bab 12][ch12]<!-- ignore -->, kita akan mendemonstrasikan praktik organisasi ini dengan sebuah program command line yang akan berisi binary crate sekaligus library crate.

### Memulai Relative Path dengan `super`

Kita bisa membangun relative path yang dimulai di parent module, alih-alih di module saat ini atau crate root, dengan menggunakan `super` di awal path. Ini seperti memulai path filesystem dengan sintaks `..` yang berarti pergi ke direktori induk. Menggunakan `super` memungkinkan kita merujuk ke sebuah item yang kita tahu ada di parent module, yang bisa mempermudah penataan ulang pohon module ketika module tersebut sangat terkait dengan parent-nya tapi parent-nya mungkin dipindahkan ke tempat lain di pohon module suatu hari nanti.

Perhatikan kode di Listing 7-8 yang memodelkan situasi di mana seorang chef memperbaiki pesanan yang salah dan secara pribadi membawanya ke pelanggan. Function `fix_incorrect_order` yang didefinisikan di module `back_of_house` memanggil function `deliver_order` yang didefinisikan di parent module dengan menentukan path ke `deliver_order`, dimulai dengan `super`.

<Listing number="7-8" file-name="src/lib.rs" caption="Memanggil sebuah function menggunakan relative path yang dimulai dengan `super`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-08/src/lib.rs}}
```

</Listing>

Function `fix_incorrect_order` ada di module `back_of_house`, jadi kita bisa menggunakan `super` untuk pergi ke parent module dari `back_of_house`, yang dalam kasus ini adalah `crate`, root-nya. Dari sana, kita mencari `deliver_order` dan menemukannya. Berhasil! Kita pikir module `back_of_house` dan function `deliver_order` kemungkinan akan tetap dalam hubungan yang sama satu sama lain dan dipindahkan bersama jika kita memutuskan untuk menata ulang pohon module crate tersebut. Oleh karena itu, kita menggunakan `super` supaya kita punya lebih sedikit tempat untuk memperbarui kode di masa depan jika kode ini dipindahkan ke module yang berbeda.

### Membuat Struct dan Enum Menjadi Public

Kita juga bisa menggunakan `pub` untuk menandai struct dan enum sebagai public, tapi ada beberapa detail tambahan dalam penggunaan `pub` dengan struct dan enum. Jika kita menggunakan `pub` sebelum definisi struct, kita membuat struct tersebut menjadi public, tapi field-field struct tersebut masih bersifat private. Kita bisa membuat setiap field menjadi public atau tidak secara kasus per kasus. Di Listing 7-9, kita mendefinisikan struct `back_of_house::Breakfast` yang public dengan field `toast` yang public tapi field `seasonal_fruit` yang private. Ini memodelkan kasus di sebuah restoran di mana pelanggan bisa memilih jenis roti yang disertakan dalam hidangan, tapi chef memutuskan buah mana yang menemani hidangan berdasarkan apa yang sedang musim dan tersedia. Buah yang tersedia berubah dengan cepat, jadi pelanggan tidak bisa memilih buahnya atau bahkan melihat buah apa yang akan mereka dapatkan.

<Listing number="7-9" file-name="src/lib.rs" caption="Sebuah struct dengan beberapa field public dan beberapa field private">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-09/src/lib.rs}}
```

</Listing>

Karena field `toast` di struct `back_of_house::Breakfast` bersifat public, di `eat_at_restaurant` kita bisa menulis dan membaca field `toast` menggunakan dot notation. Perhatikan bahwa kita tidak bisa menggunakan field `seasonal_fruit` di `eat_at_restaurant`, karena `seasonal_fruit` bersifat private. Coba hapus komentar pada baris yang memodifikasi nilai field `seasonal_fruit` untuk melihat error apa yang kamu dapatkan!

Juga, perhatikan bahwa karena `back_of_house::Breakfast` memiliki field private, struct tersebut perlu menyediakan sebuah associated function public yang mengonstruksi instance dari `Breakfast` (kita menamainya `summer` di sini). Jika `Breakfast` tidak memiliki function seperti itu, kita tidak bisa membuat instance dari `Breakfast` di `eat_at_restaurant`, karena kita tidak bisa menetapkan nilai field `seasonal_fruit` yang private di `eat_at_restaurant`.

Sebaliknya, jika kita membuat sebuah enum menjadi public, semua variant-nya lalu menjadi public. Kita hanya perlu `pub` sebelum keyword `enum`, seperti yang ditunjukkan di Listing 7-10.

<Listing number="7-10" file-name="src/lib.rs" caption="Menandai sebuah enum sebagai public membuat semua variant-nya menjadi public.">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-10/src/lib.rs}}
```

</Listing>

Karena kita membuat enum `Appetizer` menjadi public, kita bisa menggunakan variant `Soup` dan `Salad` di `eat_at_restaurant`.

Enum tidak terlalu berguna kecuali variant-nya bersifat public; akan merepotkan jika harus menganotasi semua variant enum dengan `pub` di setiap kasus, jadi default untuk variant enum adalah public. Struct sering berguna tanpa field-nya bersifat public, jadi field struct mengikuti aturan umum bahwa semuanya bersifat private secara default kecuali dianotasi dengan `pub`.

Ada satu situasi lagi yang melibatkan `pub` yang belum kita bahas, dan itu adalah fitur sistem module terakhir kita: keyword `use`. Kita akan membahas `use` sendiri dulu, lalu kita akan menunjukkan cara menggabungkan `pub` dan `use`.

[pub]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[api-guidelines]: https://rust-lang.github.io/api-guidelines/
[ch12]: ch12-00-an-io-project.html
