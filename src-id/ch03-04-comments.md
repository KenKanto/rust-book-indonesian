## Komentar

Semua programmer berusaha membuat kode mereka mudah dipahami, tapi kadang
penjelasan tambahan memang diperlukan. Dalam kasus seperti ini, programmer
meninggalkan _komentar_ di source code mereka yang akan diabaikan oleh
compiler tapi bisa berguna bagi orang yang membaca source code tersebut.

Berikut contoh komentar sederhana:

```rust
// hello, world
```

Di Rust, gaya komentar yang idiomatis dimulai dengan dua garis miring, dan
komentar berlanjut sampai akhir baris. Untuk komentar yang lebih dari satu
baris, kamu perlu menyertakan `//` di setiap baris, seperti ini:

```rust
// So we're doing something complicated here, long enough that we need
// multiple lines of comments to do it! Whew! Hopefully, this comment will
// explain what's going on.
```

Komentar juga bisa diletakkan di akhir baris yang berisi kode:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-24-comments-end-of-line/src/main.rs}}
```

Tapi kamu akan lebih sering melihatnya digunakan dalam format ini, dengan
komentar di baris terpisah di atas kode yang dianotasinya:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-25-comments-above-line/src/main.rs}}
```

Rust juga punya jenis komentar lain, yaitu documentation comment, yang akan
kita bahas di bagian [“Publishing a Crate to Crates.io”][publishing]<!-- ignore -->
di Bab 14.

[publishing]: ch14-02-publishing-to-crates-io.html
