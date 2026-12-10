## Organisasi Test

Seperti yang disebutkan di awal bab ini, testing adalah disiplin yang kompleks, dan setiap orang menggunakan terminologi serta organisasi yang berbeda. Komunitas Rust memandang test dalam dua kategori utama: unit test dan integration test. _Unit test_ bersifat kecil dan lebih terfokus, menguji satu module secara terisolasi pada satu waktu, dan bisa menguji interface privat. _Integration test_ sepenuhnya eksternal terhadap library kamu dan menggunakan kodemu dengan cara yang sama seperti kode eksternal lainnya, hanya menggunakan interface publik dan berpotensi menguji beberapa module per test.

Menulis kedua jenis test itu penting untuk memastikan bahwa bagian-bagian library kamu melakukan apa yang kamu harapkan, baik secara terpisah maupun bersama-sama.

### Unit Test

Tujuan unit test adalah menguji setiap unit kode secara terisolasi dari kode lainnya untuk dengan cepat menemukan di mana kode bekerja dan tidak bekerja sesuai harapan. Kamu akan menaruh unit test di direktori _src_ pada setiap file yang berisi kode yang diuji. Konvensinya adalah membuat module bernama `tests` di setiap file untuk menampung fungsi-fungsi test dan memberi anotasi pada module tersebut dengan `cfg(test)`.

#### Module `tests` dan `#[cfg(test)]`

Anotasi `#[cfg(test)]` pada module `tests` memberi tahu Rust untuk meng-compile dan menjalankan kode test hanya ketika kamu menjalankan `cargo test`, bukan ketika kamu menjalankan `cargo build`. Ini menghemat waktu compile ketika kamu hanya ingin membangun library dan menghemat ruang pada artifact hasil compile karena test tidak disertakan. Kamu akan melihat bahwa karena integration test berada di direktori yang berbeda, mereka tidak memerlukan anotasi `#[cfg(test)]`. Namun, karena unit test berada di file yang sama dengan kode, kamu akan menggunakan `#[cfg(test)]` untuk menentukan bahwa mereka tidak boleh disertakan dalam hasil compile.

Ingat kembali bahwa ketika kita membuat project `adder` baru di bagian pertama bab ini, Cargo membuatkan kode ini untuk kita:

<span class="filename">Filename: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-01/src/lib.rs}}
```

Pada module `tests` yang dibuat secara otomatis, atribut `cfg` adalah singkatan dari _configuration_ dan memberi tahu Rust bahwa item berikut hanya boleh disertakan jika diberikan opsi konfigurasi tertentu. Dalam kasus ini, opsi konfigurasinya adalah `test`, yang disediakan oleh Rust untuk meng-compile dan menjalankan test. Dengan menggunakan atribut `cfg`, Cargo meng-compile kode test kita hanya jika kita secara aktif menjalankan test dengan `cargo test`. Ini mencakup fungsi helper apa pun yang mungkin ada di dalam module ini, selain fungsi yang diberi anotasi `#[test]`.

<!-- Old headings. Do not remove or links may break. -->

<a id="testing-private-functions"></a>

#### Test untuk Fungsi Privat

Ada perdebatan di dalam komunitas testing tentang apakah fungsi privat harus diuji secara langsung atau tidak, dan bahasa lain membuatnya sulit atau tidak mungkin untuk menguji fungsi privat. Terlepas dari ideologi testing mana yang kamu anut, aturan privasi Rust memungkinkan kamu menguji fungsi privat. Perhatikan kode pada Listing 11-12 dengan fungsi privat `internal_adder`.

<Listing number="11-12" file-name="src/lib.rs" caption="Menguji fungsi privat">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-12/src/lib.rs}}
```

</Listing>

Perhatikan bahwa fungsi `internal_adder` tidak ditandai sebagai `pub`. Test hanyalah kode Rust, dan module `tests` hanyalah module lain. Seperti yang kita bahas di [“Paths for Referring to an Item in the Module Tree”][paths]<!-- ignore -->, item di module anak bisa menggunakan item di module leluhurnya. Dalam test ini, kita membawa semua item milik parent module `tests` ke dalam scope dengan `use super::*`, lalu test bisa memanggil `internal_adder`. Jika kamu berpikir fungsi privat tidak seharusnya diuji, tidak ada apa pun di Rust yang akan memaksamu untuk melakukannya.

### Integration Test

Di Rust, integration test sepenuhnya eksternal terhadap library kamu. Mereka menggunakan library kamu dengan cara yang sama seperti kode lain, yang berarti mereka hanya bisa memanggil fungsi yang merupakan bagian dari API publik library kamu. Tujuannya adalah menguji apakah banyak bagian library kamu bekerja bersama dengan benar. Unit kode yang bekerja dengan benar sendiri-sendiri bisa saja bermasalah ketika diintegrasikan, jadi cakupan test untuk kode yang terintegrasi juga penting. Untuk membuat integration test, kamu terlebih dahulu memerlukan direktori _tests_.

#### Direktori _tests_

Kita membuat direktori _tests_ di level teratas direktori project kita, di samping _src_. Cargo tahu untuk mencari file integration test di direktori ini. Kita kemudian bisa membuat sebanyak apa pun file test yang kita mau, dan Cargo akan meng-compile setiap file sebagai crate tersendiri.

Mari kita buat sebuah integration test. Dengan kode pada Listing 11-12 yang masih ada di file _src/lib.rs_, buat direktori _tests_, dan buat file baru bernama _tests/integration_test.rs_. Struktur direktorimu seharusnya terlihat seperti ini:

```text
adder
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    └── integration_test.rs
```

Masukkan kode pada Listing 11-13 ke dalam file _tests/integration_test.rs_.

<Listing number="11-13" file-name="tests/integration_test.rs" caption="Integration test untuk sebuah fungsi di crate `adder`">

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-13/tests/integration_test.rs}}
```

</Listing>

Setiap file di direktori _tests_ adalah crate terpisah, jadi kita perlu membawa library kita ke dalam scope setiap crate test. Untuk alasan itu, kita menambahkan `use adder::add_two;` di bagian atas kode, yang tidak kita perlukan pada unit test.

Kita tidak perlu memberi anotasi apa pun pada kode di _tests/integration_test.rs_ dengan `#[cfg(test)]`. Cargo memperlakukan direktori _tests_ secara khusus dan meng-compile file di direktori ini hanya ketika kita menjalankan `cargo test`. Jalankan `cargo test` sekarang:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-13/output.txt}}
```

Tiga bagian output mencakup unit test, integration test, dan doc test. Perhatikan bahwa jika ada test yang gagal di suatu bagian, bagian berikutnya tidak akan dijalankan. Misalnya, jika sebuah unit test gagal, tidak akan ada output untuk integration dan doc test, karena test tersebut hanya akan dijalankan jika semua unit test lulus.

Bagian pertama untuk unit test sama seperti yang selama ini kita lihat: satu baris untuk setiap unit test (satu bernama `internal` yang kita tambahkan pada Listing 11-12) lalu baris ringkasan untuk unit test.

Bagian integration test dimulai dengan baris `Running tests/integration_test.rs`. Selanjutnya, ada satu baris untuk setiap fungsi test dalam integration test tersebut dan baris ringkasan untuk hasil integration test tepat sebelum bagian `Doc-tests adder` dimulai.

Setiap file integration test memiliki bagiannya sendiri, jadi jika kita menambahkan lebih banyak file di direktori _tests_, akan ada lebih banyak bagian integration test.

Kita masih bisa menjalankan fungsi integration test tertentu dengan menentukan nama fungsi test sebagai argumen untuk `cargo test`. Untuk menjalankan semua test di file integration test tertentu, gunakan argumen `--test` dari `cargo test` diikuti dengan nama file:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-05-single-integration/output.txt}}
```

Perintah ini hanya menjalankan test di file _tests/integration_test.rs_.

#### Submodule di Integration Test

Saat kamu menambahkan lebih banyak integration test, kamu mungkin ingin membuat lebih banyak file di direktori _tests_ untuk membantu mengaturnya; misalnya, kamu bisa mengelompokkan fungsi test berdasarkan fungsionalitas yang diuji. Seperti yang disebutkan sebelumnya, setiap file di direktori _tests_ di-compile sebagai crate tersendiri, yang berguna untuk membuat scope terpisah agar lebih meniru cara pengguna akhir menggunakan crate kamu. Namun, ini berarti file di direktori _tests_ tidak berbagi perilaku yang sama dengan file di _src_, seperti yang kamu pelajari di Bab 7 tentang cara memisahkan kode ke dalam module dan file.

Perilaku berbeda dari file di direktori _tests_ paling terlihat ketika kamu memiliki sekumpulan fungsi helper untuk digunakan di beberapa file integration test, dan kamu mencoba mengikuti langkah-langkah di bagian [“Separating Modules into Different Files”][separating-modules-into-files]<!-- ignore --> pada Bab 7 untuk mengekstraknya ke module bersama. Misalnya, jika kita membuat _tests/common.rs_ dan menaruh fungsi bernama `setup` di dalamnya, kita bisa menambahkan beberapa kode ke `setup` yang ingin kita panggil dari beberapa fungsi test di beberapa file test:

<span class="filename">Filename: tests/common.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/tests/common.rs}}
```

Ketika kita menjalankan test lagi, kita akan melihat bagian baru di output test untuk file _common.rs_, meskipun file ini tidak berisi fungsi test apa pun dan kita juga tidak memanggil fungsi `setup` dari mana pun:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-12-shared-test-code-problem/output.txt}}
```

Munculnya `common` di hasil test dengan `running 0 tests` yang ditampilkan bukanlah yang kita inginkan. Kita hanya ingin berbagi beberapa kode dengan file integration test lainnya. Untuk menghindari munculnya `common` di output test, alih-alih membuat _tests/common.rs_, kita akan membuat _tests/common/mod.rs_. Direktori project sekarang terlihat seperti ini:

```text
├── Cargo.lock
├── Cargo.toml
├── src
│   └── lib.rs
└── tests
    ├── common
    │   └── mod.rs
    └── integration_test.rs
```

Ini adalah konvensi penamaan lama yang juga dipahami Rust yang kita sebutkan di [“Alternate File Paths”][alt-paths]<!-- ignore --> pada Bab 7. Menamai file dengan cara ini memberi tahu Rust untuk tidak memperlakukan module `common` sebagai file integration test. Ketika kita memindahkan kode fungsi `setup` ke _tests/common/mod.rs_ dan menghapus file _tests/common.rs_, bagian tersebut di output test tidak akan muncul lagi. File di subdirektori direktori _tests_ tidak di-compile sebagai crate terpisah atau memiliki bagian di output test.

Setelah kita membuat _tests/common/mod.rs_, kita bisa menggunakannya dari file integration test mana pun sebagai module. Berikut contoh memanggil fungsi `setup` dari test `it_adds_two` di _tests/integration_test.rs_:

<span class="filename">Filename: tests/integration_test.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-13-fix-shared-test-code-problem/tests/integration_test.rs}}
```

Perhatikan bahwa deklarasi `mod common;` sama dengan deklarasi module yang kita demonstrasikan pada Listing 7-21. Lalu, di fungsi test, kita bisa memanggil fungsi `common::setup()`.

#### Integration Test untuk Binary Crate

Jika project kita adalah binary crate yang hanya berisi file _src/main.rs_ dan tidak memiliki file _src/lib.rs_, kita tidak bisa membuat integration test di direktori _tests_ dan membawa fungsi yang didefinisikan di file _src/main.rs_ ke dalam scope dengan statement `use`. Hanya library crate yang mengekspos fungsi yang bisa digunakan crate lain; binary crate dimaksudkan untuk dijalankan sendiri.

Ini adalah salah satu alasan project Rust yang menyediakan binary memiliki file _src/main.rs_ yang sederhana yang memanggil logika yang berada di file _src/lib.rs_. Dengan struktur itu, integration test _bisa_ menguji library crate dengan `use` untuk membuat fungsionalitas penting tersedia. Jika fungsionalitas penting tersebut bekerja, sedikit kode di file _src/main.rs_ juga akan bekerja, dan sedikit kode itu tidak perlu diuji.

## Ringkasan

Fitur testing di Rust menyediakan cara untuk menentukan bagaimana kode seharusnya berfungsi agar memastikan kode tersebut tetap bekerja seperti yang kamu harapkan, bahkan saat kamu melakukan perubahan. Unit test menguji berbagai bagian library secara terpisah dan bisa menguji detail implementasi privat. Integration test memeriksa bahwa banyak bagian library bekerja bersama dengan benar, dan mereka menggunakan public API library untuk menguji kode dengan cara yang sama seperti kode eksternal akan menggunakannya. Meskipun sistem tipe dan aturan ownership di Rust membantu mencegah beberapa jenis bug, test tetap penting untuk mengurangi logic bug yang berkaitan dengan bagaimana kode kamu seharusnya berperilaku.

Mari kita gabungkan pengetahuan yang kamu pelajari di bab ini dan bab-bab sebelumnya untuk mengerjakan sebuah proyek!

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
[separating-modules-into-files]: ch07-05-separating-modules-into-different-files.html
[alt-paths]: ch07-05-separating-modules-into-different-files.html#alternate-file-paths
