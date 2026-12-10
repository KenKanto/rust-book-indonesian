## Menyesuaikan Build dengan Release Profile

Di Rust, _release profile_ adalah profile yang sudah ditentukan sebelumnya dan bisa disesuaikan, dengan konfigurasi berbeda yang memungkinkan seorang programmer punya kontrol lebih terhadap berbagai opsi untuk meng-compile kode. Setiap profile dikonfigurasi secara independen satu sama lain.

Cargo punya dua profile utama: profile `dev` yang dipakai Cargo saat kamu menjalankan `cargo build`, dan profile `release` yang dipakai Cargo saat kamu menjalankan `cargo build --release`. Profile `dev` didefinisikan dengan default yang bagus untuk pengembangan, dan profile `release` punya default yang bagus untuk build rilis.

Nama-nama profile ini mungkin sudah tidak asing lagi dari output build kamu:

<!-- manual-regeneration
anywhere, run:
cargo build
cargo build --release
and ensure output below is accurate
-->

```console
$ cargo build
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.00s
$ cargo build --release
    Finished `release` profile [optimized] target(s) in 0.32s
```

`dev` dan `release` adalah profile berbeda yang dipakai oleh compiler.

Cargo punya pengaturan default untuk setiap profile yang berlaku saat kamu belum secara eksplisit menambahkan bagian `[profile.*]` apa pun di file _Cargo.toml_ proyek. Dengan menambahkan bagian `[profile.*]` untuk profile mana pun yang ingin kamu sesuaikan, kamu menimpa subset mana pun dari pengaturan default. Sebagai contoh, berikut adalah nilai default untuk pengaturan `opt-level` bagi profile `dev` dan `release`:

<span class="filename">Filename: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 0

[profile.release]
opt-level = 3
```

Pengaturan `opt-level` mengontrol jumlah optimasi yang akan diterapkan Rust ke kode kamu, dengan rentang 0 sampai 3. Menerapkan lebih banyak optimasi memperpanjang waktu compile, jadi kalau kamu sedang dalam tahap pengembangan dan sering meng-compile kode, kamu ingin optimasi lebih sedikit agar compile lebih cepat walaupun kode hasilnya berjalan lebih lambat. Karena itu, default `opt-level` untuk `dev` adalah `0`. Saat kamu siap merilis kode, sebaiknya habiskan lebih banyak waktu untuk meng-compile. Kamu hanya akan meng-compile dalam mode release sekali, tapi kamu akan menjalankan program hasil compile berkali-kali, jadi mode release menukar waktu compile yang lebih lama dengan kode yang berjalan lebih cepat. Itulah sebabnya default `opt-level` untuk profile `release` adalah `3`.

Kamu bisa menimpa pengaturan default dengan menambahkan nilai berbeda untuknya di _Cargo.toml_. Sebagai contoh, kalau kita ingin memakai level optimasi 1 di profile pengembangan, kita bisa menambahkan dua baris ini ke file _Cargo.toml_ proyek kita:

<span class="filename">Filename: Cargo.toml</span>

```toml
[profile.dev]
opt-level = 1
```

Kode ini menimpa pengaturan default `0`. Sekarang saat kita menjalankan `cargo build`, Cargo akan memakai default untuk profile `dev` ditambah kustomisasi kita pada `opt-level`. Karena kita mengatur `opt-level` ke `1`, Cargo akan menerapkan lebih banyak optimasi daripada default, tapi tidak sebanyak pada build release.

Untuk daftar lengkap opsi konfigurasi dan default untuk setiap profile, lihat [dokumentasi Cargo](https://doc.rust-lang.org/cargo/reference/profiles.html).
