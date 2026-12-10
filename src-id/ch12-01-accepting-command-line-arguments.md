## Menerima Command Line Arguments

Mari kita buat proyek baru dengan, seperti biasa, `cargo new`. Kita akan menamai proyek kita `minigrep` untuk membedakannya dari tool `grep` yang mungkin sudah ada di sistemmu:

```console
$ cargo new minigrep
     Created binary (application) `minigrep` project
$ cd minigrep
```

Tugas pertama adalah membuat `minigrep` menerima dua command line argument-nya: path file dan string yang akan dicari. Artinya, kita ingin bisa menjalankan program kita dengan `cargo run`, dua tanda hubung untuk menandakan bahwa argument berikutnya adalah untuk program kita, bukan untuk `cargo`, sebuah string yang akan dicari, dan sebuah path ke file yang akan dicari di dalamnya, seperti ini:

```console
$ cargo run -- searchstring example-filename.txt
```

Saat ini, program yang dihasilkan oleh `cargo new` tidak bisa memproses argument yang kita berikan. Beberapa library yang sudah ada di [crates.io](https://crates.io/) bisa membantu menulis program yang menerima command line argument, tapi karena kamu baru belajar konsep ini, mari kita implementasikan kemampuan ini sendiri.

### Membaca Nilai Argument

Untuk membuat `minigrep` bisa membaca nilai command line argument yang kita berikan, kita memerlukan function `std::env::args` yang disediakan di standard library Rust. Function ini mengembalikan sebuah iterator dari command line argument yang diberikan ke `minigrep`. Kita akan membahas iterator secara lengkap di [Bab 13][ch13]<!-- ignore -->. Untuk sekarang, kamu hanya perlu tahu dua hal tentang iterator: Iterator menghasilkan serangkaian nilai, dan kita bisa memanggil method `collect` pada sebuah iterator untuk mengubahnya menjadi sebuah collection, seperti vector, yang berisi semua elemen yang dihasilkan iterator tersebut.

Kode di Listing 12-1 memungkinkan program `minigrep`-mu membaca command line argument apa pun yang diberikan kepadanya lalu mengumpulkan nilai-nilainya ke dalam sebuah vector.

<Listing number="12-1" file-name="src/main.rs" caption="Mengumpulkan command line argument ke dalam vector dan mencetaknya">

```rust
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-01/src/main.rs}}
```

</Listing>

Pertama, kita membawa module `std::env` ke dalam scope dengan statement `use` supaya kita bisa menggunakan function `args`-nya. Perhatikan bahwa function `std::env::args` bersarang di dua level module. Seperti yang kita bahas di [Bab 7][ch7-idiomatic-use]<!-- ignore -->, dalam kasus di mana function yang diinginkan bersarang di lebih dari satu module, kita memilih untuk membawa module induknya ke dalam scope daripada function-nya. Dengan begitu, kita bisa dengan mudah menggunakan function lain dari `std::env`. Ini juga lebih tidak ambigu daripada menambahkan `use std::env::args` lalu memanggil function-nya hanya dengan `args`, karena `args` bisa dengan mudah disalahartikan sebagai function yang didefinisikan di module saat ini.

> ### Function `args` dan Unicode yang Tidak Valid
>
> Perhatikan bahwa `std::env::args` akan panic jika ada argument yang berisi Unicode yang tidak valid. Jika programmu perlu menerima argument yang berisi Unicode tidak valid, gunakan `std::env::args_os` sebagai gantinya. Function itu mengembalikan iterator yang menghasilkan nilai `OsString` alih-alih nilai `String`. Kita memilih menggunakan `std::env::args` di sini demi kesederhanaan karena nilai `OsString` berbeda di tiap platform dan lebih rumit untuk digunakan daripada nilai `String`.

Di baris pertama `main`, kita memanggil `env::args`, dan kita langsung menggunakan `collect` untuk mengubah iterator menjadi vector yang berisi semua nilai yang dihasilkan oleh iterator tersebut. Kita bisa menggunakan function `collect` untuk membuat banyak jenis collection, jadi kita secara eksplisit memberi anotasi tipe pada `args` untuk menyatakan bahwa kita menginginkan vector of strings. Meskipun kamu sangat jarang perlu memberi anotasi tipe di Rust, `collect` adalah salah satu function yang sering perlu kamu beri anotasi karena Rust tidak bisa menyimpulkan jenis collection yang kamu inginkan.

Terakhir, kita mencetak vector tersebut menggunakan debug macro. Mari kita coba jalankan kodenya dulu tanpa argument lalu dengan dua argument:

```console
{{#include ../listings/ch12-an-io-project/listing-12-01/output.txt}}
```

```console
{{#include ../listings/ch12-an-io-project/output-only-01-with-args/output.txt}}
```

Perhatikan bahwa nilai pertama di vector adalah `"target/debug/minigrep"`, yang merupakan nama binary kita. Ini sesuai dengan perilaku daftar argument di C, yang memungkinkan program menggunakan nama yang dipakai untuk memanggilnya saat eksekusi. Sering kali praktis untuk memiliki akses ke nama program kalau kamu ingin mencetaknya di pesan atau mengubah perilaku program berdasarkan alias command line apa yang dipakai untuk memanggil program tersebut. Tapi untuk keperluan bab ini, kita akan mengabaikannya dan hanya menyimpan dua argument yang kita butuhkan.

### Menyimpan Nilai Argument di Variable

Program saat ini sudah bisa mengakses nilai yang ditentukan sebagai command line argument. Sekarang kita perlu menyimpan nilai dari dua argument tersebut di variable supaya kita bisa menggunakan nilai-nilainya di sepanjang sisa program. Kita melakukannya di Listing 12-2.

<Listing number="12-2" file-name="src/main.rs" caption="Membuat variable untuk menampung argument query dan argument path file">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-02/src/main.rs}}
```

</Listing>

Seperti yang kita lihat saat mencetak vector, nama program menempati nilai pertama di vector pada `args[0]`, jadi kita memulai argument dari indeks 1. Argument pertama yang diterima `minigrep` adalah string yang kita cari, jadi kita menaruh reference ke argument pertama di variable `query`. Argument kedua adalah path file, jadi kita menaruh reference ke argument kedua di variable `file_path`.

Kita sementara mencetak nilai dari variable-variable ini untuk membuktikan bahwa kodenya bekerja sesuai yang kita inginkan. Mari kita jalankan program ini lagi dengan argument `test` dan `sample.txt`:

```console
{{#include ../listings/ch12-an-io-project/listing-12-02/output.txt}}
```

Bagus, programnya bekerja! Nilai dari argument yang kita butuhkan sudah tersimpan di variable yang tepat. Nanti kita akan menambahkan error handling untuk menangani beberapa situasi keliru yang mungkin terjadi, seperti ketika pengguna tidak memberikan argument sama sekali; untuk sekarang, kita abaikan situasi itu dan lanjut menambahkan kemampuan membaca file.

[ch13]: ch13-00-functional-features.html
[ch7-idiomatic-use]: ch07-04-bringing-paths-into-scope-with-the-use-keyword.html#creating-idiomatic-use-paths
