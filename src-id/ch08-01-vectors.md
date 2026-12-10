## Menyimpan Daftar Nilai dengan Vector

Tipe collection pertama yang akan kita lihat adalah `Vec<T>`, yang juga dikenal sebagai vector. Vector memungkinkan kamu menyimpan lebih dari satu nilai dalam satu struktur data yang menempatkan semua nilai tersebut berdampingan di memori. Vector hanya bisa menyimpan nilai dengan tipe yang sama. Vector berguna ketika kamu punya daftar item, seperti baris-baris teks dalam sebuah file atau harga barang-barang di keranjang belanja.

### Membuat Vector Baru

Untuk membuat vector baru yang kosong, kita memanggil fungsi `Vec::new`, seperti yang ditunjukkan pada Listing 8-1.

<Listing number="8-1" caption="Membuat vector baru yang kosong untuk menampung nilai bertipe `i32`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-01/src/main.rs:here}}
```

</Listing>

Perhatikan bahwa kita menambahkan type annotation di sini. Karena kita tidak memasukkan nilai apa pun ke vector ini, Rust tidak tahu jenis elemen apa yang ingin kita simpan. Ini poin yang penting. Vector diimplementasikan menggunakan generic; kita akan membahas cara menggunakan generic dengan tipe buatanmu sendiri di Bab 10. Untuk sekarang, ketahuilah bahwa tipe `Vec<T>` yang disediakan oleh standard library bisa menampung tipe apa pun. Ketika kita membuat vector untuk menampung tipe tertentu, kita bisa menentukan tipenya di dalam angle brackets. Pada Listing 8-1, kita memberi tahu Rust bahwa `Vec<T>` di dalam `v` akan menampung elemen bertipe `i32`.

Lebih sering, kamu akan membuat `Vec<T>` dengan nilai awal, dan Rust akan menyimpulkan tipe nilai yang ingin kamu simpan, jadi kamu jarang perlu melakukan type annotation ini. Rust dengan praktis menyediakan macro `vec!`, yang akan membuat vector baru yang menampung nilai-nilai yang kamu berikan. Listing 8-2 membuat `Vec<i32>` baru yang menampung nilai `1`, `2`, dan `3`. Tipe integer-nya adalah `i32` karena itu adalah tipe integer default, seperti yang kita bahas di bagian [“Data Types”][data-types]<!-- ignore --> pada Bab 3.

<Listing number="8-2" caption="Membuat vector baru yang berisi nilai-nilai">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-02/src/main.rs:here}}
```

</Listing>

Karena kita sudah memberikan nilai awal `i32`, Rust bisa menyimpulkan bahwa tipe `v` adalah `Vec<i32>`, dan type annotation tidak diperlukan. Selanjutnya, kita akan melihat cara memodifikasi vector.

### Memperbarui Vector

Untuk membuat vector lalu menambahkan elemen ke dalamnya, kita bisa menggunakan method `push`, seperti yang ditunjukkan pada Listing 8-3.

<Listing number="8-3" caption="Menggunakan method `push` untuk menambahkan nilai ke vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-03/src/main.rs:here}}
```

</Listing>

Seperti halnya variable apa pun, jika kita ingin bisa mengubah nilainya, kita perlu membuatnya mutable menggunakan keyword `mut`, seperti yang dibahas di Bab 3. Angka-angka yang kita masukkan semuanya bertipe `i32`, dan Rust menyimpulkannya dari data tersebut, jadi kita tidak perlu annotation `Vec<i32>`.

### Membaca Elemen Vector

Ada dua cara untuk mereferensikan nilai yang tersimpan di dalam vector: melalui indexing atau dengan menggunakan method `get`. Pada contoh-contoh berikut, kita sudah memberi annotation pada tipe nilai yang dikembalikan dari fungsi-fungsi ini agar lebih jelas.

Listing 8-4 menunjukkan kedua cara mengakses nilai di dalam vector, dengan sintaks indexing dan method `get`.

<Listing number="8-4" caption="Menggunakan sintaks indexing dan menggunakan method `get` untuk mengakses item di dalam vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-04/src/main.rs:here}}
```

</Listing>

Perhatikan beberapa detail di sini. Kita menggunakan nilai index `2` untuk mendapatkan elemen ketiga karena vector di-index berdasarkan angka, dimulai dari nol. Menggunakan `&` dan `[]` memberi kita reference ke elemen pada nilai index tersebut. Ketika kita menggunakan method `get` dengan index yang diberikan sebagai argumen, kita mendapatkan `Option<&T>` yang bisa kita gunakan dengan `match`.

Rust menyediakan dua cara untuk mereferensikan sebuah elemen ini supaya kamu bisa memilih bagaimana program berperilaku ketika kamu mencoba menggunakan nilai index di luar jangkauan elemen yang ada. Sebagai contoh, mari kita lihat apa yang terjadi ketika kita punya vector berisi lima elemen lalu kita mencoba mengakses elemen pada index 100 dengan masing-masing teknik, seperti yang ditunjukkan pada Listing 8-5.

<Listing number="8-5" caption="Mencoba mengakses elemen pada index 100 di dalam vector yang berisi lima elemen">

```rust,should_panic,panics
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-05/src/main.rs:here}}
```

</Listing>

Ketika kita menjalankan kode ini, method `[]` yang pertama akan menyebabkan program panic karena ia mereferensikan elemen yang tidak ada. Method ini paling baik digunakan ketika kamu ingin programmu crash jika ada upaya mengakses elemen melewati akhir vector.

Ketika method `get` diberi index yang berada di luar vector, ia mengembalikan `None` tanpa panic. Kamu akan menggunakan method ini jika mengakses elemen di luar jangkauan vector mungkin terjadi sesekali dalam keadaan normal. Kode kamu kemudian akan memiliki logika untuk menangani baik `Some(&element)` maupun `None`, seperti yang dibahas di Bab 6. Sebagai contoh, index tersebut bisa berasal dari seseorang yang memasukkan angka. Jika mereka secara tidak sengaja memasukkan angka yang terlalu besar dan program mendapatkan nilai `None`, kamu bisa memberi tahu pengguna berapa banyak item yang ada di vector saat ini dan memberi mereka kesempatan lain untuk memasukkan nilai yang valid. Itu akan lebih ramah pengguna daripada membuat program crash karena salah ketik!

Ketika program memiliki reference yang valid, borrow checker menegakkan aturan ownership dan borrowing (dibahas di Bab 4) untuk memastikan bahwa reference ini dan reference lain apa pun ke isi vector tetap valid. Ingat aturan yang menyatakan kamu tidak bisa memiliki reference mutable dan immutable dalam scope yang sama. Aturan itu berlaku pada Listing 8-6, di mana kita menyimpan reference immutable ke elemen pertama di dalam vector dan mencoba menambahkan elemen ke akhirnya. Program ini tidak akan berjalan jika kita juga mencoba mereferensikan elemen tersebut nanti di dalam fungsi.

<Listing number="8-6" caption="Mencoba menambahkan elemen ke vector sambil menyimpan reference ke sebuah item">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-06/src/main.rs:here}}
```

</Listing>

Meng-compile kode ini akan menghasilkan error berikut:

```console
{{#include ../listings/ch08-common-collections/listing-08-06/output.txt}}
```

Kode pada Listing 8-6 mungkin terlihat seharusnya berjalan: Kenapa reference ke elemen pertama harus peduli dengan perubahan di akhir vector? Error ini terjadi karena cara kerja vector: Karena vector menempatkan nilai-nilai berdampingan di memori, menambahkan elemen baru ke akhir vector mungkin memerlukan alokasi memori baru dan menyalin elemen-elemen lama ke ruang baru, jika tidak ada cukup ruang untuk menempatkan semua elemen berdampingan di tempat vector saat ini disimpan. Dalam kasus itu, reference ke elemen pertama akan menunjuk ke memori yang sudah di-deallocate. Aturan borrowing mencegah program berakhir dalam situasi tersebut.

> Catatan: Untuk lebih lanjut tentang detail implementasi tipe `Vec<T>`, lihat [“The
> Rustonomicon”][nomicon].

### Mengiterasi Nilai-Nilai di Dalam Vector

Untuk mengakses setiap elemen di dalam vector secara bergantian, kita akan mengiterasi semua elemennya daripada menggunakan index untuk mengakses satu per satu. Listing 8-7 menunjukkan cara menggunakan loop `for` untuk mendapatkan reference immutable ke setiap elemen di dalam vector berisi nilai `i32` dan mencetaknya.

<Listing number="8-7" caption="Mencetak setiap elemen di dalam vector dengan mengiterasi elemen-elemennya menggunakan loop `for`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-07/src/main.rs:here}}
```

</Listing>

Kita juga bisa mengiterasi reference mutable ke setiap elemen di dalam vector mutable untuk membuat perubahan pada semua elemennya. Loop `for` pada Listing 8-8 akan menambahkan `50` ke setiap elemen.

<Listing number="8-8" caption="Mengiterasi reference mutable ke elemen-elemen di dalam vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-08/src/main.rs:here}}
```

</Listing>

Untuk mengubah nilai yang dirujuk oleh reference mutable, kita harus menggunakan operator dereference `*` untuk mencapai nilai di dalam `i` sebelum kita bisa menggunakan operator `+=`. Kita akan membahas lebih lanjut tentang operator dereference di bagian [“Following the Reference to the Value”][deref]<!-- ignore --> pada Bab 15.

Mengiterasi vector, baik secara immutable maupun mutable, aman karena aturan borrow checker. Jika kita mencoba menyisipkan atau menghapus item di dalam body loop `for` pada Listing 8-7 dan Listing 8-8, kita akan mendapatkan compiler error yang mirip dengan yang kita dapatkan pada kode di Listing 8-6. Reference ke vector yang dipegang oleh loop `for` mencegah modifikasi seluruh vector secara bersamaan.

### Menggunakan Enum untuk Menyimpan Berbagai Tipe

Vector hanya bisa menyimpan nilai-nilai yang bertipe sama. Ini bisa merepotkan; pasti ada use case di mana kita perlu menyimpan daftar item dengan tipe berbeda. Untungnya, variant-variant dari sebuah enum didefinisikan di bawah tipe enum yang sama, jadi ketika kita membutuhkan satu tipe untuk merepresentasikan elemen-elemen dengan tipe berbeda, kita bisa mendefinisikan dan menggunakan enum!

Sebagai contoh, katakanlah kita ingin mendapatkan nilai-nilai dari sebuah baris di spreadsheet yang mana beberapa kolomnya berisi integer, beberapa berisi floating-point number, dan beberapa berisi string. Kita bisa mendefinisikan enum yang variant-variantnya akan menampung tipe nilai yang berbeda-beda, dan semua variant enum tersebut akan dianggap bertipe sama: yaitu tipe enum itu sendiri. Lalu, kita bisa membuat vector untuk menampung enum tersebut sehingga, pada akhirnya, menampung berbagai tipe. Kita sudah mendemonstrasikannya pada Listing 8-9.

<Listing number="8-9" caption="Mendefinisikan enum untuk menyimpan nilai dengan tipe berbeda di dalam satu vector">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-09/src/main.rs:here}}
```

</Listing>

Rust perlu mengetahui tipe apa yang akan ada di dalam vector pada waktu compile supaya ia tahu persis berapa banyak memori di heap yang dibutuhkan untuk menyimpan setiap elemen. Kita juga harus eksplisit tentang tipe apa yang diizinkan di dalam vector ini. Jika Rust mengizinkan vector menampung tipe apa pun, akan ada kemungkinan satu atau lebih tipe tersebut menyebabkan error pada operasi yang dilakukan terhadap elemen-elemen vector. Menggunakan enum plus ekspresi `match` berarti Rust akan memastikan pada waktu compile bahwa setiap kemungkinan kasus ditangani, seperti yang dibahas di Bab 6.

Jika kamu tidak tahu himpunan lengkap tipe yang akan didapatkan program saat runtime untuk disimpan di dalam vector, teknik enum tidak akan berhasil. Sebagai gantinya, kamu bisa menggunakan trait object, yang akan kita bahas di Bab 18.

Sekarang kita sudah membahas beberapa cara paling umum untuk menggunakan vector, pastikan untuk meninjau [dokumentasi API][vec-api]<!-- ignore --> untuk semua method berguna yang didefinisikan pada `Vec<T>` oleh standard library. Sebagai contoh, selain `push`, ada method `pop` yang menghapus dan mengembalikan elemen terakhir.

### Men-drop Vector Akan Men-drop Elemen-Elemennya

Seperti `struct` lainnya, vector dibebaskan ketika ia keluar dari scope, seperti yang dianotasi pada Listing 8-10.

<Listing number="8-10" caption="Menunjukkan di mana vector dan elemen-elemennya di-drop">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-10/src/main.rs:here}}
```

</Listing>

Ketika vector di-drop, semua isinya juga ikut di-drop, yang berarti integer-integer yang ditampungnya akan dibersihkan. Borrow checker memastikan bahwa reference apa pun ke isi vector hanya digunakan selama vector itu sendiri valid.

Mari kita lanjut ke tipe collection berikutnya: `String`!

[data-types]: ch03-02-data-types.html#data-types
[nomicon]: ../nomicon/vec/vec.html
[vec-api]: ../std/vec/struct.Vec.html
[deref]: ch15-02-deref.html#following-the-pointer-to-the-value-with-the-dereference-operator
