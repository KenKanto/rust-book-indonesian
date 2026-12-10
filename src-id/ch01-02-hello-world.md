## Hello, World!

Sekarang setelah kamu menginstal Rust, saatnya menulis program Rust pertamamu. Sudah menjadi tradisi ketika mempelajari bahasa baru untuk menulis program kecil yang mencetak teks `Hello, world!` ke layar, jadi kita akan melakukan hal yang sama di sini!

> Catatan: Buku ini mengasumsikan kamu sudah cukup familiar dengan command line. Rust tidak memberikan tuntutan khusus tentang editor, tooling, atau lokasi kode kamu, jadi jika kamu lebih suka menggunakan IDE daripada command line, silakan gunakan IDE favoritmu. Banyak IDE sekarang memiliki dukungan Rust sampai tingkat tertentu; periksa dokumentasi IDE untuk detailnya. Tim Rust telah berfokus pada penyediaan dukungan IDE yang hebat melalui `rust-analyzer`. Lihat [Appendix D][devtools]<!-- ignore -->
> untuk detail lebih lanjut.

<!-- Old headings. Do not remove or links may break. -->
<a id="creating-a-project-directory"></a>

### Menyiapkan Direktori Proyek

Kamu akan mulai dengan membuat direktori untuk menyimpan kode Rust kamu. Bagi Rust tidak masalah di mana kode kamu berada, tetapi untuk latihan dan proyek di buku ini, kami menyarankan membuat direktori _projects_ di direktori home kamu dan menyimpan semua proyek kamu di sana.

Buka terminal dan masukkan perintah berikut untuk membuat direktori _projects_ dan direktori untuk proyek "Hello, world!" di dalam direktori _projects_.

Untuk Linux, macOS, dan PowerShell di Windows, masukkan ini:

```console
$ mkdir ~/projects
$ cd ~/projects
$ mkdir hello_world
$ cd hello_world
```

Untuk Windows CMD, masukkan ini:

```cmd
> mkdir "%USERPROFILE%\projects"
> cd /d "%USERPROFILE%\projects"
> mkdir hello_world
> cd hello_world
```

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-and-running-a-rust-program"></a>

### Dasar-Dasar Program Rust

Selanjutnya, buat file source baru dan beri nama _main.rs_. File Rust selalu berakhiran ekstensi _.rs_. Jika kamu menggunakan lebih dari satu kata dalam nama file, konvensinya adalah menggunakan underscore untuk memisahkannya. Misalnya, gunakan _hello_world.rs_ daripada _helloworld.rs_.

Sekarang buka file _main.rs_ yang baru saja kamu buat dan masukkan kode pada Listing 1-1.

<Listing number="1-1" file-name="main.rs" caption="A program that prints `Hello, world!`">

```rust
fn main() {
    println!("Hello, world!");
}
```

</Listing>

Simpan file dan kembali ke jendela terminal kamu di direktori _~/projects/hello_world_. Di Linux atau macOS, masukkan perintah berikut untuk meng-compile dan menjalankan file:

```console
$ rustc main.rs
$ ./main
Hello, world!
```

Di Windows, masukkan perintah `.\main` alih-alih `./main`:

```powershell
> rustc main.rs
> .\main
Hello, world!
```

Terlepas dari sistem operasi kamu, string `Hello, world!` seharusnya tercetak ke terminal. Jika kamu tidak melihat output ini, lihat kembali bagian ["Troubleshooting"][troubleshooting]<!-- ignore --> di bagian Instalasi untuk cara mendapatkan bantuan.

Jika `Hello, world!` tercetak, selamat! Kamu secara resmi telah menulis program Rust. Itu membuatmu menjadi programmer Rust—selamat datang!

<!-- Old headings. Do not remove or links may break. -->

<a id="anatomy-of-a-rust-program"></a>

### Anatomi Program Rust

Mari kita tinjau program "Hello, world!" ini secara detail. Berikut bagian pertama dari teka-teki ini:

```rust
fn main() {

}
```

Baris-baris ini mendefinisikan sebuah function bernama `main`. Function `main` istimewa: Ia selalu menjadi kode pertama yang berjalan di setiap program Rust yang dapat dieksekusi. Di sini, baris pertama mendeklarasikan sebuah function bernama `main` yang tidak memiliki parameter dan tidak mengembalikan apa pun. Jika ada parameter, mereka akan berada di dalam tanda kurung (`()`).

Body function dibungkus dalam `{}`. Rust mewajibkan kurung kurawal di sekitar semua body function. Gaya yang baik adalah menempatkan kurung kurawal pembuka pada baris yang sama dengan deklarasi function, dengan menambahkan satu spasi di antaranya.

> Catatan: Jika kamu ingin mengikuti gaya standar di seluruh proyek Rust, kamu dapat menggunakan alat formatter otomatis bernama `rustfmt` untuk memformat kode kamu dalam gaya tertentu (lebih lanjut tentang `rustfmt` di
> [Appendix D][devtools]<!-- ignore -->). Tim Rust telah menyertakan alat ini dalam distribusi standar Rust, seperti halnya `rustc`, jadi seharusnya sudah terinstal di komputer kamu!

Body function `main` berisi kode berikut:

```rust
println!("Hello, world!");
```

Baris ini melakukan semua pekerjaan dalam program kecil ini: Ia mencetak teks ke layar. Ada tiga detail penting yang perlu diperhatikan di sini.

Pertama, `println!` memanggil sebuah macro Rust. Jika ia memanggil function, ia akan ditulis sebagai `println` (tanpa `!`). Macro Rust adalah cara untuk menulis kode yang menghasilkan kode untuk memperluas sintaks Rust, dan kita akan membahasnya lebih detail di [Bab 20][ch20-macros]<!-- ignore -->. Untuk sekarang, kamu hanya perlu tahu bahwa penggunaan `!` berarti kamu memanggil sebuah macro alih-alih function biasa dan bahwa macro tidak selalu mengikuti aturan yang sama dengan function.

Kedua, kamu melihat string `"Hello, world!"`. Kita meneruskan string ini sebagai argumen ke `println!`, dan string tersebut dicetak ke layar.

Ketiga, kita mengakhiri baris dengan titik koma (`;`), yang menunjukkan bahwa expression ini selesai, dan expression berikutnya siap dimulai. Sebagian besar baris kode Rust diakhiri dengan titik koma.

<!-- Old headings. Do not remove or links may break. -->
<a id="compiling-and-running-are-separate-steps"></a>

### Kompilasi dan Eksekusi

Kamu baru saja menjalankan program yang baru dibuat, jadi mari kita periksa setiap langkah dalam prosesnya.

Sebelum menjalankan program Rust, kamu harus meng-compile-nya menggunakan compiler Rust dengan memasukkan perintah `rustc` dan meneruskan nama file source kamu, seperti ini:

```console
$ rustc main.rs
```

Jika kamu memiliki latar belakang C atau C++, kamu akan menyadari bahwa ini mirip dengan `gcc` atau `clang`. Setelah berhasil di-compile, Rust menghasilkan sebuah binary executable.

Di Linux, macOS, dan PowerShell di Windows, kamu dapat melihat executable tersebut dengan memasukkan perintah `ls` di shell kamu:

```console
$ ls
main  main.rs
```

Di Linux dan macOS, kamu akan melihat dua file. Dengan PowerShell di Windows, kamu akan melihat tiga file yang sama seperti yang akan kamu lihat menggunakan CMD. Dengan CMD di Windows, kamu akan memasukkan perintah berikut:

```cmd
> dir /B %= the /B option says to only show the file names =%
main.exe
main.pdb
main.rs
```

Ini menunjukkan file kode sumber dengan ekstensi _.rs_, file executable (_main.exe_ di Windows, tetapi _main_ di semua platform lain), dan, saat menggunakan Windows, sebuah file yang berisi informasi debugging dengan ekstensi _.pdb_. Dari sini, kamu menjalankan file _main_ atau _main.exe_, seperti ini:

```console
$ ./main # or .\main on Windows
```

Jika _main.rs_ kamu adalah program "Hello, world!" kamu, baris ini mencetak `Hello, world!` ke terminal kamu.

Jika kamu lebih familiar dengan bahasa dinamis, seperti Ruby, Python, atau JavaScript, kamu mungkin tidak terbiasa meng-compile dan menjalankan program sebagai langkah terpisah. Rust adalah bahasa yang di-_ahead-of-time compiled_, artinya kamu dapat meng-compile sebuah program dan memberikan executable-nya kepada orang lain, dan mereka dapat menjalankannya bahkan tanpa memiliki Rust terinstal. Jika kamu memberikan seseorang file _.rb_, _.py_, atau _.js_, mereka perlu memiliki implementasi Ruby, Python, atau JavaScript terinstal (masing-masing). Tetapi dalam bahasa-bahasa tersebut, kamu hanya perlu satu perintah untuk meng-compile dan menjalankan program kamu. Semuanya adalah trade-off dalam desain bahasa.

Hanya meng-compile dengan `rustc` sudah cukup untuk program sederhana, tetapi seiring proyek kamu berkembang, kamu akan ingin mengelola semua opsi dan memudahkan berbagi kode kamu. Selanjutnya, kita akan memperkenalkan kamu pada alat Cargo, yang akan membantu kamu menulis program Rust di dunia nyata.

[troubleshooting]: ch01-01-installation.html#troubleshooting
[devtools]: appendix-04-useful-development-tools.html
[ch20-macros]: ch20-05-macros.html
