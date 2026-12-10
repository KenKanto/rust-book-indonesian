## Hello, Cargo!

Cargo adalah build system dan package manager milik Rust. Sebagian besar Rustacean menggunakan tool ini untuk mengelola proyek Rust mereka karena Cargo menangani banyak tugas untukmu, seperti membangun kode, mengunduh library yang dibutuhkan kode, dan membangun library tersebut. (Kita menyebut library yang dibutuhkan kodemu sebagai _dependencies_.)

Program Rust paling sederhana, seperti yang sudah kita tulis sejauh ini, tidak punya dependencies apa pun. Kalau kita membangun proyek "Hello, world!" dengan Cargo, Cargo hanya akan memakai bagian yang menangani pembangunan kode. Saat kamu menulis program Rust yang lebih kompleks, kamu akan menambahkan dependencies, dan kalau kamu memulai proyek menggunakan Cargo, menambahkan dependencies akan jauh lebih mudah.

Karena mayoritas besar proyek Rust menggunakan Cargo, sisa buku ini mengasumsikan kamu juga menggunakan Cargo. Cargo sudah terpasang bersama Rust kalau kamu memakai installer resmi yang dibahas di bagian [“Installation”][installation]<!-- ignore -->. Kalau kamu memasang Rust dengan cara lain, periksa apakah Cargo sudah terpasang dengan mengetikkan perintah berikut di terminal:

```console
$ cargo --version
```

Kalau kamu melihat nomor versi, berarti Cargo sudah terpasang! Kalau kamu melihat error, seperti `command not found`, lihat dokumentasi untuk cara instalasimu untuk menentukan bagaimana memasang Cargo secara terpisah.

### Membuat Proyek dengan Cargo

Mari kita buat proyek baru menggunakan Cargo dan lihat bagaimana bedanya dengan proyek "Hello, world!" kita sebelumnya. Kembali ke direktori _projects_ kamu (atau di mana pun kamu memutuskan menyimpan kode). Lalu, di sistem operasi apa pun, jalankan perintah berikut:

```console
$ cargo new hello_cargo
$ cd hello_cargo
```

Perintah pertama membuat direktori dan proyek baru bernama _hello_cargo_. Kita menamai proyek kita _hello_cargo_, dan Cargo membuat file-filenya di direktori dengan nama yang sama.

Masuk ke direktori _hello_cargo_ dan lihat daftar file-nya. Kamu akan melihat bahwa Cargo telah membuatkan dua file dan satu direktori untuk kita: file _Cargo.toml_ dan direktori _src_ yang berisi file _main.rs_.

Cargo juga telah menginisialisasi repositori Git baru beserta file _.gitignore_. File Git tidak akan dibuat kalau kamu menjalankan `cargo new` di dalam repositori Git yang sudah ada; kamu bisa menimpa perilaku ini dengan menggunakan `cargo new --vcs=git`.

> Catatan: Git adalah version control system yang umum. Kamu bisa mengubah `cargo new` agar memakai version control system lain atau tanpa version control system dengan menggunakan flag `--vcs`. Jalankan `cargo new --help` untuk melihat opsi yang tersedia.

Buka _Cargo.toml_ di editor teks pilihanmu. Isinya seharusnya mirip dengan kode di Listing 1-2.

<Listing number="1-2" file-name="Cargo.toml" caption="Isi *Cargo.toml* yang dibuat oleh `cargo new`">

```toml
[package]
name = "hello_cargo"
version = "0.1.0"
edition = "2024"

[dependencies]
```

</Listing>

File ini berformat [_TOML_][toml]<!-- ignore --> (_Tom's Obvious, Minimal Language_), yang merupakan format konfigurasi Cargo.

Baris pertama, `[package]`, adalah heading bagian yang menandakan bahwa pernyataan berikutnya mengonfigurasi sebuah package. Saat kita menambahkan lebih banyak informasi ke file ini, kita akan menambahkan bagian-bagian lain.

Tiga baris berikutnya mengatur informasi konfigurasi yang dibutuhkan Cargo untuk mengompilasi programmu: nama, versi, dan edition Rust yang digunakan. Kita akan membahas key `edition` di [Appendix E][appendix-e]<!-- ignore -->.

Baris terakhir, `[dependencies]`, adalah awal dari bagian untuk mendaftar dependencies proyekmu. Di Rust, package kode disebut sebagai _crates_. Kita tidak akan membutuhkan crate lain untuk proyek ini, tapi kita akan membutuhkannya di proyek pertama pada Bab 2, jadi kita akan menggunakan bagian dependencies ini nanti.

Sekarang buka _src/main.rs_ dan lihat isinya:

<span class="filename">Filename: src/main.rs</span>

```rust
fn main() {
    println!("Hello, world!");
}
```

Cargo telah membuatkan program "Hello, world!" untukmu, persis seperti yang kita tulis di Listing 1-1! Sejauh ini, perbedaan antara proyek kita dan proyek yang dibuat Cargo adalah Cargo menempatkan kode di direktori _src_, dan kita punya file konfigurasi _Cargo.toml_ di direktori paling atas.

Cargo mengharapkan file sumbermu berada di dalam direktori _src_. Direktori proyek tingkat atas hanya untuk file README, informasi lisensi, file konfigurasi, dan apa pun yang tidak berhubungan dengan kodemu. Menggunakan Cargo membantumu mengorganisasi proyekmu. Ada tempat untuk segalanya, dan semuanya ada di tempatnya.

Kalau kamu memulai proyek yang tidak menggunakan Cargo, seperti yang kita lakukan dengan proyek "Hello, world!", kamu bisa mengonversinya menjadi proyek yang menggunakan Cargo. Pindahkan kode proyek ke direktori _src_ dan buat file _Cargo.toml_ yang sesuai. Salah satu cara mudah untuk mendapatkan file _Cargo.toml_ itu adalah menjalankan `cargo init`, yang akan membuatnya untukmu secara otomatis.

### Membangun dan Menjalankan Proyek Cargo

Sekarang mari kita lihat apa yang berbeda saat kita membangun dan menjalankan program "Hello, world!" dengan Cargo! Dari direktori _hello_cargo_ kamu, bangun proyekmu dengan mengetikkan perintah berikut:

```console
$ cargo build
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 2.85 secs
```

Perintah ini membuat file executable di _target/debug/hello_cargo_ (atau _target\debug\hello_cargo.exe_ di Windows), bukan di direktori saat ini. Karena build default adalah debug build, Cargo menempatkan binary di direktori bernama _debug_. Kamu bisa menjalankan executable-nya dengan perintah ini:

```console
$ ./target/debug/hello_cargo # or .\target\debug\hello_cargo.exe on Windows
Hello, world!
```

Kalau semuanya berjalan lancar, `Hello, world!` seharusnya tercetak di terminal. Menjalankan `cargo build` untuk pertama kalinya juga membuat Cargo membuat file baru di tingkat atas: _Cargo.lock_. File ini melacak versi persis dari dependencies di proyekmu. Proyek ini tidak punya dependencies, jadi file-nya agak kosong. Kamu tidak akan pernah perlu mengubah file ini secara manual; Cargo mengelola isinya untukmu.

Kita baru saja membangun proyek dengan `cargo build` dan menjalankannya dengan `./target/debug/hello_cargo`, tapi kita juga bisa menggunakan `cargo run` untuk mengompilasi kode lalu menjalankan executable hasilnya dalam satu perintah:

```console
$ cargo run
    Finished dev [unoptimized + debuginfo] target(s) in 0.0 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Menggunakan `cargo run` lebih praktis daripada harus mengingat untuk menjalankan `cargo build` lalu memakai path lengkap ke binary, jadi sebagian besar developer menggunakan `cargo run`.

Perhatikan bahwa kali ini kita tidak melihat output yang menandakan Cargo sedang mengompilasi `hello_cargo`. Cargo tahu bahwa file-file tidak berubah, jadi ia tidak membangun ulang melainkan langsung menjalankan binary-nya. Kalau kamu mengubah kode sumbermu, Cargo akan membangun ulang proyek sebelum menjalankannya, dan kamu akan melihat output seperti ini:

```console
$ cargo run
   Compiling hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.33 secs
     Running `target/debug/hello_cargo`
Hello, world!
```

Cargo juga menyediakan perintah bernama `cargo check`. Perintah ini dengan cepat memeriksa kodemu untuk memastikan bisa dikompilasi tapi tidak menghasilkan executable:

```console
$ cargo check
   Checking hello_cargo v0.1.0 (file:///projects/hello_cargo)
    Finished dev [unoptimized + debuginfo] target(s) in 0.32 secs
```

Kenapa kamu tidak menginginkan executable? Sering kali, `cargo check` jauh lebih cepat daripada `cargo build` karena melewati langkah menghasilkan executable. Kalau kamu terus-menerus memeriksa pekerjaanmu saat menulis kode, menggunakan `cargo check` akan mempercepat proses memberi tahu apakah proyekmu masih bisa dikompilasi! Karena itu, banyak Rustacean menjalankan `cargo check` secara berkala saat menulis program untuk memastikan bisa dikompilasi. Lalu, mereka menjalankan `cargo build` saat siap menggunakan executable-nya.

Mari kita rangkum apa yang sudah kita pelajari sejauh ini tentang Cargo:

- Kita bisa membuat proyek menggunakan `cargo new`.
- Kita bisa membangun proyek menggunakan `cargo build`.
- Kita bisa membangun dan menjalankan proyek dalam satu langkah menggunakan `cargo run`.
- Kita bisa membangun proyek tanpa menghasilkan binary untuk memeriksa error menggunakan `cargo check`.
- Alih-alih menyimpan hasil build di direktori yang sama dengan kode kita, Cargo menyimpannya di direktori _target/debug_.

Keuntungan tambahan menggunakan Cargo adalah perintahnya sama tidak peduli sistem operasi apa yang kamu gunakan. Jadi, mulai sekarang, kita tidak akan lagi memberikan instruksi khusus untuk Linux dan macOS versus Windows.

### Membangun untuk Release

Saat proyekmu akhirnya siap untuk dirilis, kamu bisa menggunakan `cargo build --release` untuk mengompilasinya dengan optimisasi. Perintah ini akan membuat executable di _target/release_ alih-alih _target/debug_. Optimisasi membuat kode Rust-mu berjalan lebih cepat, tapi mengaktifkannya memperpanjang waktu yang dibutuhkan programmu untuk dikompilasi. Inilah sebabnya ada dua profile berbeda: satu untuk pengembangan, saat kamu ingin membangun ulang dengan cepat dan sering, dan satu lagi untuk membangun program final yang akan kamu berikan ke pengguna yang tidak akan dibangun ulang berulang kali dan akan berjalan secepat mungkin. Kalau kamu melakukan benchmark waktu jalan kodemu, pastikan untuk menjalankan `cargo build --release` dan melakukan benchmark dengan executable di _target/release_.

<!-- Old headings. Do not remove or links may break. -->
<a id="cargo-as-convention"></a>

### Memanfaatkan Konvensi Cargo

Dengan proyek sederhana, Cargo tidak memberikan banyak nilai dibandingkan hanya menggunakan `rustc`, tapi ia akan membuktikan kegunaannya saat programmu menjadi lebih rumit. Begitu program tumbuh menjadi banyak file atau membutuhkan dependency, jauh lebih mudah membiarkan Cargo mengoordinasikan build.

Meskipun proyek `hello_cargo` sederhana, ia sekarang menggunakan banyak tooling nyata yang akan kamu pakai di sisa karier Rust-mu. Bahkan, untuk mengerjakan proyek yang sudah ada, kamu bisa menggunakan perintah berikut untuk checkout kode menggunakan Git, pindah ke direktori proyek tersebut, dan membangunnya:

```console
$ git clone example.org/someproject
$ cd someproject
$ cargo build
```

Untuk informasi lebih lanjut tentang Cargo, lihat [dokumentasinya][cargo].

## Ringkasan

Kamu sudah memulai perjalanan Rust-mu dengan sangat baik! Di bab ini, kamu telah mempelajari cara:

- Memasang versi stabil terbaru Rust menggunakan `rustup`.
- Memperbarui ke versi Rust yang lebih baru.
- Membuka dokumentasi yang terpasang secara lokal.
- Menulis dan menjalankan program "Hello, world!" menggunakan `rustc` secara langsung.
- Membuat dan menjalankan proyek baru menggunakan konvensi Cargo.

Ini waktu yang tepat untuk membangun program yang lebih substansial agar terbiasa membaca dan menulis kode Rust. Jadi, di Bab 2, kita akan membangun program permainan tebak-tebakan. Kalau kamu lebih suka mulai dengan mempelajari bagaimana konsep pemrograman umum bekerja di Rust, lihat Bab 3 lalu kembali ke Bab 2.

[installation]: ch01-01-installation.html#installation
[toml]: https://toml.io
[appendix-e]: appendix-05-editions.html
[cargo]: https://doc.rust-lang.org/cargo/
