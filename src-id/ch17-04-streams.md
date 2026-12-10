<!-- Old headings. Do not remove or links may break. -->

<a id="streams"></a>

## Streams: Future secara Berurutan

Ingat kembali bagaimana kita menggunakan receiver untuk async channel kita sebelumnya di bab ini pada bagian [“Message Passing”][17-02-messages]<!-- ignore -->. Method `recv` yang async menghasilkan urutan item seiring waktu. Ini adalah contoh dari pola yang jauh lebih umum yang dikenal sebagai _stream_. Banyak konsep secara alami direpresentasikan sebagai stream: item yang menjadi tersedia dalam sebuah queue, potongan data yang ditarik secara bertahap dari filesystem ketika keseluruhan data terlalu besar untuk memori komputer, atau data yang tiba melalui jaringan seiring waktu. Karena stream adalah future, kita bisa menggunakannya dengan jenis future apa pun dan menggabungkannya dengan cara yang menarik. Misalnya, kita bisa mengumpulkan event untuk menghindari terlalu banyak memicu panggilan jaringan, menetapkan timeout pada urutan operasi yang berjalan lama, atau membatasi event antarmuka pengguna untuk menghindari pekerjaan yang tidak perlu.

Kita sudah melihat urutan item di Bab 13, ketika kita membahas trait Iterator di bagian [“The Iterator Trait dan Method `next`”][iterator-trait]<!-- ignore -->, tetapi ada dua perbedaan antara iterator dan receiver async channel. Perbedaan pertama adalah waktu: iterator bersifat sinkron, sedangkan channel receiver bersifat asinkron. Perbedaan kedua adalah API-nya. Ketika bekerja langsung dengan `Iterator`, kita memanggil method `next` yang sinkron. Khusus untuk stream `trpl::Receiver`, kita memanggil method `recv` yang asinkron. Selain itu, API-API ini terasa sangat mirip, dan kemiripan itu bukan kebetulan. Stream itu seperti bentuk iterasi yang asinkron. Meskipun `trpl::Receiver` secara khusus menunggu untuk menerima pesan, API stream yang serbaguna jauh lebih luas: ia menyediakan item berikutnya seperti yang dilakukan `Iterator`, tetapi secara asinkron.

Kemiripan antara iterator dan stream di Rust berarti kita sebenarnya bisa membuat stream dari iterator apa pun. Seperti halnya iterator, kita bisa bekerja dengan stream dengan memanggil method `next`-nya lalu meng-await hasilnya, seperti pada Listing 17-21, yang belum akan ter-compile.

<Listing number="17-21" caption="Membuat stream dari sebuah iterator dan mencetak nilainya" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-21/src/main.rs:stream}}
```

</Listing>

Kita mulai dengan array berisi angka, yang kita konversi menjadi iterator lalu memanggil `map` untuk menggandakan semua nilainya. Kemudian kita mengonversi iterator tersebut menjadi stream menggunakan function `trpl::stream_from_iter`. Selanjutnya, kita melakukan loop atas item-item dalam stream saat mereka tiba dengan loop `while let`.

Sayangnya, ketika kita mencoba menjalankan kode tersebut, ia tidak ter-compile tetapi malah melaporkan bahwa tidak ada method `next` yang tersedia:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-21
cargo build
copy only the error output
-->

```text
error[E0599]: no method named `next` found for struct `tokio_stream::iter::Iter` in the current scope
  --> src/main.rs:10:40
   |
10 |         while let Some(value) = stream.next().await {
   |                                        ^^^^
   |
   = help: items from traits can only be used if the trait is in scope
help: the following traits which provide `next` are implemented but not in scope; perhaps you want to import one of them
   |
1  + use crate::trpl::StreamExt;
   |
1  + use futures_util::stream::stream::StreamExt;
   |
1  + use std::iter::Iterator;
   |
1  + use std::str::pattern::Searcher;
   |
help: there is a method `try_next` with a similar name
   |
10 |         while let Some(value) = stream.try_next().await {
   |                                        ~~~~~~~~
```

Seperti yang dijelaskan oleh output ini, penyebab error compiler adalah kita memerlukan trait yang tepat dalam scope agar bisa menggunakan method `next`. Berdasarkan pembahasan kita sejauh ini, kamu mungkin wajar menduga bahwa trait tersebut adalah `Stream`, tetapi sebenarnya yang dimaksud adalah `StreamExt`. Singkatan dari _extension_, `Ext` adalah pola umum di komunitas Rust untuk memperluas satu trait dengan trait lainnya.

Trait `Stream` mendefinisikan antarmuka tingkat rendah yang secara efektif menggabungkan trait `Iterator` dan `Future`. `StreamExt` menyediakan sekumpulan API tingkat yang lebih tinggi di atas `Stream`, termasuk method `next` serta method utilitas lain yang serupa dengan yang disediakan oleh trait `Iterator`. `Stream` dan `StreamExt` belum menjadi bagian dari standard library Rust, tetapi sebagian besar crate di ekosistem menggunakan definisi yang serupa.

Perbaikan untuk error compiler tersebut adalah menambahkan statement `use` untuk `trpl::StreamExt`, seperti pada Listing 17-22.

<Listing number="17-22" caption="Berhasil menggunakan iterator sebagai dasar sebuah stream" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-22/src/main.rs:all}}
```

</Listing>

Dengan semua bagian itu disatukan, kode ini bekerja sesuai yang kita inginkan! Terlebih lagi, sekarang kita memiliki `StreamExt` dalam scope, kita bisa menggunakan semua method utilitasnya, sama seperti pada iterator.

[17-02-messages]: ch17-02-concurrency-with-async.html#message-passing
[iterator-trait]: ch13-02-iterators.html#the-iterator-trait-and-the-next-method
