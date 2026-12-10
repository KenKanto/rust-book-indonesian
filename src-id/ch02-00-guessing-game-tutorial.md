# Membuat Program Permainan Tebak Angka

Mari kita langsung terjun ke Rust dengan mengerjakan sebuah proyek praktik bersama-sama! Bab ini memperkenalkan beberapa konsep umum Rust dengan menunjukkan cara menggunakannya dalam program nyata. Kamu akan belajar tentang `let`, `match`, method, associated function, crate eksternal, dan masih banyak lagi! Di bab-bab berikutnya, kita akan membahas ide-ide ini lebih detail. Di bab ini, kamu cukup berlatih dasar-dasarnya.

Kita akan mengimplementasikan masalah pemrograman pemula yang klasik: permainan tebak angka. Begini cara kerjanya: Program akan menghasilkan integer acak antara 1 dan 100. Lalu program akan meminta pemain memasukkan tebakan. Setelah tebakan dimasukkan, program akan memberi tahu apakah tebakan itu terlalu rendah atau terlalu tinggi. Jika tebakannya benar, permainan akan mencetak pesan selamat dan keluar.

## Menyiapkan Proyek Baru

Untuk menyiapkan proyek baru, masuk ke direktori _projects_ yang kamu buat di Bab 1 dan buat proyek baru menggunakan Cargo, seperti ini:

```console
$ cargo new guessing_game
$ cd guessing_game
```

Perintah pertama, `cargo new`, mengambil nama proyek (`guessing_game`) sebagai argumen pertama. Perintah kedua berpindah ke direktori proyek baru tersebut.

Lihat file _Cargo.toml_ yang dihasilkan:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial
rm -rf no-listing-01-cargo-new
cargo new no-listing-01-cargo-new --name guessing_game
cd no-listing-01-cargo-new
cargo run > output.txt 2>&1
cd ../../..
-->

<span class="filename">Filename: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/Cargo.toml}}
```

Seperti yang kamu lihat di Bab 1, `cargo new` menghasilkan program “Hello, world!” untukmu. Cek file _src/main.rs_:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/src/main.rs}}
```

Sekarang mari kita compile program “Hello, world!” ini dan jalankan sekaligus menggunakan perintah `cargo run`:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-01-cargo-new/output.txt}}
```

Perintah `run` berguna saat kamu perlu melakukan iterasi cepat pada sebuah proyek, seperti yang akan kita lakukan dalam permainan ini, menguji setiap iterasi dengan cepat sebelum lanjut ke iterasi berikutnya.

Buka kembali file _src/main.rs_. Kamu akan menulis semua kode di file ini.

## Memproses Tebakan

Bagian pertama dari program permainan tebak angka akan meminta input dari pengguna, memproses input tersebut, dan memeriksa apakah inputnya sesuai dengan format yang diharapkan. Untuk memulai, kita akan membiarkan pemain memasukkan sebuah tebakan. Masukkan kode pada Listing 2-1 ke dalam _src/main.rs_.

<Listing number="2-1" file-name="src/main.rs" caption="Kode yang mengambil tebakan dari pengguna dan mencetaknya">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:all}}
```

</Listing>

Kode ini mengandung banyak informasi, jadi mari kita bahas baris per baris. Untuk mendapatkan input dari pengguna lalu mencetak hasilnya sebagai output, kita perlu membawa library input/output `io` ke dalam scope. Library `io` berasal dari standard library, yang dikenal sebagai `std`:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:io}}
```

Secara default, Rust memiliki sekumpulan item yang didefinisikan di standard library yang dibawanya ke dalam scope setiap program. Kumpulan ini disebut _prelude_, dan kamu bisa melihat semua isinya [di dokumentasi standard library][prelude].

Jika ada tipe yang ingin kamu gunakan tidak ada di prelude, kamu harus membawa tipe tersebut ke dalam scope secara eksplisit dengan statement `use`. Menggunakan library `std::io` memberimu sejumlah fitur berguna, termasuk kemampuan untuk menerima input dari pengguna.

Seperti yang kamu lihat di Bab 1, function `main` adalah entry point ke dalam program:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:main}}
```

Sintaks `fn` mendeklarasikan sebuah function baru; tanda kurung, `()`, menunjukkan bahwa tidak ada parameter; dan kurung kurawal, `{`, memulai body dari function tersebut.

Seperti yang juga kamu pelajari di Bab 1, `println!` adalah macro yang mencetak sebuah string ke layar:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print}}
```

Kode ini mencetak sebuah prompt yang menyatakan apa itu permainannya dan meminta input dari pengguna.

### Menyimpan Nilai dengan Variable

Selanjutnya, kita akan membuat sebuah _variable_ untuk menyimpan input pengguna, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:string}}
```

Sekarang programnya mulai menarik! Ada banyak hal yang terjadi di baris kecil ini. Kita menggunakan statement `let` untuk membuat variable. Berikut contoh lainnya:

```rust,ignore
let apples = 5;
```

Baris ini membuat sebuah variable baru bernama `apples` dan mengikatnya ke nilai `5`. Di Rust, variable bersifat immutable secara default, artinya setelah kita memberikan nilai ke variable, nilainya tidak akan berubah. Kita akan membahas konsep ini secara detail di bagian [“Variables and Mutability”][variables-and-mutability]<!-- ignore --> di Bab 3. Untuk membuat variable menjadi mutable, kita menambahkan `mut` sebelum nama variable:

```rust,ignore
let apples = 5; // immutable
let mut bananas = 5; // mutable
```

> Catatan: Sintaks `//` memulai sebuah komentar yang berlanjut hingga akhir baris. Rust mengabaikan semua yang ada di dalam komentar. Kita akan membahas komentar lebih detail di [Bab 3][comments]<!-- ignore -->.

Kembali ke program permainan tebak angka, sekarang kamu tahu bahwa `let mut guess` akan memperkenalkan sebuah variable mutable bernama `guess`. Tanda sama dengan (`=`) memberi tahu Rust bahwa kita ingin mengikat sesuatu ke variable tersebut sekarang. Di sebelah kanan tanda sama dengan adalah nilai yang diikat ke `guess`, yaitu hasil dari pemanggilan `String::new`, sebuah function yang mengembalikan instance baru dari `String`. [`String`][string]<!-- ignore --> adalah tipe string yang disediakan oleh standard library yang berupa teks yang bisa bertambah panjang dan di-encode dalam UTF-8.

Sintaks `::` pada baris `::new` menunjukkan bahwa `new` adalah associated function dari tipe `String`. Sebuah _associated function_ adalah function yang diimplementasikan pada sebuah tipe, dalam hal ini `String`. Function `new` ini membuat sebuah string baru yang kosong. Kamu akan menemukan function `new` pada banyak tipe karena ini adalah nama yang umum untuk function yang membuat nilai baru dari suatu jenis.

Secara keseluruhan, baris `let mut guess = String::new();` telah membuat sebuah variable mutable yang saat ini diikat ke instance baru dari `String` yang kosong. Wah!

### Menerima Input dari Pengguna

Ingat bahwa kita menyertakan fungsionalitas input/output dari standard library dengan `use std::io;` pada baris pertama program. Sekarang kita akan memanggil function `stdin` dari module `io`, yang akan memungkinkan kita menangani input dari pengguna:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:read}}
```

Jika kita tidak mengimpor module `io` dengan `use std::io;` di awal program, kita tetap bisa menggunakan function tersebut dengan menulis pemanggilan function ini sebagai `std::io::stdin`. Function `stdin` mengembalikan sebuah instance dari [`std::io::Stdin`][iostdin]<!-- ignore -->, yang merupakan tipe yang merepresentasikan handle ke standard input untuk terminalmu.

Selanjutnya, baris `.read_line(&mut guess)` memanggil method [`read_line`][read_line]<!-- ignore --> pada handle standard input untuk mendapatkan input dari pengguna. Kita juga meneruskan `&mut guess` sebagai argumen ke `read_line` untuk memberi tahu string mana yang akan menyimpan input pengguna. Tugas lengkap `read_line` adalah mengambil apa pun yang diketik pengguna ke standard input dan menambahkannya ke dalam sebuah string (tanpa menimpa isinya), jadi kita meneruskan string tersebut sebagai argumen. Argumen string tersebut perlu mutable agar method dapat mengubah isi string.

Tanda `&` menunjukkan bahwa argumen ini adalah sebuah _reference_, yang memberimu cara untuk membiarkan beberapa bagian kode mengakses satu bagian data tanpa perlu menyalin data tersebut ke memori berkali-kali. Reference adalah fitur yang kompleks, dan salah satu keunggulan utama Rust adalah betapa aman dan mudahnya menggunakan reference. Kamu tidak perlu mengetahui banyak detail tersebut untuk menyelesaikan program ini. Untuk sekarang, yang perlu kamu tahu adalah bahwa, seperti variable, reference bersifat immutable secara default. Karenanya, kamu perlu menulis `&mut guess` alih-alih `&guess` untuk membuatnya mutable. (Bab 4 akan menjelaskan reference lebih menyeluruh.)

<!-- Old headings. Do not remove or links may break. -->

<a id="handling-potential-failure-with-the-result-type"></a>

### Menangani Kemungkinan Kegagalan dengan `Result`

Kita masih mengerjakan baris kode ini. Sekarang kita membahas baris teks ketiga, tapi perhatikan bahwa ini masih bagian dari satu baris kode logis. Bagian berikutnya adalah method ini:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:expect}}
```

Kita bisa saja menulis kode ini sebagai:

```rust,ignore
io::stdin().read_line(&mut guess).expect("Failed to read line");
```

Namun, satu baris yang panjang sulit dibaca, jadi sebaiknya dibagi. Seringkali bijak untuk menambahkan baris baru dan whitespace lain untuk membantu memecah baris yang panjang saat kamu memanggil method dengan sintaks `.method_name()`. Sekarang mari kita bahas apa yang dilakukan baris ini.

Seperti yang disebutkan sebelumnya, `read_line` memasukkan apa pun yang diketik pengguna ke dalam string yang kita teruskan, tapi ia juga mengembalikan sebuah nilai `Result`. [`Result`][result]<!-- ignore --> adalah sebuah [_enumeration_][enums]<!-- ignore -->, sering disebut _enum_, yang merupakan tipe yang bisa berada dalam salah satu dari beberapa state yang mungkin. Kita menyebut setiap state yang mungkin sebagai _variant_.

[Bab 6][enums]<!-- ignore --> akan membahas enum lebih detail. Tujuan dari tipe `Result` ini adalah untuk meng-encode informasi error handling.

Variant dari `Result` adalah `Ok` dan `Err`. Variant `Ok` menunjukkan bahwa operasi berhasil, dan ia berisi nilai yang berhasil dihasilkan. Variant `Err` berarti operasi gagal, dan ia berisi informasi tentang bagaimana atau mengapa operasi tersebut gagal.

Nilai dari tipe `Result`, seperti nilai dari tipe apa pun, memiliki method yang didefinisikan padanya. Sebuah instance dari `Result` memiliki [method `expect`][expect]<!-- ignore --> yang bisa kamu panggil. Jika instance `Result` ini adalah nilai `Err`, `expect` akan menyebabkan program crash dan menampilkan pesan yang kamu teruskan sebagai argumen ke `expect`. Jika method `read_line` mengembalikan `Err`, kemungkinan besar itu adalah hasil dari error yang berasal dari sistem operasi yang mendasarinya. Jika instance `Result` ini adalah nilai `Ok`, `expect` akan mengambil return value yang dipegang oleh `Ok` dan mengembalikan hanya nilai itu kepadamu sehingga kamu bisa menggunakannya. Dalam kasus ini, nilai tersebut adalah jumlah byte dari input pengguna.

Jika kamu tidak memanggil `expect`, program akan compile, tapi kamu akan mendapatkan sebuah peringatan:

```console
{{#include ../listings/ch02-guessing-game-tutorial/no-listing-02-without-expect/output.txt}}
```

Rust memperingatkan bahwa kamu belum menggunakan nilai `Result` yang dikembalikan dari `read_line`, yang menunjukkan bahwa program belum menangani kemungkinan error.

Cara yang benar untuk menekan peringatan tersebut adalah dengan benar-benar menulis kode error handling, tapi dalam kasus kita kita hanya ingin membuat program ini crash ketika ada masalah, jadi kita bisa menggunakan `expect`. Kamu akan mempelajari tentang pemulihan dari error di [Bab 9][recover]<!-- ignore -->.

### Mencetak Nilai dengan Placeholder `println!`

Selain kurung kurawal penutup, hanya ada satu baris lagi yang perlu dibahas dalam kode sejauh ini:

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-01/src/main.rs:print_guess}}
```

Baris ini mencetak string yang sekarang berisi input pengguna. Pasangan kurung kurawal `{}` adalah sebuah placeholder: Anggap `{}` sebagai capit kepiting kecil yang menahan sebuah nilai di tempatnya. Saat mencetak nilai dari sebuah variable, nama variable bisa diletakkan di dalam kurung kurawal. Saat mencetak hasil evaluasi sebuah expression, letakkan kurung kurawal kosong di dalam format string, lalu ikuti format string tersebut dengan daftar expression yang dipisahkan koma untuk dicetak pada setiap placeholder kurung kurawal kosong dalam urutan yang sama. Mencetak sebuah variable dan hasil sebuah expression dalam satu pemanggilan `println!` akan terlihat seperti ini:

```rust
let x = 5;
let y = 10;

println!("x = {x} and y + 2 = {}", y + 2);
```

Kode ini akan mencetak `x = 5 and y + 2 = 12`.

### Menguji Bagian Pertama

Mari kita uji bagian pertama dari permainan tebak angka. Jalankan menggunakan `cargo run`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-01/
cargo clean
cargo run
input 6 -->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 6.44s
     Running `target/debug/guessing_game`
Guess the number!
Please input your guess.
6
You guessed: 6
```

Pada titik ini, bagian pertama dari permainan sudah selesai: Kita mendapatkan input dari keyboard lalu mencetaknya.

## Menghasilkan Angka Rahasia

Selanjutnya, kita perlu menghasilkan angka rahasia yang akan coba ditebak oleh pengguna. Angka rahasia harus berbeda setiap kali supaya permainannya seru untuk dimainkan lebih dari sekali. Kita akan menggunakan angka acak antara 1 dan 100 supaya permainannya tidak terlalu sulit. Rust belum menyertakan fungsionalitas angka acak di standard library-nya. Namun, tim Rust menyediakan crate [`rand`][randcrate] dengan fungsionalitas tersebut.

<!-- Old headings. Do not remove or links may break. -->
<a id="using-a-crate-to-get-more-functionality"></a>

### Menambah Fungsionalitas dengan Crate

Ingat bahwa crate adalah kumpulan file source code Rust. Proyek yang selama ini kita bangun adalah binary crate, yaitu sebuah executable. Crate `rand` adalah library crate, yang berisi kode yang dimaksudkan untuk digunakan di program lain dan tidak bisa dijalankan sendiri.

Koordinasi Cargo terhadap crate eksternal inilah yang membuat Cargo benar-benar unggul. Sebelum kita bisa menulis kode yang menggunakan `rand`, kita perlu mengubah file _Cargo.toml_ untuk menyertakan crate `rand` sebagai dependency. Buka file itu sekarang dan tambahkan baris berikut di bagian paling bawah, di bawah header bagian `[dependencies]` yang sudah dibuat Cargo untukmu. Pastikan kamu menuliskan `rand` persis seperti yang kita tulis di sini, dengan nomor versi ini, atau contoh kode dalam tutorial ini mungkin tidak akan berjalan:

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch01-01-installation.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

<span class="filename">Filename: Cargo.toml</span>

```toml
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-02/Cargo.toml:8:}}
```

Di file _Cargo.toml_, semua yang mengikuti sebuah header adalah bagian dari bagian tersebut yang berlanjut sampai bagian lain dimulai. Di `[dependencies]`, kamu memberi tahu Cargo crate eksternal mana yang menjadi dependency proyekmu dan versi mana dari crate tersebut yang kamu butuhkan. Dalam kasus ini, kita menentukan crate `rand` dengan specifier versi semantik `0.10.1`. Cargo memahami [Semantic Versioning][semver]<!-- ignore --> (kadang disebut _SemVer_), yaitu standar untuk menuliskan nomor versi. Specifier `0.10.1` sebenarnya adalah singkatan dari `^0.10.1`, yang berarti versi apa pun yang minimal 0.10.1 tetapi di bawah 0.11.0.

Cargo menganggap versi-versi ini memiliki public API yang kompatibel dengan versi 0.10.1, dan spesifikasi ini memastikan kamu akan mendapatkan patch release terbaru yang tetap bisa di-compile dengan kode di bab ini. Versi 0.11.0 atau lebih tinggi tidak dijamin memiliki API yang sama dengan yang digunakan contoh-contoh berikut.

Sekarang, tanpa mengubah kode apa pun, mari kita build proyeknya, seperti yang ditunjukkan pada Listing 2-2.

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
rm Cargo.lock
cargo clean
cargo build -->

<Listing number="2-2" caption="The output from running `cargo build` after adding the `rand` crate as a dependency">

```console
$ cargo build
    Updating crates.io index
     Locking 8 packages to latest Rust 1.96.0 compatible versions
  Downloaded rand_core v0.10.1
  Downloaded chacha20 v0.10.1
  Downloaded rand v0.10.1
  Downloaded 3 crates (162.9KiB) in 0.59s
   Compiling libc v0.2.186
   Compiling rand_core v0.10.1
   Compiling getrandom v0.4.3
   Compiling cfg-if v1.0.4
   Compiling chacha20 v0.10.1
   Compiling rand v0.10.1
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 2.03s
```

</Listing>

Kamu mungkin melihat nomor versi yang berbeda (tetapi semuanya akan kompatibel dengan kodenya, berkat SemVer!) dan baris yang berbeda (tergantung sistem operasi), dan baris-barisnya mungkin dalam urutan yang berbeda.

Saat kita menyertakan dependency eksternal, Cargo mengambil versi terbaru dari semua yang dibutuhkan dependency tersebut dari _registry_, yaitu salinan data dari [Crates.io][cratesio]. Crates.io adalah tempat orang-orang di ekosistem Rust memposting proyek Rust open source mereka untuk digunakan orang lain.

Setelah memperbarui registry, Cargo memeriksa bagian `[dependencies]` dan mengunduh crate apa pun yang terdaftar yang belum diunduh. Dalam kasus ini, meskipun kita hanya mendaftarkan `rand` sebagai dependency, Cargo juga mengambil crate lain yang menjadi dependency `rand` agar bisa berfungsi. Setelah mengunduh crate-crate tersebut, Rust meng-compile-nya lalu meng-compile proyek dengan dependency yang sudah tersedia.

Kalau kamu langsung menjalankan `cargo build` lagi tanpa melakukan perubahan apa pun, kamu tidak akan mendapatkan output apa pun selain baris `Finished`. Cargo tahu bahwa ia sudah mengunduh dan meng-compile dependency-nya, dan kamu tidak mengubah apa pun pada dependency tersebut di file _Cargo.toml_-mu. Cargo juga tahu bahwa kamu tidak mengubah apa pun pada kodemu, jadi ia juga tidak meng-compile ulang kode itu. Karena tidak ada yang perlu dikerjakan, ia langsung keluar.

Kalau kamu membuka file _src/main.rs_, melakukan perubahan sepele, lalu menyimpannya dan build lagi, kamu hanya akan melihat dua baris output:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
touch src/main.rs
cargo build -->

```console
$ cargo build
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
```

Baris-baris ini menunjukkan bahwa Cargo hanya memperbarui build dengan perubahan kecilmu pada file _src/main.rs_. Dependency-mu tidak berubah, jadi Cargo tahu ia bisa menggunakan kembali apa yang sudah diunduh dan di-compile untuk dependency tersebut.

<!-- Old headings. Do not remove or links may break. -->
<a id="ensuring-reproducible-builds-with-the-cargo-lock-file"></a>

#### Memastikan Build yang Reproducible

Cargo memiliki mekanisme yang memastikan kamu bisa membangun ulang artifact yang sama setiap kali kamu atau orang lain meng-compile kodemu: Cargo hanya akan menggunakan versi dependency yang kamu tentukan sampai kamu menyatakan sebaliknya. Sebagai contoh, misalkan minggu depan versi 0.10.2 dari crate `rand` keluar, dan versi itu berisi perbaikan bug yang penting, tetapi juga berisi regression yang akan merusak kodemu. Untuk menangani ini, Rust membuat file _Cargo.lock_ saat pertama kali kamu menjalankan `cargo build`, jadi sekarang kita punya file ini di direktori _guessing_game_.

Saat kamu meng-compile sebuah proyek untuk pertama kalinya, Cargo mencari tahu semua versi dependency yang memenuhi kriteria lalu menuliskannya ke file _Cargo.lock_. Saat kamu meng-compile proyekmu di masa depan, Cargo akan melihat bahwa file _Cargo.lock_ ada dan akan menggunakan versi yang tercantum di sana alih-alih melakukan semua pekerjaan mencari tahu versi lagi. Ini membuatmu otomatis mendapatkan build yang reproducible. Dengan kata lain, proyekmu akan tetap di 0.10.1 sampai kamu secara eksplisit melakukan upgrade, berkat file _Cargo.lock_. Karena file _Cargo.lock_ penting untuk build yang reproducible, file ini sering ikut dimasukkan ke source control bersama sisa kode di proyekmu.

#### Memperbarui Crate untuk Mendapatkan Versi Baru

Ketika kamu _memang_ ingin memperbarui sebuah crate, Cargo menyediakan perintah `update`, yang akan mengabaikan file _Cargo.lock_ dan mencari tahu semua versi terbaru yang memenuhi spesifikasimu di _Cargo.toml_. Cargo kemudian akan menuliskan versi-versi tersebut ke file _Cargo.lock_. Jika tidak, secara default, Cargo hanya akan mencari versi yang lebih besar dari 0.10.1 dan lebih kecil dari 0.11.0. Jika crate `rand` telah merilis dua versi baru 0.10.2 dan 0.999.0, kamu akan melihat yang berikut ini jika menjalankan `cargo update`:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-02/
cargo update
assuming there is a new version of rand; otherwise use another update
as a guide to creating the hypothetical output shown here -->

```console
$ cargo update
    Updating crates.io index
     Locking 1 package to latest Rust 1.96.0 compatible version
    Updating rand v0.10.1 -> v0.10.2 (available: v0.999.0)
```

Cargo mengabaikan rilis 0.999.0. Pada titik ini, kamu juga akan melihat perubahan di file _Cargo.lock_-mu yang mencatat bahwa versi crate `rand` yang sekarang kamu gunakan adalah 0.10.2. Untuk menggunakan `rand` versi 0.999.0 atau versi apa pun di seri 0.999._x_, kamu harus mengubah file _Cargo.toml_ menjadi seperti ini (jangan benar-benar melakukan perubahan ini karena contoh-contoh berikut mengasumsikan kamu menggunakan `rand` 0.10):

```toml
[dependencies]
rand = "0.999.0"
```

Saat kamu menjalankan `cargo build` berikutnya, Cargo akan memperbarui registry crate yang tersedia dan mengevaluasi ulang kebutuhan `rand`-mu sesuai versi baru yang telah kamu tentukan.

Masih banyak yang bisa dibahas tentang [Cargo][doccargo]<!-- ignore --> dan [ekosistemnya][doccratesio]<!-- ignore -->, yang akan kita diskusikan di Bab 14, tetapi untuk sekarang, itu saja yang perlu kamu tahu. Cargo membuat penggunaan ulang library menjadi sangat mudah, sehingga para Rustacean dapat menulis proyek yang lebih kecil yang dirakit dari sejumlah package.

### Menghasilkan Angka Acak

Mari kita mulai menggunakan `rand` untuk menghasilkan angka yang akan ditebak. Langkah berikutnya adalah memperbarui _src/main.rs_, seperti yang ditunjukkan pada Listing 2-3.

<Listing number="2-3" file-name="src/main.rs" caption="Adding code to generate a random number">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-03/src/main.rs:all}}
```

</Listing>

Pertama, kita menambahkan baris `use rand::prelude::*;`. Modul `prelude` berisi bagian-bagian crate `rand` yang paling sering digunakan, dan `use` membuat item-item tersebut tersedia dalam scope program kita.

Selanjutnya, kita menambahkan dua baris di tengah. Pada baris pertama, kita memanggil fungsi `rand::rng` yang memberi kita random number generator tertentu yang akan kita gunakan: salah satu yang lokal untuk thread eksekusi saat ini dan di-seed oleh sistem operasi. Lalu, kita memanggil method `random_range` pada random number generator tersebut. Method ini didefinisikan oleh trait `RngExt` yang merupakan bagian dari modul `rand::prelude` yang kita bawa ke scope dengan statement `use rand::prelude::*;`. Method `random_range` menerima range expression sebagai argumen dan menghasilkan angka acak dalam range tersebut. Jenis range expression yang kita gunakan di sini berbentuk `start..=end` dan inklusif pada batas bawah dan atas, jadi kita perlu menentukan `1..=100` untuk meminta angka antara 1 dan 100.

> Catatan: Kamu tidak akan langsung tahu apa yang perlu dibawa ke scope dan method serta fungsi mana yang perlu dipanggil dari sebuah crate, jadi setiap crate memiliki dokumentasi dengan petunjuk penggunaannya. Fitur keren lain dari Cargo adalah menjalankan perintah `cargo doc --open` akan meng-compile dokumentasi yang disediakan oleh semua dependency-mu secara lokal dan membukanya di browser. Jika kamu tertarik dengan fungsionalitas lain di crate `rand`, misalnya, jalankan `cargo doc --open` dan klik `rand` di sidebar sebelah kiri.

Baris baru kedua mencetak angka rahasianya. Ini berguna saat kita mengembangkan program agar bisa mengujinya, tetapi kita akan menghapusnya dari versi final. Tidak seru namanya permainan kalau program mencetak jawabannya begitu mulai!

Coba jalankan programnya beberapa kali:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-03/
cargo run
4
cargo run
5
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 7
Please input your guess.
4
You guessed: 4

$ cargo run
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.02s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 83
Please input your guess.
5
You guessed: 5
```

Kamu seharusnya mendapatkan angka acak yang berbeda-beda, dan semuanya harus berupa angka antara 1 dan 100. Jika kamu mendapatkan warning, aman untuk diabaikan. Jika kamu mendapatkan error, tolong periksa bahwa kamu sudah menulis `rand = "0.10.1"` di *Cargo.toml*-mu karena versi `rand` di masa depan mungkin memiliki API yang berbeda, tetapi versi apa pun di seri `0.10` seharusnya berjalan dengan kode di bab ini.

## Membandingkan Tebakan dengan Angka Rahasia

Sekarang kita sudah punya input dari pengguna dan angka acak, kita bisa membandingkan keduanya. Langkah itu ditunjukkan di Listing 2-4. Perhatikan bahwa kode ini belum akan compile, seperti yang akan kita jelaskan.

<Listing number="2-4" file-name="src/main.rs" caption="Menangani kemungkinan nilai return dari membandingkan dua angka">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-04/src/main.rs:here}}
```

</Listing>

Pertama, kita menambahkan statement `use` lagi, membawa tipe bernama `std::cmp::Ordering` ke scope dari standard library. Tipe `Ordering` adalah enum lain dan memiliki varian `Less`, `Greater`, dan `Equal`. Ini adalah tiga hasil yang mungkin ketika kamu membandingkan dua nilai.

Lalu, kita menambahkan lima baris baru di bagian bawah yang menggunakan tipe `Ordering`. Method `cmp` membandingkan dua nilai dan bisa dipanggil pada apa pun yang bisa dibandingkan. Method ini menerima reference ke apa pun yang ingin kamu bandingkan: Di sini, ia membandingkan `guess` dengan `secret_number`. Kemudian, ia mengembalikan varian dari enum `Ordering` yang kita bawa ke scope dengan statement `use`. Kita menggunakan ekspresi [`match`][match]<!-- ignore --> untuk memutuskan apa yang dilakukan selanjutnya berdasarkan varian `Ordering` mana yang dikembalikan dari pemanggilan `cmp` dengan nilai-nilai di `guess` dan `secret_number`.

Ekspresi `match` terdiri dari _arm_. Satu arm terdiri dari _pattern_ untuk dicocokkan, dan kode yang harus dijalankan jika nilai yang diberikan ke `match` cocok dengan pattern arm tersebut. Rust mengambil nilai yang diberikan ke `match` dan memeriksa pattern setiap arm secara bergantian. Pattern dan konstruksi `match` adalah fitur Rust yang powerful: Keduanya memungkinkan kamu mengekspresikan berbagai situasi yang mungkin ditemui kode kamu, dan memastikan kamu menangani semuanya. Fitur-fitur ini akan dibahas secara detail di Bab 6 dan Bab 19.

Mari kita telusuri contoh dengan ekspresi `match` yang kita gunakan di sini. Katakanlah pengguna menebak 50 dan angka rahasia yang dihasilkan secara acak kali ini adalah 38.

Ketika kode membandingkan 50 dengan 38, method `cmp` akan mengembalikan `Ordering::Greater` karena 50 lebih besar dari 38. Ekspresi `match` mendapatkan nilai `Ordering::Greater` dan mulai memeriksa pattern setiap arm. Ia melihat pattern arm pertama, `Ordering::Less`, dan melihat bahwa nilai `Ordering::Greater` tidak cocok dengan `Ordering::Less`, jadi ia mengabaikan kode di arm itu dan pindah ke arm berikutnya. Pattern arm berikutnya adalah `Ordering::Greater`, yang _memang_ cocok dengan `Ordering::Greater`! Kode terkait di arm itu akan dieksekusi dan mencetak `Too big!` ke layar. Ekspresi `match` berakhir setelah kecocokan pertama yang berhasil, jadi ia tidak akan melihat arm terakhir dalam skenario ini.

Namun, kode di Listing 2-4 belum akan compile. Mari kita coba:

<!--
The error numbers in this output should be that of the code **WITHOUT** the
anchor or snip comments
-->

```console
{{#include ../listings/ch02-guessing-game-tutorial/listing-02-04/output.txt}}
```

Inti dari error menyatakan bahwa ada _mismatched types_. Rust memiliki sistem tipe statis yang kuat. Namun, ia juga memiliki type inference. Ketika kita menulis `let mut guess = String::new()`, Rust bisa menyimpulkan bahwa `guess` seharusnya bertipe `String` dan tidak memaksa kita menulis tipenya. Di sisi lain, `secret_number` adalah tipe angka. Beberapa tipe angka Rust bisa memiliki nilai antara 1 dan 100: `i32`, angka 32-bit; `u32`, angka 32-bit unsigned; `i64`, angka 64-bit; serta lainnya. Kecuali ditentukan lain, Rust default ke `i32`, yang merupakan tipe `secret_number` kecuali kamu menambahkan informasi tipe di tempat lain yang akan menyebabkan Rust menyimpulkan tipe numerik yang berbeda. Alasan error-nya adalah Rust tidak bisa membandingkan string dan tipe angka.

Pada akhirnya, kita ingin mengonversi `String` yang dibaca program sebagai input menjadi tipe angka agar kita bisa membandingkannya secara numerik dengan angka rahasia. Kita melakukannya dengan menambahkan baris ini ke body function `main`:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/src/main.rs:here}}
```

Barisnya adalah:

```rust,ignore
let guess: u32 = guess.trim().parse().expect("Please type a number!");
```

Kita membuat variable bernama `guess`. Tapi tunggu, bukankah program sudah memiliki variable bernama `guess`? Benar, tapi untungnya Rust mengizinkan kita melakukan shadowing terhadap nilai `guess` sebelumnya dengan nilai baru. _Shadowing_ memungkinkan kita menggunakan kembali nama variable `guess` daripada memaksa kita membuat dua variable unik, misalnya `guess_str` dan `guess`. Kita akan membahas ini lebih detail di [Bab 3][shadowing]<!-- ignore -->, tapi untuk sekarang, ketahuilah bahwa fitur ini sering digunakan ketika kamu ingin mengonversi nilai dari satu tipe ke tipe lain.

Kita mengikat variable baru ini ke ekspresi `guess.trim().parse()`. `guess` dalam ekspresi merujuk ke variable `guess` asli yang berisi input sebagai string. Method `trim` pada instance `String` akan menghilangkan whitespace apa pun di awal dan akhir, yang harus kita lakukan sebelum bisa mengonversi string ke `u32`, yang hanya bisa berisi data numerik. Pengguna harus menekan <kbd>enter</kbd> untuk memenuhi `read_line` dan memasukkan tebakan mereka, yang menambahkan karakter newline ke string. Misalnya, jika pengguna mengetik <kbd>5</kbd> dan menekan <kbd>enter</kbd>, `guess` terlihat seperti ini: `5\n`. `\n` merepresentasikan "newline." (Di Windows, menekan <kbd>enter</kbd> menghasilkan carriage return dan newline, `\r\n`.) Method `trim` menghilangkan `\n` atau `\r\n`, sehingga hasilnya hanya `5`.

[Method `parse` pada string][parse]<!-- ignore --> mengonversi string ke tipe lain. Di sini, kita menggunakannya untuk mengonversi dari string ke angka. Kita perlu memberi tahu Rust tipe angka persis yang kita inginkan dengan menggunakan `let guess: u32`. Titik dua (`:`) setelah `guess` memberi tahu Rust bahwa kita akan menganotasi tipe variable. Rust memiliki beberapa tipe angka bawaan; `u32` yang terlihat di sini adalah integer 32-bit unsigned. Ini adalah pilihan default yang baik untuk angka positif kecil. Kamu akan mempelajari tipe angka lain di [Bab 3][integers]<!-- ignore -->.

Selain itu, anotasi `u32` dalam contoh program ini dan perbandingan dengan `secret_number` berarti Rust akan menyimpulkan bahwa `secret_number` juga harus bertipe `u32`. Jadi, sekarang perbandingan akan dilakukan antara dua nilai dengan tipe yang sama!

Method `parse` hanya akan bekerja pada karakter yang secara logis bisa dikonversi menjadi angka dan karenanya mudah menyebabkan error. Jika, misalnya, string berisi `A👍%`, tidak akan ada cara untuk mengonversinya menjadi angka. Karena bisa gagal, method `parse` mengembalikan tipe `Result`, sama seperti yang dilakukan method `read_line` (dibahas sebelumnya di [“Handling Potential Failure with `Result`”](#handling-potential-failure-with-result)<!-- ignore -->). Kita akan memperlakukan `Result` ini dengan cara yang sama dengan menggunakan method `expect` lagi. Jika `parse` mengembalikan varian `Err` dari `Result` karena tidak bisa membuat angka dari string, pemanggilan `expect` akan membuat game crash dan mencetak pesan yang kita berikan. Jika `parse` berhasil mengonversi string menjadi angka, ia akan mengembalikan varian `Ok` dari `Result`, dan `expect` akan mengembalikan angka yang kita inginkan dari nilai `Ok`.

Mari kita jalankan programnya sekarang:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-03-convert-string-to-number/
touch src/main.rs
cargo run
  76
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.26s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 58
Please input your guess.
  76
You guessed: 76
Too big!
```

Bagus! Meskipun ada spasi yang ditambahkan sebelum tebakan, program tetap bisa mengetahui bahwa pengguna menebak 76. Jalankan program beberapa kali untuk memverifikasi perilaku yang berbeda dengan berbagai jenis input: Tebak angka dengan benar, tebak angka yang terlalu tinggi, dan tebak angka yang terlalu rendah.

Kita sudah memiliki sebagian besar game yang berfungsi sekarang, tapi pengguna hanya bisa menebak satu kali. Mari kita ubah itu dengan menambahkan loop!

## Mengizinkan Beberapa Tebakan dengan Looping

Keyword `loop` membuat infinite loop. Kita akan menambahkan loop untuk memberi pengguna lebih banyak kesempatan menebak angka:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-04-looping/src/main.rs:here}}
```

Seperti yang kamu lihat, kita sudah memindahkan semua hal mulai dari prompt input tebakan ke dalam sebuah loop. Pastikan kamu mengindentasi baris-baris di dalam loop dengan empat spasi tambahan dan jalankan programnya lagi. Program sekarang akan meminta tebakan lagi selamanya, yang sebenarnya memunculkan masalah baru. Sepertinya pengguna tidak bisa keluar!

Pengguna selalu bisa menginterupsi program dengan menggunakan keyboard shortcut <kbd>ctrl</kbd>-<kbd>C</kbd>. Tapi ada cara lain untuk kabur dari monster yang tak pernah puas ini, seperti yang disebutkan di pembahasan `parse` pada [“Comparing the Guess to the Secret Number”](#comparing-the-guess-to-the-secret-number)<!-- ignore -->: Jika pengguna memasukkan jawaban yang bukan angka, program akan crash. Kita bisa memanfaatkan itu untuk mengizinkan pengguna keluar, seperti yang ditunjukkan di sini:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/no-listing-04-looping/
touch src/main.rs
cargo run
(too small guess)
(too big guess)
(correct guess)
quit
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.23s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 59
Please input your guess.
45
You guessed: 45
Too small!
Please input your guess.
60
You guessed: 60
Too big!
Please input your guess.
59
You guessed: 59
You win!
Please input your guess.
quit

thread 'main' (6694925) panicked at src/main.rs:28:47:
Please type a number!: ParseIntError { kind: InvalidDigit }
note: run with `RUST_BACKTRACE=1` environment variable to display a backtrace
```

Mengetik `quit` akan keluar dari game, tapi seperti yang akan kamu sadari, memasukkan input non-angka apa pun juga akan melakukan hal yang sama. Ini kurang optimal, setidaknya; kita ingin game juga berhenti ketika angka yang benar ditebak.

### Keluar Setelah Tebakan yang Benar

Mari kita program game agar keluar ketika pengguna menang dengan menambahkan statement `break`:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/no-listing-05-quitting/src/main.rs:here}}
```

Menambahkan baris `break` setelah `You win!` membuat program keluar dari loop ketika pengguna menebak angka rahasia dengan benar. Keluar dari loop juga berarti keluar dari program, karena loop adalah bagian terakhir dari `main`.

### Menangani Input yang Tidak Valid

Untuk lebih menyempurnakan perilaku game, alih-alih membuat program crash ketika pengguna memasukkan non-angka, mari kita buat game mengabaikan non-angka sehingga pengguna bisa terus menebak. Kita bisa melakukannya dengan mengubah baris di mana `guess` dikonversi dari `String` ke `u32`, seperti yang ditunjukkan pada Listing 2-5.

<Listing number="2-5" file-name="src/main.rs" caption="Mengabaikan tebakan non-angka dan meminta tebakan lain alih-alih membuat program crash">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:here}}
```

</Listing>

Kita beralih dari pemanggilan `expect` ke ekspresi `match` untuk berpindah dari crash saat terjadi error menjadi menangani error tersebut. Ingat bahwa `parse` mengembalikan tipe `Result` dan `Result` adalah enum yang memiliki varian `Ok` dan `Err`. Kita menggunakan ekspresi `match` di sini, seperti yang kita lakukan dengan hasil `Ordering` dari method `cmp`.

Jika `parse` berhasil mengubah string menjadi angka, ia akan mengembalikan nilai `Ok` yang berisi angka hasilnya. Nilai `Ok` itu akan cocok dengan pola arm pertama, dan ekspresi `match` akan langsung mengembalikan nilai `num` yang dihasilkan `parse` dan diletakkan di dalam nilai `Ok`. Angka itu akan berakhir tepat di tempat yang kita inginkan di variabel `guess` baru yang kita buat.

Jika `parse` _tidak_ berhasil mengubah string menjadi angka, ia akan mengembalikan nilai `Err` yang berisi lebih banyak informasi tentang error tersebut. Nilai `Err` tidak cocok dengan pola `Ok(num)` di arm `match` pertama, tapi cocok dengan pola `Err(_)` di arm kedua. Underscore, `_`, adalah nilai catch-all; dalam contoh ini, kita mengatakan bahwa kita ingin mencocokkan semua nilai `Err`, apa pun informasi yang ada di dalamnya. Jadi, program akan mengeksekusi kode arm kedua, `continue`, yang memberitahu program untuk menuju iterasi berikutnya dari `loop` dan meminta tebakan lain. Jadi, secara efektif, program mengabaikan semua error yang mungkin ditemui `parse`!

Sekarang semua yang ada di program seharusnya bekerja seperti yang diharapkan. Mari kita coba:

<!-- manual-regeneration
cd listings/ch02-guessing-game-tutorial/listing-02-05/
cargo run
(too small guess)
(too big guess)
foo
(correct guess)
-->

```console
$ cargo run
   Compiling guessing_game v0.1.0 (file:///projects/guessing_game)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.13s
     Running `target/debug/guessing_game`
Guess the number!
The secret number is: 61
Please input your guess.
10
You guessed: 10
Too small!
Please input your guess.
99
You guessed: 99
Too big!
Please input your guess.
foo
Please input your guess.
61
You guessed: 61
You win!
```

Keren! Dengan satu sentuhan akhir yang kecil, kita akan menyelesaikan guessing game ini. Ingat bahwa program masih mencetak angka rahasia. Itu berfungsi baik untuk pengujian, tapi merusak game. Mari kita hapus `println!` yang menampilkan angka rahasia. Listing 2-6 menunjukkan kode finalnya.

<Listing number="2-6" file-name="src/main.rs" caption="Kode guessing game yang lengkap">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-06/src/main.rs}}
```

</Listing>

Sampai di sini, kamu sudah berhasil membangun guessing game. Selamat!

## Ringkasan

Proyek ini adalah cara praktik langsung untuk memperkenalkan banyak konsep baru Rust kepada kamu: `let`, `match`, function, penggunaan crate eksternal, dan lainnya. Di beberapa bab berikutnya, kamu akan mempelajari konsep-konsep ini lebih detail. Bab 3 membahas konsep yang dimiliki sebagian besar bahasa pemrograman, seperti variable, tipe data, dan function, serta menunjukkan cara menggunakannya di Rust. Bab 4 mengeksplorasi ownership, fitur yang membuat Rust berbeda dari bahasa lain. Bab 5 membahas struct dan sintaks method, dan Bab 6 menjelaskan cara kerja enum.

[prelude]: ../std/prelude/index.html
[variables-and-mutability]: ch03-01-variables-and-mutability.html#variables-and-mutability
[comments]: ch03-04-comments.html
[string]: ../std/string/struct.String.html
[iostdin]: ../std/io/struct.Stdin.html
[read_line]: ../std/io/struct.Stdin.html#method.read_line
[result]: ../std/result/enum.Result.html
[enums]: ch06-00-enums.html
[expect]: ../std/result/enum.Result.html#method.expect
[recover]: ch09-02-recoverable-errors-with-result.html
[randcrate]: https://crates.io/crates/rand
[semver]: http://semver.org
[cratesio]: https://crates.io/
[doccargo]: https://doc.rust-lang.org/cargo/
[doccratesio]: https://doc.rust-lang.org/cargo/reference/publishing.html
[match]: ch06-02-match.html
[shadowing]: ch03-01-variables-and-mutability.html#shadowing
[parse]: ../std/primitive.str.html#method.parse
[integers]: ch03-02-data-types.html#integer-types
