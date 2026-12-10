<!-- Old headings. Do not remove or links may break. -->

<a id="installing-binaries-from-cratesio-with-cargo-install"></a>

## Memasang Binary dengan `cargo install`

Perintah `cargo install` memungkinkan kamu memasang dan menggunakan binary crate
secara lokal. Ini bukan dimaksudkan untuk menggantikan package sistem; ini
dimaksudkan sebagai cara praktis bagi developer Rust untuk memasang tool yang
dibagikan orang lain di [crates.io](https://crates.io/)<!-- ignore -->. Perlu
dicatat bahwa kamu hanya bisa memasang package yang punya binary target.
Sebuah _binary target_ adalah program yang bisa dijalankan yang dibuat jika
crate tersebut punya file _src/main.rs_ atau file lain yang ditentukan sebagai
binary, berbeda dengan library target yang tidak bisa dijalankan sendiri tapi
cocok untuk disertakan di dalam program lain. Biasanya, crate punya informasi
di file README tentang apakah sebuah crate itu library, punya binary target,
atau keduanya.

Semua binary yang dipasang dengan `cargo install` disimpan di folder _bin_ pada
installation root. Jika kamu memasang Rust menggunakan _rustup.rs_ dan tidak
punya konfigurasi kustom, direktori ini adalah *$HOME/.cargo/bin*. Pastikan
direktori ini ada di `$PATH` kamu supaya bisa menjalankan program yang sudah
kamu pasang dengan `cargo install`.

Sebagai contoh, di Bab 12 kita sempat menyebutkan bahwa ada implementasi Rust
dari tool `grep` bernama `ripgrep` untuk mencari file. Untuk memasang
`ripgrep`, kita bisa menjalankan perintah berikut:

<!-- manual-regeneration
cargo install something you don't have, copy relevant output below
-->

```console
$ cargo install ripgrep
    Updating crates.io index
  Downloaded ripgrep v14.1.1
  Downloaded 1 crate (213.6 KB) in 0.40s
  Installing ripgrep v14.1.1
--snip--
   Compiling grep v0.3.2
    Finished `release` profile [optimized + debuginfo] target(s) in 6.73s
  Installing ~/.cargo/bin/rg
   Installed package `ripgrep v14.1.1` (executable `rg`)
```

Baris kedua dari terakhir pada output menunjukkan lokasi dan nama binary yang
dipasang, yang dalam kasus `ripgrep` adalah `rg`. Selama direktori pemasangan
ada di `$PATH` kamu, seperti yang disebutkan sebelumnya, kamu bisa menjalankan
`rg --help` dan mulai menggunakan tool pencarian file yang lebih cepat dan
lebih Rusty!
