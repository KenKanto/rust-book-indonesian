## Meningkatkan Proyek I/O Kita

Dengan pengetahuan baru tentang iterator ini, kita bisa meningkatkan proyek I/O di Bab 12 dengan menggunakan iterator untuk membuat bagian-bagian kode lebih jelas dan ringkas. Mari kita lihat bagaimana iterator bisa meningkatkan implementasi kita pada fungsi `Config::build` dan fungsi `search`.

### Menghapus `clone` Menggunakan Iterator

Di Listing 12-6, kita menambahkan kode yang mengambil slice berisi nilai `String` dan membuat instance struct `Config` dengan mengindeks ke dalam slice dan meng-clone nilainya, sehingga struct `Config` bisa memiliki nilai-nilai tersebut. Di Listing 13-17, kita telah mereproduksi implementasi fungsi `Config::build` seperti yang ada di Listing 12-23.

<Listing number="13-17" file-name="src/main.rs" caption="Reproduksi fungsi `Config::build` dari Listing 12-23">

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-23-reproduced/src/main.rs:ch13}}
```

</Listing>

Saat itu, kita bilang jangan khawatir soal pemanggilan `clone` yang tidak efisien karena kita akan menghapusnya nanti. Nah, sekarang saatnya!

Kita butuh `clone` di sini karena kita punya slice dengan elemen `String` di parameter `args`, tapi fungsi `build` tidak memiliki `args`. Untuk mengembalikan ownership dari instance `Config`, kita harus meng-clone nilai dari field `query` dan `file_path` milik `Config` supaya instance `Config` bisa memiliki nilai-nilainya.

Dengan pengetahuan baru kita tentang iterator, kita bisa mengubah fungsi `build` agar mengambil ownership dari sebuah iterator sebagai argumennya, bukan meminjam slice. Kita akan menggunakan fungsionalitas iterator alih-alih kode yang mengecek panjang slice dan mengindeks ke lokasi tertentu. Ini akan memperjelas apa yang dilakukan fungsi `Config::build` karena iterator akan mengakses nilai-nilainya.

Setelah `Config::build` mengambil ownership dari iterator dan berhenti menggunakan operasi pengindeksan yang meminjam, kita bisa memindahkan nilai `String` dari iterator ke `Config` alih-alih memanggil `clone` dan membuat alokasi baru.

#### Menggunakan Iterator yang Dikembalikan Secara Langsung

Buka file _src/main.rs_ proyek I/O kamu, yang seharusnya terlihat seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-12-24-reproduced/src/main.rs:ch13}}
```

Pertama, kita akan mengubah bagian awal fungsi `main` yang kita punya di Listing 12-24 menjadi kode di Listing 13-18, yang kali ini menggunakan iterator. Ini belum akan compile sampai kita juga memperbarui `Config::build`.

<Listing number="13-18" file-name="src/main.rs" caption="Meneruskan return value dari `env::args` ke `Config::build`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-18/src/main.rs:here}}
```

</Listing>

Fungsi `env::args` mengembalikan sebuah iterator! Alih-alih mengumpulkan nilai-nilai iterator ke dalam vector lalu meneruskan slice ke `Config::build`, sekarang kita meneruskan ownership dari iterator yang dikembalikan oleh `env::args` langsung ke `Config::build`.

Selanjutnya, kita perlu memperbarui definisi `Config::build`. Mari kita ubah signature `Config::build` agar terlihat seperti Listing 13-19. Ini masih belum akan compile, karena kita perlu memperbarui body fungsinya.

<Listing number="13-19" file-name="src/main.rs" caption="Memperbarui signature `Config::build` agar menerima iterator">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-19/src/main.rs:here}}
```

</Listing>

Dokumentasi standard library untuk fungsi `env::args` menunjukkan bahwa tipe iterator yang dikembalikannya adalah `std::env::Args`, dan tipe tersebut mengimplementasikan trait `Iterator` serta mengembalikan nilai `String`.

Kita telah memperbarui signature fungsi `Config::build` sehingga parameter `args` memiliki tipe generic dengan trait bound `impl Iterator<Item = String>` alih-alih `&[String]`. Penggunaan sintaks `impl Trait` yang kita bahas di bagian [“Using Traits as Parameters”][impl-trait]<!-- ignore --> di Bab 10 ini berarti `args` bisa berupa tipe apa pun yang mengimplementasikan trait `Iterator` dan mengembalikan item `String`.

Karena kita mengambil ownership dari `args` dan kita akan memutasi `args` dengan mengiterasinya, kita bisa menambahkan keyword `mut` ke dalam spesifikasi parameter `args` agar menjadi mutable.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-iterator-trait-methods-instead-of-indexing"></a>

#### Menggunakan Method dari Trait `Iterator`

Selanjutnya, kita akan memperbaiki body `Config::build`. Karena `args` mengimplementasikan trait `Iterator`, kita tahu kita bisa memanggil method `next` padanya! Listing 13-20 memperbarui kode dari Listing 12-23 agar menggunakan method `next`.

<Listing number="13-20" file-name="src/main.rs" caption="Mengubah body `Config::build` agar menggunakan method iterator">

```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-20/src/main.rs:here}}
```

</Listing>

Ingat bahwa nilai pertama dalam return value `env::args` adalah nama program. Kita ingin mengabaikannya dan mengambil nilai berikutnya, jadi pertama kita memanggil `next` dan tidak melakukan apa pun dengan return value-nya. Lalu, kita memanggil `next` untuk mendapatkan nilai yang ingin kita masukkan ke field `query` milik `Config`. Jika `next` mengembalikan `Some`, kita gunakan `match` untuk mengekstrak nilainya. Jika mengembalikan `None`, artinya argumen yang diberikan tidak cukup, dan kita return lebih awal dengan nilai `Err`. Kita melakukan hal yang sama untuk nilai `file_path`.

<!-- Old headings. Do not remove or links may break. -->

<a id="making-code-clearer-with-iterator-adapters"></a>

### Memperjelas Kode dengan Iterator Adapter

Kita juga bisa memanfaatkan iterator di fungsi `search` pada proyek I/O kita, yang direproduksi di sini di Listing 13-21 seperti yang ada di Listing 12-19.

<Listing number="13-21" file-name="src/lib.rs" caption="Implementasi fungsi `search` dari Listing 12-19">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:ch13}}
```

</Listing>

Kita bisa menulis kode ini dengan cara yang lebih ringkas menggunakan method iterator adapter. Melakukannya juga membuat kita tidak perlu memiliki vector `results` perantara yang mutable. Gaya pemrograman fungsional lebih suka meminimalkan jumlah state mutable agar kode lebih jelas. Menghapus state mutable mungkin memungkinkan peningkatan di masa depan untuk membuat pencarian berjalan secara paralel karena kita tidak perlu mengelola akses bersamaan ke vector `results`. Listing 13-22 menunjukkan perubahan ini.

<Listing number="13-22" file-name="src/lib.rs" caption="Menggunakan method iterator adapter dalam implementasi fungsi `search`">

```rust,ignore
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-22/src/lib.rs:here}}
```

</Listing>

Ingat bahwa tujuan fungsi `search` adalah mengembalikan semua baris di `contents` yang mengandung `query`. Mirip dengan contoh `filter` di Listing 13-16, kode ini menggunakan adapter `filter` untuk hanya menyimpan baris yang `line.contains(query)` mengembalikan `true`. Lalu kita mengumpulkan baris yang cocok ke vector lain dengan `collect`. Jauh lebih sederhana! Silakan lakukan perubahan yang sama untuk menggunakan method iterator di fungsi `search_case_insensitive` juga.

Untuk peningkatan lebih lanjut, kembalikan sebuah iterator dari fungsi `search` dengan menghapus pemanggilan `collect` dan mengubah tipe return menjadi `impl Iterator<Item = &'a str>` sehingga fungsinya menjadi iterator adapter. Perhatikan bahwa kamu juga perlu memperbarui test-nya! Cari melalui file besar menggunakan tool `minigrep` kamu sebelum dan sesudah melakukan perubahan ini untuk mengamati perbedaan perilakunya. Sebelum perubahan ini, program tidak akan mencetak hasil apa pun sampai ia mengumpulkan semua hasil, tapi setelah perubahan, hasil akan dicetak saat setiap baris yang cocok ditemukan karena loop `for` di fungsi `run` bisa memanfaatkan sifat lazy dari iterator.

<!-- Old headings. Do not remove or links may break. -->

<a id="choosing-between-loops-or-iterators"></a>

### Memilih Antara Loop dan Iterator

Pertanyaan logis berikutnya adalah gaya mana yang harus kamu pilih dalam kodemu sendiri dan mengapa: implementasi asli di Listing 13-21 atau versi yang menggunakan iterator di Listing 13-22 (dengan asumsi kita mengumpulkan semua hasil sebelum mengembalikannya alih-alih mengembalikan iterator). Sebagian besar programmer Rust lebih suka menggunakan gaya iterator. Agak lebih sulit dipahami pada awalnya, tapi setelah kamu terbiasa dengan berbagai iterator adapter dan apa yang mereka lakukan, iterator bisa lebih mudah dipahami. Alih-alih berkutat dengan berbagai bagian looping dan membangun vector baru, kode berfokus pada tujuan tingkat tinggi dari loop tersebut. Ini mengabstraksi sebagian kode umum sehingga lebih mudah melihat konsep yang unik pada kode ini, seperti kondisi filter yang harus dilewati setiap elemen dalam iterator.

Tapi apakah kedua implementasi ini benar-benar setara? Asumsi intuitif mungkin bahwa loop tingkat rendah akan lebih cepat. Mari kita bicara soal performa.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
