## Membawa Path ke Scope dengan Keyword `use`

Menuliskan path secara lengkap setiap kali memanggil function bisa terasa tidak nyaman dan berulang. Di Listing 7-7, baik kita memilih path absolut maupun relatif ke function `add_to_waitlist`, setiap kali kita ingin memanggil `add_to_waitlist` kita juga harus menyebutkan `front_of_house` dan `hosting`. Untungnya, ada cara untuk menyederhanakan proses ini: kita bisa membuat shortcut ke sebuah path dengan keyword `use` sekali saja, lalu menggunakan nama yang lebih pendek di mana pun dalam scope tersebut.

Di Listing 7-11, kita membawa module `crate::front_of_house::hosting` ke dalam scope function `eat_at_restaurant` sehingga kita hanya perlu menyebutkan `hosting::add_to_waitlist` untuk memanggil function `add_to_waitlist` di dalam `eat_at_restaurant`.

<Listing number="7-11" file-name="src/lib.rs" caption="Membawa module ke scope dengan `use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-11/src/lib.rs}}
```

</Listing>

Menambahkan `use` dan sebuah path di dalam scope mirip dengan membuat symbolic link di filesystem. Dengan menambahkan `use crate::front_of_house::hosting` di crate root, `hosting` sekarang menjadi nama yang valid di scope tersebut, seolah-olah module `hosting` didefinisikan langsung di crate root. Path yang dibawa ke scope dengan `use` juga tetap memeriksa privacy, seperti path lainnya.

Perhatikan bahwa `use` hanya membuat shortcut untuk scope tertentu tempat `use` tersebut berada. Listing 7-12 memindahkan function `eat_at_restaurant` ke dalam child module baru bernama `customer`, yang kemudian menjadi scope berbeda dari statement `use`, sehingga body function tersebut tidak akan compile.

<Listing number="7-12" file-name="src/lib.rs" caption="Statement `use` hanya berlaku di scope tempat ia berada.">

```rust,noplayground,test_harness,does_not_compile,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-12/src/lib.rs}}
```

</Listing>

Error dari compiler menunjukkan bahwa shortcut tersebut tidak lagi berlaku di dalam module `customer`:

```console
{{#include ../listings/ch07-managing-growing-projects/listing-07-12/output.txt}}
```

Perhatikan juga ada peringatan bahwa `use` tersebut tidak lagi digunakan di scope-nya! Untuk memperbaiki masalah ini, pindahkan juga `use` ke dalam module `customer`, atau rujuk shortcut tersebut di parent module dengan `super::hosting` di dalam child module `customer`.

### Membuat Path `use` yang Idiomatik

Di Listing 7-11, kamu mungkin bertanya-tanya kenapa kita menyebutkan `use crate::front_of_house::hosting` lalu memanggil `hosting::add_to_waitlist` di `eat_at_restaurant`, bukan menyebutkan path `use` sampai ke function `add_to_waitlist` untuk mendapatkan hasil yang sama, seperti di Listing 7-13.

<Listing number="7-13" file-name="src/lib.rs" caption="Membawa function `add_to_waitlist` ke scope dengan `use`, yang tidak idiomatik">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-13/src/lib.rs}}
```

</Listing>

Meskipun Listing 7-11 dan Listing 7-13 sama-sama mencapai tujuan yang sama, Listing 7-11 adalah cara idiomatik untuk membawa sebuah function ke scope dengan `use`. Membawa parent module dari function tersebut ke scope dengan `use` berarti kita harus menyebutkan parent module saat memanggil function. Menyebutkan parent module saat memanggil function membuat jelas bahwa function tersebut bukan didefinisikan secara lokal, sekaligus meminimalkan pengulangan path lengkap. Kode di Listing 7-13 tidak jelas di mana `add_to_waitlist` didefinisikan.

Di sisi lain, saat membawa struct, enum, dan item lainnya dengan `use`, cara idiomatiknya adalah menyebutkan path lengkap. Listing 7-14 menunjukkan cara idiomatik untuk membawa struct `HashMap` dari standard library ke dalam scope sebuah binary crate.

<Listing number="7-14" file-name="src/main.rs" caption="Membawa `HashMap` ke scope dengan cara idiomatik">

```rust
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-14/src/main.rs}}
```

</Listing>

Tidak ada alasan kuat di balik idiom ini: ini hanyalah konvensi yang muncul, dan orang-orang sudah terbiasa membaca serta menulis kode Rust dengan cara ini.

Pengecualian dari idiom ini adalah jika kita membawa dua item dengan nama yang sama ke scope menggunakan statement `use`, karena Rust tidak mengizinkannya. Listing 7-15 menunjukkan cara membawa dua tipe `Result` ke scope yang memiliki nama sama tetapi parent module berbeda, dan cara merujuknya.

<Listing number="7-15" file-name="src/lib.rs" caption="Membawa dua tipe dengan nama sama ke scope yang sama memerlukan penggunaan parent module masing-masing.">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-15/src/lib.rs:here}}
```

</Listing>

Seperti yang bisa kamu lihat, penggunaan parent module membedakan kedua tipe `Result` tersebut. Jika sebaliknya kita menyebutkan `use std::fmt::Result` dan `use std::io::Result`, kita akan memiliki dua tipe `Result` di scope yang sama, dan Rust tidak akan tahu mana yang kita maksud saat kita menggunakan `Result`.

### Memberikan Nama Baru dengan Keyword `as`

Ada solusi lain untuk masalah membawa dua tipe dengan nama sama ke scope yang sama dengan `use`: setelah path, kita bisa menyebutkan `as` dan nama lokal baru, atau _alias_, untuk tipe tersebut. Listing 7-16 menunjukkan cara lain untuk menulis kode di Listing 7-15 dengan mengganti nama salah satu dari dua tipe `Result` menggunakan `as`.

<Listing number="7-16" file-name="src/lib.rs" caption="Mengganti nama sebuah tipe saat dibawa ke scope dengan keyword `as`">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-16/src/lib.rs:here}}
```

</Listing>

Di statement `use` kedua, kita memilih nama baru `IoResult` untuk tipe `std::io::Result`, yang tidak akan bentrok dengan `Result` dari `std::fmt` yang juga kita bawa ke scope. Listing 7-15 dan Listing 7-16 sama-sama dianggap idiomatik, jadi pilihan ada di tanganmu!

### Re-export Nama dengan `pub use`

Saat kita membawa sebuah nama ke scope dengan keyword `use`, nama tersebut bersifat private terhadap scope tempat kita mengimpornya. Untuk memungkinkan kode di luar scope tersebut merujuk nama itu seolah-olah didefinisikan di scope tersebut, kita bisa menggabungkan `pub` dan `use`. Teknik ini disebut _re-exporting_ karena kita membawa sebuah item ke scope tetapi juga membuat item tersebut tersedia bagi orang lain untuk dibawa ke scope mereka.

Listing 7-17 menunjukkan kode di Listing 7-11 dengan `use` di root module diubah menjadi `pub use`.

<Listing number="7-17" file-name="src/lib.rs" caption="Membuat sebuah nama tersedia bagi kode mana pun untuk digunakan dari scope baru dengan `pub use`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-17/src/lib.rs}}
```

</Listing>

Sebelum perubahan ini, kode eksternal harus memanggil function `add_to_waitlist` dengan menggunakan path `restaurant::front_of_house::hosting::add_to_waitlist()`, yang juga mengharuskan module `front_of_house` ditandai sebagai `pub`. Sekarang setelah `pub use` ini me-re-export module `hosting` dari root module, kode eksternal bisa menggunakan path `restaurant::hosting::add_to_waitlist()` sebagai gantinya.

Re-exporting berguna ketika struktur internal kodemu berbeda dari cara programmer yang memanggil kodemu memikirkan domain tersebut. Misalnya, dalam metafora restoran ini, orang-orang yang menjalankan restoran memikirkan "front of house" dan "back of house." Tetapi pelanggan yang mengunjungi restoran mungkin tidak akan memikirkan bagian-bagian restoran dengan istilah tersebut. Dengan `pub use`, kita bisa menulis kode kita dengan satu struktur tetapi mengekspos struktur yang berbeda. Melakukan hal ini membuat library kita tertata rapi bagi programmer yang mengerjakan library maupun programmer yang memanggil library. Kita akan melihat contoh lain dari `pub use` dan bagaimana pengaruhnya terhadap dokumentasi crate-mu di [“Exporting a Convenient Public API”][ch14-pub-use]<!-- ignore --> di Bab 14.

### Menggunakan Package Eksternal

Di Bab 2, kita membuat proyek permainan tebak angka yang menggunakan package eksternal bernama `rand` untuk mendapatkan angka acak. Untuk menggunakan `rand` di proyek kita, kita menambahkan baris ini ke _Cargo.toml_:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch02-00-guessing-game-tutorial.md
* ch14-03-cargo-workspaces.md
-->

<Listing file-name="Cargo.toml">

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:9:}}
```

</Listing>

Menambahkan `rand` sebagai dependency di _Cargo.toml_ memberi tahu Cargo untuk mengunduh package `rand` dan dependency apa pun dari [crates.io](https://crates.io/) serta membuat `rand` tersedia untuk proyek kita.

Kemudian, untuk membawa definisi-definisi `rand` ke dalam scope package kita, kita menambahkan baris `use` yang dimulai dengan nama crate, `rand`, dan mendaftar item yang ingin kita bawa ke scope. Ingat kembali bahwa di [“Generating a Random Number”][rand]<!-- ignore --> di Bab 2, kita membawa item di module `rand::prelude` ke scope dan memanggil function `rand::rng`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:ch07-04}}
```

Anggota komunitas Rust telah membuat banyak package tersedia di [crates.io](https://crates.io/), dan menarik salah satunya ke dalam package-mu melibatkan langkah-langkah yang sama: mendaftarkannya di file _Cargo.toml_ package-mu dan menggunakan `use` untuk membawa item dari crate mereka ke scope.

Perhatikan bahwa library standar `std` juga merupakan crate yang eksternal terhadap package kita. Karena standard library dikirim bersama bahasa Rust, kita tidak perlu mengubah _Cargo.toml_ untuk menyertakan `std`. Tetapi kita tetap perlu merujuknya dengan `use` untuk membawa item dari sana ke scope package kita. Misalnya, dengan `HashMap` kita akan menggunakan baris ini:

```rust
use std::collections::HashMap;
```

Ini adalah path absolut yang dimulai dengan `std`, nama crate standard library.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-nested-paths-to-clean-up-large-use-lists"></a>

### Menggunakan Nested Path untuk Merapikan Daftar `use`

Jika kita menggunakan beberapa item yang didefinisikan di crate atau module yang sama, mendaftar setiap item di barisnya sendiri bisa memakan banyak ruang vertikal di file kita. Misalnya, dua statement `use` yang kita punya di permainan tebak angka di Listing 2-4 membawa item dari `std` ke scope:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-01-use-std-unnested/src/main.rs:here}}
```

</Listing>

Sebagai gantinya, kita bisa menggunakan nested path untuk membawa item yang sama ke scope dalam satu baris. Kita melakukannya dengan menyebutkan bagian umum dari path, diikuti dua titik dua, lalu kurung kurawal di sekitar daftar bagian path yang berbeda, seperti yang ditunjukkan di Listing 7-18.

<Listing number="7-18" file-name="src/main.rs" caption="Menyebutkan nested path untuk membawa beberapa item dengan prefix sama ke scope">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-18/src/main.rs:here}}
```

</Listing>

Di program yang lebih besar, membawa banyak item ke scope dari crate atau module yang sama menggunakan nested path bisa sangat mengurangi jumlah statement `use` terpisah yang dibutuhkan!

Kita bisa menggunakan nested path di level mana pun dalam sebuah path, yang berguna saat menggabungkan dua statement `use` yang berbagi subpath. Misalnya, Listing 7-19 menunjukkan dua statement `use`: satu yang membawa `std::io` ke scope dan satu yang membawa `std::io::Write` ke scope.

<Listing number="7-19" file-name="src/lib.rs" caption="Dua statement `use` di mana yang satu adalah subpath dari yang lain">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-19/src/lib.rs}}
```

</Listing>

Bagian umum dari kedua path ini adalah `std::io`, dan itu adalah path pertama yang lengkap. Untuk menggabungkan kedua path ini menjadi satu statement `use`, kita bisa menggunakan `self` di nested path, seperti yang ditunjukkan di Listing 7-20.

<Listing number="7-20" file-name="src/lib.rs" caption="Menggabungkan path di Listing 7-19 menjadi satu statement `use`">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-20/src/lib.rs}}
```

</Listing>

Baris ini membawa `std::io` dan `std::io::Write` ke scope.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-glob-operator"></a>

### Mengimpor Item dengan Glob Operator

Jika kita ingin membawa _semua_ item publik yang didefinisikan di sebuah path ke scope, kita bisa menyebutkan path tersebut diikuti operator glob `*`:

```rust
use std::collections::*;
```

Statement `use` ini membawa semua item publik yang didefinisikan di `std::collections` ke scope saat ini. Hati-hati saat menggunakan glob operator! Glob bisa membuat lebih sulit untuk mengetahui nama apa saja yang ada di scope dan di mana sebuah nama yang digunakan di programmu didefinisikan. Selain itu, jika dependency mengubah definisinya, apa yang kamu impor juga ikut berubah, yang bisa menyebabkan error compiler saat kamu meng-upgrade dependency jika dependency tersebut menambahkan definisi dengan nama yang sama dengan definisimu di scope yang sama, misalnya.

Glob operator sering digunakan saat testing untuk membawa semua yang diuji ke dalam module `tests`; kita akan membahasnya di [“How to Write Tests”][writing-tests]<!-- ignore --> di Bab 11. Glob operator juga kadang digunakan sebagai bagian dari pola prelude: Lihat [dokumentasi standard library](../std/prelude/index.html#other-preludes)<!-- ignore --> untuk informasi lebih lanjut tentang pola tersebut.

[ch14-pub-use]: ch14-02-publishing-to-crates-io.html#exporting-a-convenient-public-api
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
[writing-tests]: ch11-01-writing-tests.html#how-to-write-tests
