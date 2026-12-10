## Membaca File

Sekarang kita akan menambahkan fungsionalitas untuk membaca file yang ditentukan di argumen `file_path`. Pertama, kita perlu file contoh untuk mengujinya: Kita akan menggunakan file dengan sedikit teks yang terdiri dari beberapa baris dengan beberapa kata yang berulang. Listing 12-3 berisi puisi Emily Dickinson yang cocok untuk ini! Buat file bernama _poem.txt_ di root level proyekmu, dan masukkan puisi "I'm Nobody! Who are you?"

<Listing number="12-3" file-name="poem.txt" caption="Puisi karya Emily Dickinson menjadi test case yang bagus.">

```text
{{#include ../listings/ch12-an-io-project/listing-12-03/poem.txt}}
```

</Listing>

Setelah teksnya siap, edit _src/main.rs_ dan tambahkan kode untuk membaca file, seperti yang ditunjukkan di Listing 12-4.

<Listing number="12-4" file-name="src/main.rs" caption="Membaca isi file yang ditentukan oleh argumen kedua">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/src/main.rs:here}}
```

</Listing>

Pertama, kita membawa bagian yang relevan dari standard library dengan statement `use`: Kita membutuhkan `std::fs` untuk menangani file.

Di `main`, statement baru `fs::read_to_string` mengambil `file_path`, membuka file tersebut, dan mengembalikan nilai bertipe `std::io::Result<String>` yang berisi isi file.

Setelah itu, kita kembali menambahkan statement `println!` sementara yang mencetak nilai `contents` setelah file dibaca supaya kita bisa memeriksa bahwa program berjalan sejauh ini.

Mari jalankan kode ini dengan string apa pun sebagai argumen command line pertama (karena kita belum mengimplementasikan bagian pencarian) dan file _poem.txt_ sebagai argumen kedua:

```console
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-04/output.txt}}
```

Bagus! Kode tersebut membaca lalu mencetak isi file. Tapi kode ini punya beberapa kekurangan. Saat ini, function `main` memiliki banyak tanggung jawab: Secara umum, function lebih jelas dan lebih mudah dirawat jika setiap function hanya bertanggung jawab atas satu ide. Masalah lainnya adalah kita belum menangani error sebaik yang seharusnya. Program ini masih kecil, jadi kekurangan ini bukan masalah besar, tapi seiring program bertambah besar, akan lebih sulit memperbaikinya dengan rapi. Merupakan praktik yang baik untuk mulai refactoring sejak awal saat mengembangkan program karena jauh lebih mudah me-refactor kode dalam jumlah kecil. Kita akan melakukannya selanjutnya.
