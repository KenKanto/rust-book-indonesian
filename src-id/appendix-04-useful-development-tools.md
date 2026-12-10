## Lampiran D: Alat Pengembangan yang Berguna

Di lampiran ini, kita akan membahas beberapa alat pengembangan berguna yang disediakan oleh proyek Rust. Kita akan melihat formatting otomatis, cara cepat untuk menerapkan perbaikan warning, sebuah linter, dan integrasi dengan IDE.

### Formatting Otomatis dengan `rustfmt`

Alat `rustfmt` memformat ulang kode kamu sesuai dengan gaya kode komunitas. Banyak proyek kolaboratif menggunakan `rustfmt` untuk mencegah perdebatan tentang gaya mana yang harus dipakai saat menulis Rust: Semua orang memformat kode mereka menggunakan alat ini.

Instalasi Rust menyertakan `rustfmt` secara default, jadi kamu seharusnya sudah memiliki program `rustfmt` dan `cargo-fmt` di sistem kamu. Kedua perintah ini serupa dengan `rustc` dan `cargo` karena `rustfmt` memungkinkan kontrol yang lebih detail dan `cargo-fmt` memahami konvensi sebuah proyek yang menggunakan Cargo. Untuk memformat proyek Cargo apa pun, masukkan perintah berikut:

```console
$ cargo fmt
```

Menjalankan perintah ini akan memformat ulang semua kode Rust di crate saat ini. Ini seharusnya hanya mengubah gaya kode, bukan semantik kode. Untuk informasi lebih lanjut tentang `rustfmt`, lihat [dokumentasinya][rustfmt].

### Perbaiki Kode Kamu dengan `rustfix`

Alat `rustfix` disertakan dalam instalasi Rust dan dapat secara otomatis memperbaiki warning compiler yang memiliki cara jelas untuk memperbaiki masalahnya yang kemungkinan besar memang yang kamu inginkan. Kamu mungkin pernah melihat warning compiler sebelumnya. Sebagai contoh, perhatikan kode ini:

<span class="filename">Filename: src/main.rs</span>

```rust
fn main() {
    let mut x = 42;
    println!("{x}");
}
```

Di sini, kita mendefinisikan variable `x` sebagai mutable, tetapi kita tidak pernah benar-benar mengubahnya. Rust memperingatkan kita tentang hal itu:

```console
$ cargo build
   Compiling myprogram v0.1.0 (file:///projects/myprogram)
warning: variable does not need to be mutable
 --> src/main.rs:2:9
  |
2 |     let mut x = 0;
  |         ----^
  |         |
  |         help: remove this `mut`
  |
  = note: `#[warn(unused_mut)]` on by default
```

Warning tersebut menyarankan agar kita menghapus keyword `mut`. Kita dapat secara otomatis menerapkan saran itu menggunakan alat `rustfix` dengan menjalankan perintah `cargo fix`:

```console
$ cargo fix
    Checking myprogram v0.1.0 (file:///projects/myprogram)
      Fixing src/main.rs (1 fix)
    Finished dev [unoptimized + debuginfo] target(s) in 0.59s
```

Ketika kita melihat _src/main.rs_ lagi, kita akan melihat bahwa `cargo fix` telah mengubah kodenya:

<span class="filename">Filename: src/main.rs</span>

```rust
fn main() {
    let x = 42;
    println!("{x}");
}
```

Variable `x` sekarang immutable, dan warning-nya tidak muncul lagi.

Kamu juga dapat menggunakan perintah `cargo fix` untuk memindahkan kode kamu antara edition Rust yang berbeda. Edition dibahas di [Lampiran E][editions]<!--
ignore -->.

### Lebih Banyak Lint dengan Clippy

Alat Clippy adalah kumpulan lint untuk menganalisis kode kamu sehingga kamu dapat menangkap kesalahan umum dan meningkatkan kode Rust kamu. Clippy disertakan dalam instalasi Rust standar.

Untuk menjalankan lint Clippy pada proyek Cargo apa pun, masukkan perintah berikut:

```console
$ cargo clippy
```

Sebagai contoh, katakanlah kamu menulis program yang menggunakan aproksimasi sebuah konstanta matematika, seperti pi, seperti yang dilakukan program ini:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = 3.1415;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Menjalankan `cargo clippy` pada proyek ini menghasilkan error berikut:

```text
error: approximate value of `f{32, 64}::consts::PI` found
 --> src/main.rs:2:13
  |
2 |     let x = 3.1415;
  |             ^^^^^^
  |
  = note: `#[deny(clippy::approx_constant)]` on by default
  = help: consider using the constant directly
  = help: for further information visit https://rust-lang.github.io/rust-clippy/master/index.html#approx_constant
```

Error ini memberi tahu kamu bahwa Rust sudah memiliki konstanta `PI` yang lebih presisi yang telah didefinisikan, dan bahwa program kamu akan lebih benar jika kamu menggunakan konstanta tersebut. Kamu kemudian akan mengubah kode kamu untuk menggunakan konstanta `PI`.

Kode berikut tidak menghasilkan error atau warning apa pun dari Clippy:

<Listing file-name="src/main.rs">

```rust
fn main() {
    let x = std::f64::consts::PI;
    let r = 8.0;
    println!("the area of the circle is {}", x * r * r);
}
```

</Listing>

Untuk informasi lebih lanjut tentang Clippy, lihat [dokumentasinya][clippy].

### Integrasi IDE Menggunakan `rust-analyzer`

Untuk membantu integrasi IDE, komunitas Rust merekomendasikan penggunaan [`rust-analyzer`][rust-analyzer]<!-- ignore -->. Alat ini adalah sekumpulan utilitas yang berpusat pada compiler yang berbicara dalam [Language Server Protocol][lsp]<!--
ignore -->, yang merupakan spesifikasi bagi IDE dan bahasa pemrograman untuk saling berkomunikasi. Berbagai klien dapat menggunakan `rust-analyzer`, seperti [plug-in Rust analyzer untuk Visual Studio Code][vscode].

Kunjungi [halaman utama][rust-analyzer]<!-- ignore --> proyek `rust-analyzer` untuk instruksi instalasi, lalu pasang dukungan language server di IDE kamu masing-masing. IDE kamu akan mendapatkan kemampuan seperti autocompletion, jump to definition, dan inline error.

[rustfmt]: https://github.com/rust-lang/rustfmt
[editions]: appendix-05-editions.md
[clippy]: https://github.com/rust-lang/rust-clippy
[rust-analyzer]: https://rust-analyzer.github.io
[lsp]: http://langserver.org/
[vscode]: https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer
