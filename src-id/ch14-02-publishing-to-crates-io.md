## Menerbitkan Crate ke Crates.io

Kita sudah menggunakan package dari [crates.io](https://crates.io/)<!-- ignore --> sebagai dependency proyek kita, tapi kamu juga bisa membagikan kode kamu ke orang lain dengan menerbitkan package milikmu sendiri. Registry crate di [crates.io](https://crates.io/)<!-- ignore --> mendistribusikan source code package kamu, jadi utamanya ia menampung kode yang bersifat open source.

Rust dan Cargo punya fitur-fitur yang membuat package yang kamu terbitkan lebih mudah ditemukan dan digunakan orang. Kita akan membahas beberapa fitur ini selanjutnya, lalu menjelaskan cara menerbitkan sebuah package.

### Membuat Documentation Comment yang Berguna

Mendokumentasikan package kamu dengan akurat akan membantu pengguna lain tahu bagaimana dan kapan menggunakannya, jadi ada baiknya kamu meluangkan waktu untuk menulis dokumentasi. Di Bab 3, kita sudah membahas cara memberi komentar pada kode Rust menggunakan dua garis miring, `//`. Rust juga punya jenis komentar khusus untuk dokumentasi, yang dikenal sebagai _documentation comment_, yang akan menghasilkan dokumentasi HTML. HTML tersebut menampilkan isi documentation comment untuk item public API yang ditujukan bagi programmer yang ingin tahu cara _menggunakan_ crate kamu, bukan bagaimana crate kamu _diimplementasikan_.

Documentation comment menggunakan tiga garis miring, `///`, bukan dua, dan mendukung notasi Markdown untuk memformat teks. Letakkan documentation comment tepat sebelum item yang didokumentasikan. Listing 14-1 menunjukkan documentation comment untuk sebuah function `add_one` di crate bernama `my_crate`.

<Listing number="14-1" file-name="src/lib.rs" caption="Sebuah documentation comment untuk sebuah function">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-01/src/lib.rs}}
```

</Listing>

Di sini, kita memberikan deskripsi tentang apa yang dilakukan function `add_one`, memulai sebuah bagian dengan heading `Examples`, lalu menyediakan kode yang mendemonstrasikan cara menggunakan function `add_one`. Kita bisa menghasilkan dokumentasi HTML dari documentation comment ini dengan menjalankan `cargo doc`. Perintah ini menjalankan tool `rustdoc` yang didistribusikan bersama Rust dan menaruh dokumentasi HTML yang dihasilkan di direktori _target/doc_.

Untuk kemudahan, menjalankan `cargo doc --open` akan membangun HTML untuk dokumentasi crate kamu saat ini (serta dokumentasi untuk semua dependency crate kamu) dan membuka hasilnya di web browser. Navigasikan ke function `add_one` dan kamu akan melihat bagaimana teks di documentation comment dirender, seperti yang ditunjukkan pada Figure 14-1.

<img alt="Rendered HTML documentation for the `add_one` function of `my_crate`" src="img/trpl14-01.png" class="center" />

<span class="caption">Figure 14-1: Dokumentasi HTML untuk function `add_one`</span>

#### Bagian yang Umum Digunakan

Kita menggunakan heading Markdown `# Examples` di Listing 14-1 untuk membuat sebuah bagian di HTML dengan judul "Examples." Berikut beberapa bagian lain yang umum digunakan penulis crate dalam dokumentasi mereka:

- **Panics**: Ini adalah skenario di mana function yang didokumentasikan bisa panic. Pemanggil function yang tidak ingin programnya panic harus memastikan mereka tidak memanggil function tersebut dalam situasi-situasi ini.
- **Errors**: Jika function mengembalikan `Result`, menjelaskan jenis-jenis error yang mungkin terjadi dan kondisi apa yang bisa menyebabkan error tersebut dikembalikan bisa membantu pemanggil sehingga mereka bisa menulis kode untuk menangani berbagai jenis error dengan cara yang berbeda.
- **Safety**: Jika function tersebut `unsafe` untuk dipanggil (kita membahas unsafety di Bab 20), harus ada bagian yang menjelaskan mengapa function tersebut unsafe dan mencakup invariant yang diharapkan function tersebut dipenuhi oleh pemanggilnya.

Sebagian besar documentation comment tidak memerlukan semua bagian ini, tapi ini adalah checklist yang bagus untuk mengingatkan kamu tentang aspek-aspek kode kamu yang akan menarik untuk diketahui pengguna.

#### Documentation Comment sebagai Test

Menambahkan contoh code block di documentation comment kamu bisa membantu mendemonstrasikan cara menggunakan library kamu dan punya bonus tambahan: Menjalankan `cargo test` akan menjalankan contoh kode di dokumentasi kamu sebagai test! Tidak ada yang lebih baik daripada dokumentasi dengan contoh. Tapi tidak ada yang lebih buruk daripada contoh yang tidak berfungsi karena kodenya sudah berubah sejak dokumentasi ditulis. Jika kita menjalankan `cargo test` dengan dokumentasi untuk function `add_one` dari Listing 14-1, kita akan melihat sebuah bagian di hasil test yang terlihat seperti ini:

<!-- manual-regeneration
cd listings/ch14-more-about-cargo/listing-14-01/
cargo test
copy just the doc-tests section below
-->

```text
   Doc-tests my_crate

running 1 test
test src/lib.rs - add_one (line 5) ... ok

test result: ok. 1 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out; finished in 0.27s
```

Sekarang, jika kita mengubah function atau contohnya sehingga `assert_eq!` di contoh tersebut panic, lalu menjalankan `cargo test` lagi, kita akan melihat bahwa doc test menangkap bahwa contoh dan kodenya sudah tidak sinkron satu sama lain!

<!-- Old headings. Do not remove or links may break. -->

<a id="commenting-contained-items"></a>

#### Komentar untuk Item yang Mengandungnya

Gaya doc comment `//!` menambahkan dokumentasi ke item yang *mengandung* komentar tersebut, bukan ke item yang *mengikuti* komentar tersebut. Kita biasanya menggunakan doc comment ini di dalam file crate root (menurut konvensi _src/lib.rs_) atau di dalam sebuah module untuk mendokumentasikan crate atau module secara keseluruhan.

Sebagai contoh, untuk menambahkan dokumentasi yang menjelaskan tujuan crate `my_crate` yang berisi function `add_one`, kita menambahkan documentation comment yang diawali dengan `//!` di awal file _src/lib.rs_, seperti yang ditunjukkan pada Listing 14-2.

<Listing number="14-2" file-name="src/lib.rs" caption="Dokumentasi untuk crate `my_crate` secara keseluruhan">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-02/src/lib.rs:here}}
```

</Listing>

Perhatikan tidak ada kode apa pun setelah baris terakhir yang diawali dengan `//!`. Karena kita memulai komentar dengan `//!` bukan `///`, kita mendokumentasikan item yang mengandung komentar ini, bukan item yang mengikuti komentar ini. Dalam kasus ini, item tersebut adalah file _src/lib.rs_, yang merupakan crate root. Komentar-komentar ini mendeskripsikan seluruh crate.

Ketika kita menjalankan `cargo doc --open`, komentar-komentar ini akan ditampilkan di halaman depan dokumentasi untuk `my_crate` di atas daftar item public di crate tersebut, seperti yang ditunjukkan pada Figure 14-2.

Documentation comment di dalam item sangat berguna terutama untuk mendeskripsikan crate dan module. Gunakan komentar ini untuk menjelaskan tujuan keseluruhan dari container tersebut agar membantu pengguna kamu memahami organisasi crate.

<img alt="Rendered HTML documentation with a comment for the crate as a whole" src="img/trpl14-02.png" class="center" />

<span class="caption">Figure 14-2: Dokumentasi yang dirender untuk `my_crate`, termasuk komentar yang mendeskripsikan crate secara keseluruhan</span>

<!-- Old headings. Do not remove or links may break. -->

<a id="exporting-a-convenient-public-api-with-pub-use"></a>

### Mengekspor Public API yang Nyaman

Struktur public API kamu adalah pertimbangan utama saat menerbitkan sebuah crate. Orang yang menggunakan crate kamu kurang familiar dengan strukturnya dibandingkan kamu dan mungkin kesulitan menemukan bagian yang ingin mereka gunakan jika crate kamu punya hierarki module yang besar.

Di Bab 7, kita sudah membahas cara membuat item menjadi public menggunakan keyword `pub`, dan cara membawa item ke dalam scope dengan keyword `use`. Namun, struktur yang masuk akal bagi kamu saat mengembangkan sebuah crate mungkin tidak begitu nyaman bagi pengguna kamu. Kamu mungkin ingin mengorganisasi struct kamu dalam hierarki yang berisi beberapa level, tapi kemudian orang yang ingin menggunakan tipe yang kamu definisikan jauh di dalam hierarki tersebut mungkin kesulitan menemukan bahwa tipe tersebut ada. Mereka juga mungkin kesal karena harus mengetik `use my_crate::some_module::another_module::UsefulType;` daripada `use my_crate::UsefulType;`.

Kabar baiknya adalah jika struktur tersebut _tidak_ nyaman bagi orang lain untuk digunakan dari library lain, kamu tidak perlu menyusun ulang organisasi internal kamu: Sebaliknya, kamu bisa me-re-export item untuk membuat struktur public yang berbeda dari struktur private kamu dengan menggunakan `pub use`. *Re-exporting* mengambil item public di satu lokasi dan membuatnya public di lokasi lain, seolah-olah item tersebut didefinisikan di lokasi lain tersebut.

Sebagai contoh, misalkan kita membuat library bernama `art` untuk memodelkan konsep-konsep artistik. Di dalam library ini ada dua module: module `kinds` yang berisi dua enum bernama `PrimaryColor` dan `SecondaryColor`, dan module `utils` yang berisi function bernama `mix`, seperti yang ditunjukkan pada Listing 14-3.

<Listing number="14-3" file-name="src/lib.rs" caption="Sebuah library `art` dengan item yang diorganisasi ke dalam module `kinds` dan `utils`">

```rust,noplayground,test_harness
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-03/src/lib.rs:here}}
```

</Listing>

Figure 14-3 menunjukkan seperti apa halaman depan dokumentasi untuk crate ini yang dihasilkan oleh `cargo doc`.

<img alt="Rendered documentation for the `art` crate that lists the `kinds` and `utils` modules" src="img/trpl14-03.png" class="center" />

<span class="caption">Figure 14-3: Halaman depan dokumentasi untuk `art` yang menampilkan module `kinds` dan `utils`</span>

Perhatikan bahwa tipe `PrimaryColor` dan `SecondaryColor` tidak ditampilkan di halaman depan, begitu juga function `mix`. Kita harus mengklik `kinds` dan `utils` untuk melihatnya.

Crate lain yang bergantung pada library ini akan memerlukan statement `use` yang membawa item dari `art` ke dalam scope, dengan menyebutkan struktur module yang saat ini didefinisikan. Listing 14-4 menunjukkan contoh crate yang menggunakan item `PrimaryColor` dan `mix` dari crate `art`.

<Listing number="14-4" file-name="src/main.rs" caption="Sebuah crate yang menggunakan item dari crate `art` dengan struktur internalnya diekspor">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-04/src/main.rs}}
```

</Listing>

Penulis kode di Listing 14-4, yang menggunakan crate `art`, harus mencari tahu bahwa `PrimaryColor` ada di module `kinds` dan `mix` ada di module `utils`. Struktur module dari crate `art` lebih relevan bagi developer yang mengerjakan crate `art` daripada bagi mereka yang menggunakannya. Struktur internal tidak mengandung informasi berguna apa pun bagi seseorang yang mencoba memahami cara menggunakan crate `art`, melainkan menimbulkan kebingungan karena developer yang menggunakannya harus mencari tahu di mana harus melihat, dan harus menyebutkan nama module di statement `use`.

Untuk menghilangkan organisasi internal dari public API, kita bisa memodifikasi kode crate `art` di Listing 14-3 untuk menambahkan statement `pub use` guna me-re-export item di level teratas, seperti yang ditunjukkan pada Listing 14-5.

<Listing number="14-5" file-name="src/lib.rs" caption="Menambahkan statement `pub use` untuk me-re-export item">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-05/src/lib.rs:here}}
```

</Listing>

Dokumentasi API yang dihasilkan `cargo doc` untuk crate ini sekarang akan menampilkan dan menautkan re-export di halaman depan, seperti yang ditunjukkan pada Figure 14-4, membuat tipe `PrimaryColor` dan `SecondaryColor` serta function `mix` lebih mudah ditemukan.

<img alt="Rendered documentation for the `art` crate with the re-exports on the front page" src="img/trpl14-04.png" class="center" />

<span class="caption">Figure 14-4: Halaman depan dokumentasi untuk `art` yang menampilkan re-export</span>

Pengguna crate `art` tetap bisa melihat dan menggunakan struktur internal dari Listing 14-3 seperti yang didemonstrasikan di Listing 14-4, atau mereka bisa menggunakan struktur yang lebih nyaman di Listing 14-5, seperti yang ditunjukkan pada Listing 14-6.

<Listing number="14-6" file-name="src/main.rs" caption="Sebuah program yang menggunakan item yang di-re-export dari crate `art`">

```rust,ignore
{{#rustdoc_include ../listings/ch14-more-about-cargo/listing-14-06/src/main.rs:here}}
```

</Listing>

Dalam kasus di mana ada banyak module bersarang, me-re-export tipe di level teratas dengan `pub use` bisa membuat perbedaan signifikan dalam pengalaman orang yang menggunakan crate. Penggunaan umum lain dari `pub use` adalah me-re-export definisi sebuah dependency di crate saat ini untuk menjadikan definisi crate tersebut bagian dari public API crate kamu.

Membuat struktur public API yang berguna lebih merupakan seni daripada sains, dan kamu bisa melakukan iterasi untuk menemukan API yang paling cocok bagi pengguna kamu. Memilih `pub use` memberi kamu fleksibilitas dalam cara kamu menyusun crate kamu secara internal dan memisahkan struktur internal tersebut dari apa yang kamu tampilkan ke pengguna kamu. Lihatlah beberapa kode crate yang sudah kamu install untuk melihat apakah struktur internal mereka berbeda dari public API mereka.

### Menyiapkan Akun Crates.io

Sebelum kamu bisa menerbitkan crate apa pun, kamu perlu membuat akun di [crates.io](https://crates.io/)<!-- ignore --> dan mendapatkan API token. Untuk melakukannya, kunjungi halaman utama di [crates.io](https://crates.io/)<!-- ignore --> dan login melalui akun GitHub. (Akun GitHub saat ini merupakan persyaratan, tapi situs tersebut mungkin akan mendukung cara lain untuk membuat akun di masa depan.) Setelah kamu login, kunjungi pengaturan akun kamu di [https://crates.io/me/](https://crates.io/me/)<!-- ignore --> dan ambil API key kamu. Lalu, jalankan perintah `cargo login` dan tempel API key kamu saat diminta, seperti ini:

```console
$ cargo login
abcdefghijklmnopqrstuvwxyz012345
```

Perintah ini akan memberi tahu Cargo tentang API token kamu dan menyimpannya secara lokal di _~/.cargo/credentials.toml_. Perhatikan bahwa token ini bersifat rahasia: Jangan bagikan ke siapa pun. Jika kamu membagikannya ke siapa pun karena alasan apa pun, kamu harus mencabutnya dan membuat token baru di [crates.io](https://crates.io/)<!-- ignore -->.

### Menambahkan Metadata ke Crate Baru

Misalkan kamu punya crate yang ingin kamu terbitkan. Sebelum menerbitkan, kamu perlu menambahkan beberapa metadata di bagian `[package]` pada file _Cargo.toml_ crate tersebut.

Crate kamu memerlukan nama yang unik. Saat kamu mengerjakan crate secara lokal, kamu bisa menamai crate sesuka kamu. Namun, nama crate di [crates.io](https://crates.io/)<!-- ignore --> dialokasikan berdasarkan siapa cepat dia dapat. Setelah sebuah nama crate diambil, tidak ada orang lain yang bisa menerbitkan crate dengan nama tersebut. Sebelum mencoba menerbitkan crate, cari nama yang ingin kamu gunakan. Jika nama tersebut sudah dipakai, kamu perlu mencari nama lain dan mengedit field `name` di file _Cargo.toml_ pada bagian `[package]` untuk menggunakan nama baru tersebut saat menerbitkan, seperti ini:

<span class="filename">Filename: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
```

Bahkan jika kamu sudah memilih nama yang unik, ketika kamu menjalankan `cargo publish` untuk menerbitkan crate pada titik ini, kamu akan mendapatkan peringatan lalu error:

<!-- manual-regeneration
Create a new package with an unregistered name, making no further modifications
  to the generated package, so it is missing the description and license fields.
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
warning: manifest has no description, license, license-file, documentation, homepage or repository.
See https://doc.rust-lang.org/cargo/reference/manifest.html#package-metadata for more info.
--snip--
error: failed to publish to registry at https://crates.io

Caused by:
  the remote server responded with an error (status 400 Bad Request): missing or empty metadata fields: description, license. Please see https://doc.rust-lang.org/cargo/reference/manifest.html for more information on configuring these fields
```

Ini menghasilkan error karena kamu kekurangan beberapa informasi penting: Deskripsi dan lisensi diperlukan agar orang tahu apa yang dilakukan crate kamu dan dengan ketentuan apa mereka bisa menggunakannya. Di _Cargo.toml_, tambahkan deskripsi yang cukup satu atau dua kalimat, karena deskripsi tersebut akan muncul bersama crate kamu di hasil pencarian. Untuk field `license`, kamu perlu memberikan _license identifier value_. [Software Package Data Exchange (SPDX) dari Linux Foundation][spdx] mencantumkan identifier yang bisa kamu gunakan untuk nilai ini. Sebagai contoh, untuk menyatakan bahwa kamu melisensikan crate kamu menggunakan MIT License, tambahkan identifier `MIT`:

<span class="filename">Filename: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
license = "MIT"
```

Jika kamu ingin menggunakan lisensi yang tidak muncul di SPDX, kamu perlu menaruh teks lisensi tersebut di sebuah file, menyertakan file tersebut di proyek kamu, lalu menggunakan `license-file` untuk menyebutkan nama file tersebut alih-alih menggunakan key `license`.

Panduan tentang lisensi mana yang tepat untuk proyek kamu berada di luar cakupan buku ini. Banyak orang di komunitas Rust melisensikan proyek mereka dengan cara yang sama seperti Rust, yaitu menggunakan dual license `MIT OR Apache-2.0`. Praktik ini menunjukkan bahwa kamu juga bisa menyebutkan beberapa identifier lisensi yang dipisahkan dengan `OR` untuk memiliki beberapa lisensi bagi proyek kamu.

Dengan nama yang unik, versi, deskripsi, dan lisensi yang sudah ditambahkan, file _Cargo.toml_ untuk proyek yang siap diterbitkan mungkin terlihat seperti ini:

<span class="filename">Filename: Cargo.toml</span>

```toml
[package]
name = "guessing_game"
version = "0.1.0"
edition = "2024"
description = "A fun game where you guess what number the computer has chosen."
license = "MIT OR Apache-2.0"

[dependencies]
```

[Dokumentasi Cargo](https://doc.rust-lang.org/cargo/) menjelaskan metadata lain yang bisa kamu tentukan untuk memastikan orang lain bisa menemukan dan menggunakan crate kamu dengan lebih mudah.

### Menerbitkan ke Crates.io

Sekarang setelah kamu membuat akun, menyimpan API token kamu, memilih nama untuk crate kamu, dan menyebutkan metadata yang diperlukan, kamu siap menerbitkan! Menerbitkan crate akan mengunggah versi tertentu ke [crates.io](https://crates.io/)<!-- ignore --> untuk digunakan orang lain.

Hati-hati, karena penerbitan bersifat _permanen_. Versi tersebut tidak akan pernah bisa ditimpa, dan kodenya tidak bisa dihapus kecuali dalam keadaan tertentu. Salah satu tujuan utama Crates.io adalah bertindak sebagai arsip kode permanen sehingga build dari semua proyek yang bergantung pada crate dari [crates.io](https://crates.io/)<!-- ignore --> akan terus berfungsi. Mengizinkan penghapusan versi akan membuat tujuan tersebut mustahil tercapai. Namun, tidak ada batasan jumlah versi crate yang bisa kamu terbitkan.

Jalankan perintah `cargo publish` lagi. Sekarang seharusnya berhasil:

<!-- manual-regeneration
go to some valid crate, publish a new version
cargo publish
copy just the relevant lines below
-->

```console
$ cargo publish
    Updating crates.io index
   Packaging guessing_game v0.1.0 (file:///projects/guessing_game)
    Packaged 6 files, 1.2KiB (895.0B compressed)
   Verifying guessing_game v0.1.0 (file:///projects/guessing_game)
   Compiling guessing_game v0.1.0
(file:///projects/guessing_game/target/package/guessing_game-0.1.0)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.19s
   Uploading guessing_game v0.1.0 (file:///projects/guessing_game)
    Uploaded guessing_game v0.1.0 to registry `crates-io`
note: waiting for `guessing_game v0.1.0` to be available at registry
`crates-io`.
You may press ctrl-c to skip waiting; the crate should be available shortly.
   Published guessing_game v0.1.0 at registry `crates-io`
```

Selamat! Kamu sekarang sudah membagikan kode kamu ke komunitas Rust, dan siapa pun bisa dengan mudah menambahkan crate kamu sebagai dependency proyek mereka.

### Menerbitkan Versi Baru dari Crate yang Sudah Ada

Ketika kamu sudah membuat perubahan pada crate kamu dan siap merilis versi baru, kamu mengubah nilai `version` yang disebutkan di file _Cargo.toml_ kamu dan menerbitkannya ulang. Gunakan [aturan Semantic Versioning][semver] untuk memutuskan nomor versi berikutnya yang tepat, berdasarkan jenis perubahan yang kamu buat. Lalu, jalankan `cargo publish` untuk mengunggah versi baru tersebut.

<!-- Old headings. Do not remove or links may break. -->

<a id="removing-versions-from-cratesio-with-cargo-yank"></a>
<a id="deprecating-versions-from-cratesio-with-cargo-yank"></a>

### Menonaktifkan Versi dari Crates.io

Meskipun kamu tidak bisa menghapus versi-versi sebelumnya dari sebuah crate, kamu bisa mencegah proyek mana pun di masa depan menambahkannya sebagai dependency baru. Ini berguna ketika sebuah versi crate rusak karena satu dan lain hal. Dalam situasi seperti itu, Cargo mendukung yanking sebuah versi crate.

_Yanking_ sebuah versi mencegah proyek baru bergantung pada versi tersebut sementara tetap mengizinkan semua proyek yang sudah ada yang bergantung padanya untuk terus berjalan. Intinya, yank berarti semua proyek dengan _Cargo.lock_ tidak akan rusak, dan file _Cargo.lock_ apa pun yang dihasilkan di masa depan tidak akan menggunakan versi yang di-yank tersebut.

Untuk me-yank sebuah versi crate, di direktori crate yang sebelumnya sudah kamu terbitkan, jalankan `cargo yank` dan sebutkan versi mana yang ingin kamu yank. Sebagai contoh, jika kita sudah menerbitkan crate bernama `guessing_game` versi 1.0.1 dan kita ingin me-yank-nya, maka kita akan menjalankan perintah berikut di direktori proyek untuk `guessing_game`:

<!-- manual-regeneration:
cargo yank carol-test --version 2.1.0
cargo yank carol-test --version 2.1.0 --undo
-->

```console
$ cargo yank --vers 1.0.1
    Updating crates.io index
        Yank guessing_game@1.0.1
```

Dengan menambahkan `--undo` ke perintah tersebut, kamu juga bisa membatalkan yank dan mengizinkan proyek untuk mulai bergantung pada versi tersebut lagi:

```console
$ cargo yank --vers 1.0.1 --undo
    Updating crates.io index
      Unyank guessing_game@1.0.1
```

Yank _tidak_ menghapus kode apa pun. Ia tidak bisa, misalnya, menghapus secret yang tidak sengaja terunggah. Jika itu terjadi, kamu harus segera mereset secret tersebut.

[spdx]: https://spdx.org/licenses/
[semver]: https://semver.org/
