## Instalasi

Langkah pertama adalah menginstal Rust. Kita akan mengunduh Rust melalui `rustup`, sebuah
command line tool untuk mengelola versi Rust dan tools terkait. Kamu memerlukan
koneksi internet untuk mengunduhnya.

> Catatan: Jika kamu lebih memilih untuk tidak menggunakan `rustup` karena suatu alasan, silakan lihat
> [halaman Metode Instalasi Rust Lainnya][otherinstall] untuk opsi lainnya.

Langkah-langkah berikut akan menginstal versi stabil terbaru dari Rust compiler.
Jaminan stabilitas Rust memastikan bahwa semua contoh di buku ini yang
compile akan tetap bisa compile dengan versi Rust yang lebih baru. Output-nya mungkin
sedikit berbeda antar versi karena Rust sering meningkatkan pesan error dan
peringatan. Dengan kata lain, versi stabil Rust yang lebih baru yang kamu instal menggunakan
langkah-langkah ini seharusnya bekerja sesuai harapan dengan isi buku ini.

> ### Notasi Command Line
>
> Di bab ini dan sepanjang buku, kita akan menunjukkan beberapa perintah yang digunakan di
> terminal. Baris yang harus kamu masukkan di terminal semuanya dimulai dengan `$`. Kamu
> tidak perlu mengetik karakter `$`; itu adalah prompt command line yang ditampilkan untuk
> menandakan awal setiap perintah. Baris yang tidak dimulai dengan `$` biasanya
> menunjukkan output dari perintah sebelumnya. Selain itu, contoh khusus PowerShell
> akan menggunakan `>` bukan `$`.

### Menginstal `rustup` di Linux atau macOS

Jika kamu menggunakan Linux atau macOS, buka terminal dan masukkan perintah berikut:

```console
$ curl --proto '=https' --tlsv1.2 https://sh.rustup.rs -sSf | sh
```

Perintah tersebut mengunduh sebuah script dan memulai instalasi tool `rustup`,
yang akan menginstal versi stabil terbaru dari Rust. Kamu mungkin akan diminta
memasukkan password. Jika instalasi berhasil, baris berikut akan muncul:

```text
Rust is installed now. Great!
```

Kamu juga memerlukan sebuah _linker_, yaitu program yang digunakan Rust untuk menggabungkan
output hasil compile menjadi satu file. Kemungkinan besar kamu sudah memilikinya. Jika kamu mendapatkan
error linker, kamu harus menginstal C compiler, yang biasanya sudah termasuk
linker. C compiler juga berguna karena beberapa package Rust yang umum bergantung pada
kode C dan akan memerlukan C compiler.

Di macOS, kamu bisa mendapatkan C compiler dengan menjalankan:

```console
$ xcode-select --install
```

Pengguna Linux umumnya harus menginstal GCC atau Clang, sesuai dengan
dokumentasi distribusinya. Misalnya, jika kamu menggunakan Ubuntu, kamu bisa menginstal
package `build-essential`.

### Menginstal `rustup` di Windows

Di Windows, buka [https://www.rust-lang.org/tools/install][install]<!-- ignore
--> dan ikuti instruksi untuk menginstal Rust. Di beberapa titik dalam
instalasi, kamu akan diminta untuk menginstal Visual Studio. Ini menyediakan
linker dan library native yang diperlukan untuk mengompilasi program. Jika kamu memerlukan bantuan
lebih lanjut untuk langkah ini, lihat
[https://rust-lang.github.io/rustup/installation/windows-msvc.html][msvc]<!--
ignore -->.

Sisa buku ini menggunakan perintah yang bekerja baik di _cmd.exe_ maupun PowerShell.
Jika ada perbedaan spesifik, kita akan menjelaskan mana yang harus digunakan.

### Troubleshooting

Untuk memeriksa apakah Rust sudah terinstal dengan benar, buka shell dan masukkan
baris ini:

```console
$ rustc --version
```

Kamu seharusnya melihat nomor versi, commit hash, dan tanggal commit untuk versi stabil
terbaru yang telah dirilis, dalam format berikut:

```text
rustc x.y.z (abcabcabc yyyy-mm-dd)
```

Jika kamu melihat informasi ini, kamu telah berhasil menginstal Rust! Jika kamu tidak
melihat informasi ini, periksa apakah Rust ada di variabel sistem `%PATH%` kamu sebagai
berikut.

Di Windows CMD, gunakan:

```console
> echo %PATH%
```

Di PowerShell, gunakan:

```powershell
> echo $env:Path
```

Di Linux dan macOS, gunakan:

```console
$ echo $PATH
```

Jika semuanya sudah benar dan Rust masih tidak berfungsi, ada beberapa
tempat kamu bisa mendapatkan bantuan. Cari tahu cara menghubungi Rustacean lainnya (sebuah
julukan lucu yang kita sebut untuk diri kita sendiri) di [halaman komunitas][community].

### Memperbarui dan Menghapus Instalasi

Setelah Rust terinstal melalui `rustup`, memperbarui ke versi yang baru dirilis sangatlah
mudah. Dari shell kamu, jalankan script update berikut:

```console
$ rustup update
```

Untuk menghapus instalasi Rust dan `rustup`, jalankan script uninstall berikut dari
shell kamu:

```console
$ rustup self uninstall
```

<!-- Old headings. Do not remove or links may break. -->
<a id="local-documentation"></a>

### Membaca Dokumentasi Lokal

Instalasi Rust juga menyertakan salinan lokal dari dokumentasi sehingga
kamu bisa membacanya secara offline. Jalankan `rustup doc` untuk membuka dokumentasi lokal
di browser kamu.

Kapan pun sebuah tipe atau function disediakan oleh standard library dan kamu tidak
yakin apa fungsinya atau bagaimana menggunakannya, gunakan dokumentasi application programming interface
(API) untuk mengetahuinya!

<!-- Old headings. Do not remove or links may break. -->
<a id="text-editors-and-integrated-development-environments"></a>

### Menggunakan Text Editor dan IDE

Buku ini tidak membuat asumsi tentang tools apa yang kamu gunakan untuk menulis kode Rust.
Hampir semua text editor bisa menyelesaikan pekerjaan ini! Namun, banyak text editor dan
integrated development environment (IDE) memiliki dukungan bawaan untuk Rust. Kamu
selalu bisa menemukan daftar editor dan IDE yang cukup terbaru di [halaman
tools][tools] di situs web Rust.

### Bekerja Offline dengan Buku Ini

Di beberapa contoh, kita akan menggunakan package Rust di luar standard library. Untuk
mengerjakan contoh-contoh tersebut, kamu perlu memiliki koneksi internet
atau sudah mengunduh dependency tersebut terlebih dahulu. Untuk mengunduh
dependency terlebih dahulu, kamu bisa menjalankan perintah berikut. (Kita akan menjelaskan
apa itu `cargo` dan apa yang dilakukan masing-masing perintah ini secara detail nanti.)

<!-- When updating the version of `rand` used, also update the version of
`rand` used in these files so they all match:

* ch02-00-guessing-game-tutorial.md
* ch07-04-bringing-paths-into-scope-with-the-use-keyword.md
* ch14-03-cargo-workspaces.md
-->

```console
$ cargo new get-dependencies
$ cd get-dependencies
$ cargo add rand@0.10.1 trpl@0.2.0
```

Ini akan menyimpan cache unduhan untuk package-package tersebut sehingga kamu tidak perlu
mengunduhnya lagi nanti. Setelah kamu menjalankan perintah ini, kamu tidak perlu menyimpan folder
`get-dependencies`. Jika kamu sudah menjalankan perintah ini, kamu bisa menggunakan
flag `--offline` dengan semua perintah `cargo` di sisa buku ini untuk menggunakan versi
yang sudah di-cache ini alih-alih mencoba menggunakan jaringan.

[otherinstall]: https://forge.rust-lang.org/infra/other-installation-methods.html
[install]: https://www.rust-lang.org/tools/install
[msvc]: https://rust-lang.github.io/rustup/installation/windows-msvc.html
[community]: https://www.rust-lang.org/community
[tools]: https://www.rust-lang.org/tools
