<!-- Heading lama. Jangan dihapus atau link bisa rusak. -->

<a id="using-message-passing-to-transfer-data-between-threads"></a>

## Transfer Data Antar Thread dengan Message Passing

Salah satu pendekatan yang semakin populer untuk memastikan concurrency yang aman adalah message passing, di mana thread atau actor berkomunikasi dengan saling mengirim pesan yang berisi data. Berikut idenya dalam sebuah slogan dari [dokumentasi bahasa Go](https://golang.org/doc/effective_go.html#concurrency): "Jangan berkomunikasi dengan berbagi memori; sebaliknya, bagilah memori dengan berkomunikasi."

Untuk mencapai concurrency dengan pengiriman pesan, standard library Rust menyediakan implementasi channel. Sebuah _channel_ adalah konsep pemrograman umum di mana data dikirim dari satu thread ke thread lain.

Kamu bisa membayangkan channel dalam pemrograman seperti saluran air yang searah, misalnya sungai atau aliran. Jika kamu menaruh sesuatu seperti bebek karet ke dalam sungai, ia akan mengalir ke hilir sampai ke ujung saluran air.

Sebuah channel memiliki dua bagian: transmitter dan receiver. Bagian transmitter adalah lokasi di hulu tempat kamu menaruh bebek karet ke dalam sungai, dan bagian receiver adalah tempat bebek karet itu berakhir di hilir. Satu bagian dari kodemu memanggil method pada transmitter dengan data yang ingin kamu kirim, dan bagian lain memeriksa ujung penerima untuk pesan yang datang. Sebuah channel dikatakan _closed_ jika salah satu bagian transmitter atau receiver di-drop.

Di sini, kita akan mengembangkan sebuah program yang memiliki satu thread untuk menghasilkan nilai dan mengirimkannya ke sebuah channel, dan thread lain yang akan menerima nilai-nilai tersebut dan mencetaknya. Kita akan mengirim nilai-nilai sederhana antar thread menggunakan channel untuk mengilustrasikan fitur ini. Setelah kamu familiar dengan teknik ini, kamu bisa menggunakan channel untuk thread apa pun yang perlu berkomunikasi satu sama lain, seperti sistem chat atau sistem di mana banyak thread melakukan bagian-bagian dari suatu perhitungan dan mengirim bagian-bagian itu ke satu thread yang menggabungkan hasilnya.

Pertama, di Listing 16-6, kita akan membuat sebuah channel tetapi tidak melakukan apa pun dengannya. Perhatikan bahwa ini belum akan compile karena Rust tidak bisa mengetahui tipe nilai apa yang ingin kita kirim melalui channel.

<Listing number="16-6" file-name="src/main.rs" caption="Membuat channel dan menetapkan kedua bagiannya ke `tx` dan `rx`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-06/src/main.rs}}
```

</Listing>

Kita membuat channel baru menggunakan fungsi `mpsc::channel`; `mpsc` adalah singkatan dari _multiple producer, single consumer_. Singkatnya, cara standard library Rust mengimplementasikan channel berarti sebuah channel bisa memiliki beberapa ujung _pengirim_ yang menghasilkan nilai tetapi hanya satu ujung _penerima_ yang mengonsumsi nilai-nilai tersebut. Bayangkan beberapa aliran mengalir bersama menjadi satu sungai besar: Segala sesuatu yang dikirim ke aliran mana pun akan berakhir di satu sungai pada akhirnya. Kita akan mulai dengan satu producer untuk sekarang, tetapi kita akan menambahkan beberapa producer setelah contoh ini berjalan.

Fungsi `mpsc::channel` mengembalikan sebuah tuple, elemen pertamanya adalah ujung pengirim—transmitter—dan elemen keduanya adalah ujung penerima—receiver. Singkatan `tx` dan `rx` secara tradisional digunakan di banyak bidang untuk _transmitter_ dan _receiver_, masing-masing, jadi kita menamai variabel kita seperti itu untuk menunjukkan setiap ujung. Kita menggunakan statement `let` dengan pattern yang mendestrukturisasi tuple; kita akan membahas penggunaan pattern dalam statement `let` dan destructuring di Bab 19. Untuk sekarang, ketahuilah bahwa menggunakan statement `let` dengan cara ini adalah pendekatan yang praktis untuk mengekstrak bagian-bagian dari tuple yang dikembalikan oleh `mpsc::channel`.

Mari kita pindahkan ujung pengirim ke dalam thread yang di-spawn dan membuatnya mengirim satu string sehingga thread yang di-spawn berkomunikasi dengan main thread, seperti yang ditunjukkan di Listing 16-7. Ini seperti menaruh bebek karet di sungai di hulu atau mengirim pesan chat dari satu thread ke thread lain.

<Listing number="16-7" file-name="src/main.rs" caption='Memindahkan `tx` ke thread yang di-spawn dan mengirim `"hi"`'>

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-07/src/main.rs}}
```

</Listing>

Sekali lagi, kita menggunakan `thread::spawn` untuk membuat thread baru dan kemudian menggunakan `move` untuk memindahkan `tx` ke dalam closure sehingga thread yang di-spawn memiliki `tx`. Thread yang di-spawn perlu memiliki transmitter agar bisa mengirim pesan melalui channel.

Transmitter memiliki method `send` yang mengambil nilai yang ingin kita kirim. Method `send` mengembalikan tipe `Result<T, E>`, jadi jika receiver sudah di-drop dan tidak ada tempat untuk mengirim nilai, operasi send akan mengembalikan error. Dalam contoh ini, kita memanggil `unwrap` untuk panic jika terjadi error. Tetapi dalam aplikasi nyata, kita akan menanganinya dengan benar: Kembali ke Bab 9 untuk meninjau strategi penanganan error yang tepat.

Di Listing 16-8, kita akan mendapatkan nilai dari receiver di main thread. Ini seperti mengambil bebek karet dari air di ujung sungai atau menerima pesan chat.

<Listing number="16-8" file-name="src/main.rs" caption='Menerima nilai `"hi"` di main thread dan mencetaknya'>

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-08/src/main.rs}}
```

</Listing>

Receiver memiliki dua method yang berguna: `recv` dan `try_recv`. Kita menggunakan `recv`, singkatan dari _receive_, yang akan memblokir eksekusi main thread dan menunggu sampai sebuah nilai dikirim melalui channel. Setelah sebuah nilai dikirim, `recv` akan mengembalikannya dalam sebuah `Result<T, E>`. Ketika transmitter ditutup, `recv` akan mengembalikan error untuk menandakan bahwa tidak ada lagi nilai yang akan datang.

Method `try_recv` tidak memblokir, tetapi sebaliknya akan mengembalikan `Result<T, E>` secara langsung: nilai `Ok` yang berisi pesan jika ada yang tersedia dan nilai `Err` jika tidak ada pesan saat ini. Menggunakan `try_recv` berguna jika thread ini memiliki pekerjaan lain yang harus dilakukan sambil menunggu pesan: Kita bisa menulis loop yang memanggil `try_recv` secara berkala, menangani pesan jika ada yang tersedia, dan jika tidak, melakukan pekerjaan lain sebentar sampai memeriksa lagi.

Kita menggunakan `recv` dalam contoh ini untuk kesederhanaan; kita tidak memiliki pekerjaan lain untuk main thread selain menunggu pesan, jadi memblokir main thread adalah tepat.

Ketika kita menjalankan kode di Listing 16-8, kita akan melihat nilai yang dicetak dari main thread:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
```

Sempurna!

<!-- Old headings. Do not remove or links may break. -->

<a id="channels-and-ownership-transference"></a>

### Mentransfer Ownership Melalui Channel

Aturan ownership memainkan peran penting dalam pengiriman pesan karena membantu kamu menulis kode concurrent yang aman. Mencegah error dalam pemrograman concurrent adalah keuntungan dari memikirkan ownership di seluruh program Rust-mu. Mari kita lakukan eksperimen untuk menunjukkan bagaimana channel dan ownership bekerja bersama untuk mencegah masalah: Kita akan mencoba menggunakan nilai `val` di thread yang di-spawn _setelah_ kita mengirimnya melalui channel. Coba compile kode di Listing 16-9 untuk melihat mengapa kode ini tidak diizinkan.

<Listing number="16-9" file-name="src/main.rs" caption="Mencoba menggunakan `val` setelah kita mengirimnya melalui channel">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-09/src/main.rs}}
```

</Listing>

Di sini, kita mencoba mencetak `val` setelah kita mengirimnya melalui channel via `tx.send`. Mengizinkan ini adalah ide yang buruk: Setelah nilai dikirim ke thread lain, thread itu bisa memodifikasi atau me-drop-nya sebelum kita mencoba menggunakan nilai tersebut lagi. Berpotensi, modifikasi dari thread lain bisa menyebabkan error atau hasil yang tidak terduga karena data yang tidak konsisten atau tidak ada. Namun, Rust memberi kita error jika kita mencoba compile kode di Listing 16-9:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-09/output.txt}}
```

Kesalahan concurrency kita telah menyebabkan error saat compile. Fungsi `send` mengambil ownership dari parameternya, dan ketika nilai dipindahkan, receiver mengambil ownership-nya. Ini menghentikan kita dari secara tidak sengaja menggunakan nilai lagi setelah mengirimnya; sistem ownership memeriksa bahwa semuanya baik-baik saja.

<!-- Old headings. Do not remove or links may break. -->

<a id="sending-multiple-values-and-seeing-the-receiver-waiting"></a>

### Mengirim Beberapa Nilai

Kode di Listing 16-8 berhasil di-compile dan dijalankan, tetapi tidak dengan jelas menunjukkan kepada kita bahwa dua thread terpisah sedang berbicara satu sama lain melalui channel.

Di Listing 16-10, kita telah membuat beberapa modifikasi yang akan membuktikan bahwa kode di Listing 16-8 berjalan secara concurrent: Thread yang di-spawn sekarang akan mengirim beberapa pesan dan berhenti sejenak selama satu detik di antara setiap pesan.

<Listing number="16-10" file-name="src/main.rs" caption="Mengirim beberapa pesan dan berhenti sejenak di antara masing-masingnya">

```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-10/src/main.rs}}
```

</Listing>

Kali ini, thread yang di-spawn memiliki sebuah vector berisi string yang ingin kita kirim ke main thread. Kita mengiterasi string-string tersebut, mengirim masing-masing secara individual, dan berhenti sejenak di antara masing-masingnya dengan memanggil fungsi `thread::sleep` dengan nilai `Duration` selama satu detik.

Di main thread, kita tidak lagi memanggil fungsi `recv` secara eksplisit: Sebaliknya, kita memperlakukan `rx` sebagai iterator. Untuk setiap nilai yang diterima, kita mencetaknya. Ketika channel ditutup, iterasi akan berakhir.

Ketika menjalankan kode di Listing 16-10, kamu seharusnya melihat output berikut dengan jeda satu detik di antara setiap baris:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: from
Got: the
Got: thread
```

Karena kita tidak memiliki kode yang berhenti sejenak atau menunda di dalam loop `for` di main thread, kita bisa tahu bahwa main thread sedang menunggu untuk menerima nilai dari thread yang di-spawn.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-multiple-producers-by-cloning-the-transmitter"></a>

### Membuat Beberapa Producer

Sebelumnya kita menyebutkan bahwa `mpsc` adalah akronim untuk _multiple producer, single consumer_. Mari kita gunakan `mpsc` dan memperluas kode di Listing 16-10 untuk membuat beberapa thread yang semuanya mengirim nilai ke receiver yang sama. Kita bisa melakukannya dengan meng-clone transmitter, seperti yang ditunjukkan di Listing 16-11.

<Listing number="16-11" file-name="src/main.rs" caption="Mengirim beberapa pesan dari beberapa producer">

```rust,noplayground
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-11/src/main.rs:here}}
```

</Listing>

Kali ini, sebelum kita membuat thread pertama yang di-spawn, kita memanggil `clone` pada transmitter. Ini akan memberi kita transmitter baru yang bisa kita berikan ke thread pertama yang di-spawn. Kita memberikan transmitter asli ke thread kedua yang di-spawn. Ini memberi kita dua thread, masing-masing mengirim pesan yang berbeda ke satu receiver.

Ketika kamu menjalankan kode tersebut, output-mu seharusnya terlihat seperti ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Got: hi
Got: more
Got: from
Got: messages
Got: for
Got: the
Got: thread
Got: you
```

Kamu mungkin melihat nilai-nilai tersebut dalam urutan lain, tergantung pada sistemmu. Inilah yang membuat concurrency menarik sekaligus sulit. Jika kamu bereksperimen dengan `thread::sleep`, memberinya berbagai nilai di thread yang berbeda, setiap eksekusi akan lebih nondeterministik dan menghasilkan output yang berbeda setiap kali.

Sekarang setelah kita melihat bagaimana channel bekerja, mari kita lihat metode concurrency yang berbeda.
