## Packages dan Crates

Bagian pertama dari sistem module yang akan kita bahas adalah packages dan crates.

Sebuah _crate_ adalah jumlah kode terkecil yang dipertimbangkan oleh Rust compiler pada satu waktu. Bahkan jika kamu menjalankan `rustc` alih-alih `cargo` dan memberikan satu file source code (seperti yang kita lakukan di [“Rust Program Basics”][basics]<!-- ignore --> di Bab 1), compiler menganggap file itu sebagai sebuah crate. Crate bisa berisi module, dan module-module tersebut bisa didefinisikan di file lain yang ikut dikompilasi bersama crate, seperti yang akan kita lihat di bagian-bagian berikutnya.

Sebuah crate bisa berbentuk salah satu dari dua jenis: binary crate atau library crate. _Binary crates_ adalah program yang bisa kamu compile menjadi executable yang bisa kamu jalankan, seperti program command line atau server. Masing-masing harus memiliki function bernama `main` yang mendefinisikan apa yang terjadi saat executable dijalankan. Semua crate yang kita buat sejauh ini adalah binary crate.

_Library crates_ tidak memiliki function `main`, dan tidak dikompilasi menjadi executable. Sebaliknya, mereka mendefinisikan fungsionalitas yang dimaksudkan untuk dibagikan ke banyak project. Misalnya, crate `rand` yang kita gunakan di [Bab 2][rand]<!-- ignore --> menyediakan fungsionalitas untuk menghasilkan angka acak. Sebagian besar waktu ketika Rustacean menyebut “crate,” yang mereka maksud adalah library crate, dan mereka menggunakan “crate” secara bergantian dengan konsep pemrograman umum “library.”

_Crate root_ adalah file source yang menjadi titik awal Rust compiler dan membentuk root module dari crate kamu (kita akan menjelaskan module secara mendalam di [“Control Scope and Privacy with Modules”][modules]<!-- ignore -->).

Sebuah _package_ adalah kumpulan satu atau lebih crate yang menyediakan sekumpulan fungsionalitas. Sebuah package berisi file _Cargo.toml_ yang menjelaskan cara membangun crate-crate tersebut. Cargo sebenarnya adalah sebuah package yang berisi binary crate untuk command line tool yang selama ini kamu gunakan untuk membangun kode kamu. Package Cargo juga berisi library crate yang menjadi dependensi binary crate tersebut. Project lain bisa bergantung pada library crate Cargo untuk menggunakan logika yang sama dengan yang digunakan command line tool Cargo.

Sebuah package bisa berisi sebanyak apa pun binary crate yang kamu mau, tetapi paling banyak hanya satu library crate. Sebuah package harus berisi setidaknya satu crate, entah itu library atau binary crate.

Mari kita telusuri apa yang terjadi ketika kita membuat sebuah package. Pertama, kita masukkan perintah `cargo new my-project`:

```console
$ cargo new my-project
     Created binary (application) `my-project` package
$ ls my-project
Cargo.toml
src
$ ls my-project/src
main.rs
```

Setelah kita menjalankan `cargo new my-project`, kita menggunakan `ls` untuk melihat apa yang dibuat Cargo. Di direktori _my-project_, ada file _Cargo.toml_, yang memberi kita sebuah package. Ada juga direktori _src_ yang berisi _main.rs_. Buka _Cargo.toml_ di text editor kamu dan perhatikan bahwa tidak ada penyebutan _src/main.rs_. Cargo mengikuti konvensi bahwa _src/main.rs_ adalah crate root dari sebuah binary crate dengan nama yang sama dengan package-nya. Demikian pula, Cargo tahu bahwa jika direktori package berisi _src/lib.rs_, package tersebut berisi library crate dengan nama yang sama dengan package-nya, dan _src/lib.rs_ adalah crate root-nya. Cargo meneruskan file crate root tersebut ke `rustc` untuk membangun library atau binary.

Di sini, kita memiliki sebuah package yang hanya berisi _src/main.rs_, artinya hanya berisi satu binary crate bernama `my-project`. Jika sebuah package berisi _src/main.rs_ dan _src/lib.rs_, ia memiliki dua crate: sebuah binary dan sebuah library, keduanya dengan nama yang sama dengan package-nya. Sebuah package bisa memiliki beberapa binary crate dengan menempatkan file di direktori _src/bin_: Setiap file akan menjadi binary crate tersendiri.

[basics]: ch01-02-hello-world.html#rust-program-basics
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
[rand]: ch02-00-guessing-game-tutorial.html#generating-a-random-number
