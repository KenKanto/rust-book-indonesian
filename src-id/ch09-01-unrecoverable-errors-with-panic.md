## Unrecoverable Errors with `panic!`

Kadang-kadang hal buruk terjadi di kode kita, dan tidak ada yang bisa kita lakukan tentang itu. Dalam kasus ini, Rust punya macro `panic!`. Ada dua cara untuk menyebabkan panic dalam praktik: dengan melakukan tindakan yang membuat kode kita panic (seperti mengakses array melewati batas akhirnya) atau dengan memanggil macro `panic!` secara eksplisit. Dalam kedua kasus, kita menyebabkan panic di program kita. Secara default, panic ini akan mencetak pesan kegagalan, melakukan unwind, membersihkan stack, dan berhenti. Lewat environment variable, kita juga bisa membuat Rust menampilkan call stack saat panic terjadi supaya lebih mudah melacak sumber panic-nya.

> ### Unwinding the Stack or Aborting in Response to a Panic
>
> Secara default, saat panic terjadi, program mulai _unwinding_, yang berarti Rust berjalan mundur ke atas stack dan membersihkan data dari setiap function yang ditemuinya. Namun, berjalan mundur dan membersihkan itu banyak kerjaannya. Karena itu Rust memungkinkan kita memilih alternatif untuk langsung _aborting_, yang mengakhiri program tanpa membersihkan apa pun.
>
> Memori yang tadinya dipakai program kemudian perlu dibersihkan oleh operating system. Kalau di proyek kita perlu membuat binary yang dihasilkan sekecil mungkin, kita bisa beralih dari unwinding ke aborting saat panic dengan menambahkan `panic = 'abort'` ke bagian `[profile]` yang sesuai di file _Cargo.toml_ kita. Misalnya, kalau kita ingin abort saat panic di release mode, tambahkan ini:
>
> ```toml
> [profile.release]
> panic = 'abort'
> ```

Mari kita coba memanggil `panic!` di program sederhana:

<Listing file-name="src/main.rs">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-01-panic/src/main.rs}}
```

</Listing>

Saat kita menjalankan programnya, kita akan melihat sesuatu seperti ini:

```console
{{#include ../listings/ch09-error-handling/no-listing-01-panic/output.txt}}
```

Pemanggilan `panic!` menyebabkan pesan error yang ada di dua baris terakhir. Baris pertama menunjukkan pesan panic kita dan tempat di source code kita di mana panic terjadi: _src/main.rs:2:5_ menunjukkan bahwa itu baris kedua, karakter kelima dari file _src/main.rs_ kita.

Dalam kasus ini, baris yang ditunjukkan adalah bagian dari kode kita, dan kalau kita pergi ke baris itu, kita akan melihat pemanggilan macro `panic!`. Dalam kasus lain, pemanggilan `panic!` mungkin ada di kode yang dipanggil oleh kode kita, dan nama file serta nomor baris yang dilaporkan oleh pesan error adalah kode orang lain di mana macro `panic!` dipanggil, bukan baris kode kita yang akhirnya memicu pemanggilan `panic!` tersebut.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-a-panic-backtrace"></a>

Kita bisa menggunakan backtrace dari function-function asal pemanggilan `panic!` untuk mencari tahu bagian mana dari kode kita yang menyebabkan masalah. Untuk memahami cara menggunakan backtrace `panic!`, mari kita lihat contoh lain dan lihat bagaimana jadinya ketika pemanggilan `panic!` berasal dari library karena bug di kode kita, bukan dari kode kita yang memanggil macro-nya secara langsung. Listing 9-1 berisi kode yang mencoba mengakses indeks di sebuah vector melewati rentang indeks yang valid.

<Listing number="9-1" file-name="src/main.rs" caption="Attempting to access an element beyond the end of a vector, which will cause a call to `panic!`">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-01/src/main.rs}}
```

</Listing>

Di sini, kita mencoba mengakses elemen ke-100 dari vector kita (yang ada di indeks 99 karena indexing dimulai dari nol), tapi vector-nya hanya punya tiga elemen. Dalam situasi ini, Rust akan panic. Penggunaan `[]` seharusnya mengembalikan sebuah elemen, tapi kalau kita memberikan indeks yang tidak valid, tidak ada elemen yang bisa dikembalikan Rust di sini yang benar.

Di C, mencoba membaca melewati akhir sebuah struktur data adalah undefined behavior. Kita mungkin mendapatkan apa pun yang ada di lokasi memori yang seharusnya berkorespondensi dengan elemen itu di struktur data tersebut, walaupun memori itu bukan milik struktur tersebut. Ini disebut _buffer overread_ dan bisa menyebabkan kerentanan keamanan kalau penyerang bisa memanipulasi indeks sedemikian rupa untuk membaca data yang seharusnya tidak boleh mereka akses yang tersimpan setelah struktur data tersebut.

Untuk melindungi program kita dari kerentanan semacam ini, kalau kita mencoba membaca elemen di indeks yang tidak ada, Rust akan menghentikan eksekusi dan menolak melanjutkan. Mari kita coba dan lihat:

```console
{{#include ../listings/ch09-error-handling/listing-09-01/output.txt}}
```

Error ini menunjuk ke baris 4 dari _main.rs_ kita di mana kita mencoba mengakses indeks 99 dari vector di `v`.

Baris `note:` memberi tahu kita bahwa kita bisa mengatur environment variable `RUST_BACKTRACE` untuk mendapatkan backtrace dari apa yang sebenarnya terjadi hingga menyebabkan error tersebut. Sebuah _backtrace_ adalah daftar semua function yang telah dipanggil untuk sampai ke titik ini. Backtrace di Rust bekerja seperti di bahasa lain: kunci untuk membaca backtrace adalah mulai dari atas dan baca sampai kita melihat file yang kita tulis. Itulah titik di mana masalahnya berasal. Baris-baris di atas titik itu adalah kode yang dipanggil oleh kode kita; baris-baris di bawahnya adalah kode yang memanggil kode kita. Baris-baris sebelum dan sesudah ini mungkin mencakup kode inti Rust, kode standard library, atau crate yang kita gunakan. Mari kita coba mendapatkan backtrace dengan mengatur environment variable `RUST_BACKTRACE` ke nilai apa pun selain `0`. Listing 9-2 menunjukkan output yang mirip dengan apa yang akan kita lihat.

<!-- manual-regeneration
cd listings/ch09-error-handling/listing-09-01
RUST_BACKTRACE=1 cargo run
copy the backtrace output below
check the backtrace number mentioned in the text below the listing
-->

<Listing number="9-2" caption="The backtrace generated by a call to `panic!` displayed when the environment variable `RUST_BACKTRACE` is set">

```console
$ RUST_BACKTRACE=1 cargo run
thread 'main' panicked at src/main.rs:4:6:
index out of bounds: the len is 3 but the index is 99
stack backtrace:
   0: rust_begin_unwind
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/std/src/panicking.rs:692:5
   1: core::panicking::panic_fmt
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:75:14
   2: core::panicking::panic_bounds_check
             at /rustc/4d91de4e48198da2e33413efdcd9cd2cc0c46688/library/core/src/panicking.rs:273:5
   3: <usize as core::slice::index::SliceIndex<[T]>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:274:10
   4: core::slice::index::<impl core::ops::index::Index<I> for [T]>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/slice/index.rs:16:9
   5: <alloc::vec::Vec<T,A> as core::ops::index::Index<I>>::index
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/alloc/src/vec/mod.rs:3361:9
   6: panic::main
             at ./src/main.rs:4:6
   7: core::ops::function::FnOnce::call_once
             at file:///home/.rustup/toolchains/1.85/lib/rustlib/src/rust/library/core/src/ops/function.rs:250:5
note: Some details are omitted, run with `RUST_BACKTRACE=full` for a verbose backtrace.
```

</Listing>

Itu output yang banyak sekali! Output persisnya yang kita lihat mungkin berbeda tergantung operating system dan versi Rust kita. Untuk mendapatkan backtrace dengan informasi ini, debug symbol harus diaktifkan. Debug symbol diaktifkan secara default saat menggunakan `cargo build` atau `cargo run` tanpa flag `--release`, seperti yang kita lakukan di sini.

Dalam output di Listing 9-2, baris 6 dari backtrace menunjuk ke baris di proyek kita yang menyebabkan masalah: baris 4 dari _src/main.rs_. Kalau kita tidak ingin program kita panic, kita harus memulai penyelidikan di lokasi yang ditunjuk oleh baris pertama yang menyebutkan file yang kita tulis. Di Listing 9-1, di mana kita sengaja menulis kode yang akan panic, cara memperbaiki panic-nya adalah dengan tidak meminta elemen melewati rentang indeks vector. Saat kode kita panic di masa depan, kita perlu mencari tahu tindakan apa yang dilakukan kode dengan nilai apa yang menyebabkan panic dan apa yang seharusnya dilakukan kode tersebut sebagai gantinya.

Kita akan kembali ke `panic!` dan kapan kita harus dan tidak harus menggunakan `panic!` untuk menangani kondisi error di bagian [“To `panic!` or Not to `panic!`”][to-panic-or-not-to-panic]<!-- ignore --> nanti di bab ini. Selanjutnya, kita akan melihat cara pulih dari error menggunakan `Result`.

[to-panic-or-not-to-panic]: ch09-03-to-panic-or-not-to-panic.html#to-panic-or-not-to-panic
