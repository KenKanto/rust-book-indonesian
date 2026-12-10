## Menyatukan Semuanya: Future, Task, dan Thread

Seperti yang kita lihat di [Bab 16][ch16]<!-- ignore -->, thread menyediakan satu pendekatan untuk konkurensi. Kita telah melihat pendekatan lain di bab ini: menggunakan async dengan future dan stream. Kalau kamu bertanya-tanya kapan harus memilih satu metode dibanding yang lain, jawabannya adalah: tergantung! Dan dalam banyak kasus, pilihannya bukan thread _atau_ async, melainkan thread _dan_ async.

Banyak sistem operasi telah menyediakan model konkurensi berbasis thread selama beberapa dekade, dan banyak bahasa pemrograman mendukungnya sebagai hasilnya. Namun, model-model ini bukannya tanpa kompromi. Di banyak sistem operasi, mereka menggunakan cukup banyak memori untuk setiap thread. Thread juga hanya menjadi opsi ketika sistem operasi dan hardware-mu mendukungnya. Berbeda dengan komputer desktop dan mobile arus utama, beberapa sistem embedded tidak memiliki OS sama sekali, jadi mereka juga tidak memiliki thread.

Model async menyediakan serangkaian kompromi yang berbeda—dan pada akhirnya saling melengkapi. Dalam model async, operasi konkuren tidak memerlukan thread mereka sendiri. Sebaliknya, mereka bisa berjalan pada task, seperti ketika kita menggunakan `trpl::spawn_task` untuk memulai pekerjaan dari sebuah function sinkron di bagian stream. Sebuah task mirip dengan thread, tetapi alih-alih dikelola oleh sistem operasi, ia dikelola oleh kode di level library: runtime.

Ada alasan mengapa API untuk spawning thread dan spawning task sangat mirip. Thread bertindak sebagai batas untuk sekumpulan operasi sinkron; konkurensi dimungkinkan _di antara_ thread. Task bertindak sebagai batas untuk sekumpulan operasi _asinkron_; konkurensi dimungkinkan baik _di antara_ maupun _di dalam_ task, karena sebuah task bisa berpindah antar future di dalam body-nya. Terakhir, future adalah unit konkurensi Rust yang paling granular, dan setiap future bisa merepresentasikan pohon future lainnya. Runtime—lebih tepatnya, executor-nya—mengelola task, dan task mengelola future. Dalam hal ini, task mirip dengan thread ringan yang dikelola runtime dengan kemampuan tambahan yang berasal dari dikelola oleh runtime alih-alih oleh sistem operasi.

Ini tidak berarti bahwa task async selalu lebih baik daripada thread (atau sebaliknya). Konkurensi dengan thread dalam beberapa hal merupakan model pemrograman yang lebih sederhana daripada konkurensi dengan `async`. Itu bisa menjadi kekuatan atau kelemahan. Thread agak bersifat "fire and forget"; mereka tidak memiliki padanan native untuk future, jadi mereka hanya berjalan sampai selesai tanpa terganggu kecuali oleh sistem operasi itu sendiri.

Dan ternyata thread dan task sering bekerja sangat baik bersama-sama, karena task bisa (setidaknya di beberapa runtime) dipindahkan antar thread. Bahkan, di balik layar, runtime yang telah kita gunakan—termasuk function `spawn_blocking` dan `spawn_task`—bersifat multithreaded secara default! Banyak runtime menggunakan pendekatan yang disebut _work stealing_ untuk memindahkan task secara transparan antar thread, berdasarkan bagaimana thread saat ini digunakan, untuk meningkatkan performa keseluruhan sistem. Pendekatan itu sebenarnya memerlukan thread _dan_ task, dan karenanya future.

Saat memikirkan metode mana yang harus digunakan kapan, pertimbangkan aturan praktis berikut:

- Jika pekerjaannya _sangat dapat diparalelkan_ (yaitu, CPU-bound), seperti memproses banyak data di mana setiap bagian bisa diproses secara terpisah, thread adalah pilihan yang lebih baik.
- Jika pekerjaannya _sangat konkuren_ (yaitu, I/O-bound), seperti menangani pesan dari banyak sumber berbeda yang mungkin datang pada interval atau laju yang berbeda, async adalah pilihan yang lebih baik.

Dan jika kamu membutuhkan paralelisme sekaligus konkurensi, kamu tidak harus memilih antara thread dan async. Kamu bisa menggunakannya bersama dengan bebas, membiarkan masing-masing memainkan peran yang paling dikuasainya. Misalnya, Listing 17-25 menunjukkan contoh yang cukup umum dari campuran semacam ini dalam kode Rust di dunia nyata.

<Listing number="17-25" caption="Mengirim pesan dengan kode blocking di sebuah thread dan menunggu pesan-pesan itu di dalam blok async" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-25/src/main.rs:all}}
```

</Listing>

Kita mulai dengan membuat channel async, lalu spawning thread yang mengambil ownership sisi sender dari channel menggunakan keyword `move`. Di dalam thread, kita mengirim angka 1 sampai 10, tidur selama satu detik di antara masing-masingnya. Terakhir, kita menjalankan future yang dibuat dengan blok async yang diteruskan ke `trpl::block_on` seperti yang telah kita lakukan sepanjang bab ini. Dalam future itu, kita menunggu pesan-pesan tersebut, sama seperti pada contoh message-passing lain yang telah kita lihat.

Untuk kembali ke skenario yang kita buka di awal bab, bayangkan menjalankan sekumpulan task encoding video menggunakan thread khusus (karena encoding video bersifat compute-bound) tetapi memberi tahu UI bahwa operasi-operasi itu selesai dengan channel async. Ada tak terhitung contoh kombinasi semacam ini dalam kasus penggunaan di dunia nyata.

## Ringkasan

Ini bukan terakhir kalinya kamu melihat konkurensi di buku ini. Proyek di [Bab 21][ch21]<!-- ignore --> akan menerapkan konsep-konsep ini dalam situasi yang lebih realistis daripada contoh-contoh sederhana yang dibahas di sini dan membandingkan pemecahan masalah dengan threading versus task dan future secara lebih langsung.

Apa pun pendekatan yang kamu pilih, Rust memberi kamu alat yang kamu butuhkan untuk menulis kode konkuren yang aman dan cepat—baik untuk web server berthroughput tinggi maupun sistem operasi embedded.

Selanjutnya, kita akan membahas cara idiomatik untuk memodelkan masalah dan menyusun solusi seiring program Rust-mu menjadi lebih besar. Selain itu, kita akan membahas bagaimana idiom Rust berhubungan dengan yang mungkin sudah kamu kenal dari pemrograman berorientasi objek.

[ch16]: ch16-00-concurrency.html
[combining-futures]: ch17-03-more-futures.html#building-our-own-async-abstractions
[streams]: ch17-04-streams.html#composing-streams
[ch21]: ch21-00-final-project-a-web-server.html
