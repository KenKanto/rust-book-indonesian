## Menggunakan Thread untuk Menjalankan Kode Secara Bersamaan

Di sebagian besar sistem operasi saat ini, kode program yang dieksekusi berjalan di dalam sebuah _process_, dan sistem operasi akan mengelola banyak process sekaligus. Di dalam sebuah program, kamu juga bisa memiliki bagian-bagian independen yang berjalan secara bersamaan. Fitur yang menjalankan bagian-bagian independen ini disebut _thread_. Misalnya, sebuah web server bisa memiliki banyak thread sehingga bisa merespons lebih dari satu request pada saat yang sama.

Memecah komputasi di programmu menjadi beberapa thread untuk menjalankan banyak tugas sekaligus bisa meningkatkan performa, tapi juga menambah kompleksitas. Karena thread bisa berjalan bersamaan, tidak ada jaminan bawaan tentang urutan bagian kode kita di thread yang berbeda akan dijalankan. Ini bisa menimbulkan masalah, seperti:

- Race condition, di mana thread mengakses data atau resource dalam urutan yang tidak konsisten
- Deadlock, di mana dua thread saling menunggu satu sama lain, sehingga keduanya tidak bisa melanjutkan
- Bug yang hanya muncul dalam situasi tertentu dan sulit direproduksi serta diperbaiki secara konsisten

Rust berusaha memitigasi efek negatif dari penggunaan thread, tapi pemrograman dalam konteks multithread tetap butuh pemikiran yang cermat dan memerlukan struktur kode yang berbeda dari program yang berjalan di satu thread.

Bahasa pemrograman mengimplementasikan thread dengan beberapa cara berbeda, dan banyak sistem operasi menyediakan API yang bisa dipanggil bahasa pemrograman untuk membuat thread baru. Standard library Rust menggunakan model implementasi thread _1:1_, di mana sebuah program menggunakan satu thread sistem operasi untuk setiap satu thread bahasa. Ada crate yang mengimplementasikan model threading lain yang membuat trade-off berbeda terhadap model 1:1. (Sistem async Rust, yang akan kita lihat di bab berikutnya, juga menyediakan pendekatan lain untuk konkurensi.)

### Membuat Thread Baru dengan `spawn`

Untuk membuat thread baru, kita memanggil fungsi `thread::spawn` dan memberinya sebuah closure (kita sudah membahas closure di Bab 13) yang berisi kode yang ingin kita jalankan di thread baru. Contoh di Listing 16-1 mencetak beberapa teks dari main thread dan teks lain dari thread baru.

<Listing number="16-1" file-name="src/main.rs" caption="Membuat thread baru untuk mencetak sesuatu sementara main thread mencetak hal lain">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-01/src/main.rs}}
```

</Listing>

Perhatikan bahwa ketika main thread dari program Rust selesai, semua thread yang di-spawn akan dimatikan, baik sudah selesai berjalan maupun belum. Output dari program ini mungkin sedikit berbeda setiap kali, tapi akan terlihat mirip dengan berikut:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 1 from the spawned thread!
hi number 2 from the main thread!
hi number 2 from the spawned thread!
hi number 3 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the main thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
```

Panggilan ke `thread::sleep` memaksa sebuah thread menghentikan eksekusinya untuk durasi singkat, sehingga thread lain bisa berjalan. Thread-thread tersebut kemungkinan akan bergantian, tapi itu tidak dijamin: Itu tergantung bagaimana sistem operasi menjadwalkan thread. Pada eksekusi ini, main thread mencetak lebih dulu, meskipun statement print dari thread yang di-spawn muncul lebih dulu di kode. Dan meskipun kita menyuruh thread yang di-spawn untuk mencetak sampai `i` bernilai `9`, ia hanya sampai `5` sebelum main thread dimatikan.

Jika kamu menjalankan kode ini dan hanya melihat output dari main thread, atau tidak melihat tumpang tindih sama sekali, coba perbesar angka pada range-nya untuk menciptakan lebih banyak kesempatan bagi sistem operasi untuk berpindah antar thread.

<!-- Old headings. Do not remove or links may break. -->

<a id="waiting-for-all-threads-to-finish-using-join-handles"></a>

### Menunggu Semua Thread Selesai

Kode di Listing 16-1 tidak hanya menghentikan thread yang di-spawn secara prematur di sebagian besar waktu karena main thread berakhir, tapi karena tidak ada jaminan urutan thread berjalan, kita juga tidak bisa menjamin bahwa thread yang di-spawn akan berjalan sama sekali!

Kita bisa memperbaiki masalah thread yang di-spawn tidak berjalan atau berakhir prematur dengan menyimpan return value dari `thread::spawn` di sebuah variable. Tipe return dari `thread::spawn` adalah `JoinHandle<T>`. Sebuah `JoinHandle<T>` adalah owned value yang, ketika kita memanggil method `join` padanya, akan menunggu thread-nya selesai. Listing 16-2 menunjukkan cara menggunakan `JoinHandle<T>` dari thread yang kita buat di Listing 16-1 dan cara memanggil `join` untuk memastikan thread yang di-spawn selesai sebelum `main` keluar.

<Listing number="16-2" file-name="src/main.rs" caption="Menyimpan `JoinHandle<T>` dari `thread::spawn` untuk menjamin thread berjalan sampai selesai">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-02/src/main.rs}}
```

</Listing>

Memanggil `join` pada handle akan memblokir thread yang sedang berjalan sampai thread yang diwakili handle tersebut berhenti. _Blocking_ sebuah thread berarti thread tersebut dicegah untuk melakukan pekerjaan atau keluar. Karena kita menaruh panggilan ke `join` setelah `for` loop main thread, menjalankan Listing 16-2 seharusnya menghasilkan output yang mirip dengan ini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 1 from the spawned thread!
hi number 3 from the main thread!
hi number 2 from the spawned thread!
hi number 4 from the main thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
```

Kedua thread terus bergantian, tapi main thread menunggu karena panggilan ke `handle.join()` dan tidak berakhir sampai thread yang di-spawn selesai.

Tapi mari kita lihat apa yang terjadi jika kita memindahkan `handle.join()` ke sebelum `for` loop di `main`, seperti ini:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/no-listing-01-join-too-early/src/main.rs}}
```

</Listing>

Main thread akan menunggu thread yang di-spawn selesai lalu menjalankan `for` loop-nya, jadi output-nya tidak akan berselang-seling lagi, seperti yang ditunjukkan di sini:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the spawned thread!
hi number 2 from the spawned thread!
hi number 3 from the spawned thread!
hi number 4 from the spawned thread!
hi number 5 from the spawned thread!
hi number 6 from the spawned thread!
hi number 7 from the spawned thread!
hi number 8 from the spawned thread!
hi number 9 from the spawned thread!
hi number 1 from the main thread!
hi number 2 from the main thread!
hi number 3 from the main thread!
hi number 4 from the main thread!
```

Detail kecil, seperti di mana `join` dipanggil, bisa memengaruhi apakah thread-thread kita berjalan bersamaan atau tidak.

### Menggunakan Closure `move` dengan Thread

Kita akan sering menggunakan keyword `move` dengan closure yang diberikan ke `thread::spawn` karena closure tersebut kemudian akan mengambil ownership dari nilai-nilai yang digunakannya dari environment, sehingga memindahkan ownership nilai-nilai tersebut dari satu thread ke thread lain. Di [“Capturing References or Moving Ownership”][capture]<!-- ignore
--> di Bab 13, kita sudah membahas `move` dalam konteks closure. Sekarang kita akan lebih fokus pada interaksi antara `move` dan `thread::spawn`.

Perhatikan di Listing 16-1 bahwa closure yang kita berikan ke `thread::spawn` tidak menerima argumen: Kita tidak menggunakan data apa pun dari main thread di kode thread yang di-spawn. Untuk menggunakan data dari main thread di thread yang di-spawn, closure thread yang di-spawn harus menangkap nilai-nilai yang dibutuhkannya. Listing 16-3 menunjukkan upaya membuat sebuah vector di main thread dan menggunakannya di thread yang di-spawn. Namun, ini belum akan berhasil, seperti yang akan kamu lihat sebentar lagi.

<Listing number="16-3" file-name="src/main.rs" caption="Mencoba menggunakan vector yang dibuat oleh main thread di thread lain">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-03/src/main.rs}}
```

</Listing>

Closure tersebut menggunakan `v`, jadi ia akan menangkap `v` dan menjadikannya bagian dari environment closure. Karena `thread::spawn` menjalankan closure ini di thread baru, kita seharusnya bisa mengakses `v` di dalam thread baru tersebut. Tapi ketika kita meng-compile contoh ini, kita mendapat error berikut:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-03/output.txt}}
```

Rust _menyimpulkan_ cara menangkap `v`, dan karena `println!` hanya membutuhkan reference ke `v`, closure mencoba meminjam `v`. Namun, ada masalah: Rust tidak bisa tahu berapa lama thread yang di-spawn akan berjalan, jadi ia tidak tahu apakah reference ke `v` akan selalu valid.

Listing 16-4 menyediakan skenario yang lebih mungkin memiliki reference ke `v` yang tidak valid.

<Listing number="16-4" file-name="src/main.rs" caption="Sebuah thread dengan closure yang mencoba menangkap reference ke `v` dari main thread yang men-drop `v`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-04/src/main.rs}}
```

</Listing>

Jika Rust mengizinkan kita menjalankan kode ini, ada kemungkinan thread yang di-spawn akan langsung diletakkan di background tanpa berjalan sama sekali. Thread yang di-spawn memiliki reference ke `v` di dalamnya, tapi main thread langsung men-drop `v`, menggunakan fungsi `drop` yang kita bahas di Bab 15. Kemudian, ketika thread yang di-spawn mulai dieksekusi, `v` sudah tidak valid, jadi reference ke-nya juga tidak valid. Aduh!

Untuk memperbaiki error compiler di Listing 16-3, kita bisa menggunakan saran dari pesan error-nya:

<!-- manual-regeneration
after automatic regeneration, look at listings/ch16-fearless-concurrency/listing-16-03/output.txt and copy the relevant part
-->

```text
help: to force the closure to take ownership of `v` (and any other referenced variables), use the `move` keyword
  |
6 |     let handle = thread::spawn(move || {
  |                                ++++
```

Dengan menambahkan keyword `move` sebelum closure, kita memaksa closure untuk mengambil ownership dari nilai-nilai yang digunakannya alih-alih membiarkan Rust menyimpulkan bahwa ia harus meminjam nilai-nilai tersebut. Modifikasi pada Listing 16-3 yang ditunjukkan di Listing 16-5 akan berhasil di-compile dan berjalan sesuai yang kita inginkan.

<Listing number="16-5" file-name="src/main.rs" caption="Menggunakan keyword `move` untuk memaksa closure mengambil ownership dari nilai-nilai yang digunakannya">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-05/src/main.rs}}
```

</Listing>

Kita mungkin tergoda untuk mencoba hal yang sama untuk memperbaiki kode di Listing 16-4 di mana main thread memanggil `drop` dengan menggunakan closure `move`. Namun, perbaikan ini tidak akan berhasil karena apa yang dicoba dilakukan Listing 16-4 tidak diizinkan karena alasan yang berbeda. Jika kita menambahkan `move` ke closure, kita akan memindahkan `v` ke environment closure, dan kita tidak bisa lagi memanggil `drop` padanya di main thread. Kita akan mendapat error compiler ini sebagai gantinya:

```console
{{#include ../listings/ch16-fearless-concurrency/output-only-01-move-drop/output.txt}}
```

Aturan ownership Rust telah menyelamatkan kita lagi! Kita mendapat error dari kode di Listing 16-3 karena Rust bersikap konservatif dan hanya meminjam `v` untuk thread tersebut, yang berarti main thread secara teoritis bisa membuat reference thread yang di-spawn menjadi tidak valid. Dengan memberitahu Rust untuk memindahkan ownership `v` ke thread yang di-spawn, kita menjamin ke Rust bahwa main thread tidak akan menggunakan `v` lagi. Jika kita mengubah Listing 16-4 dengan cara yang sama, kita justru melanggar aturan ownership ketika kita mencoba menggunakan `v` di main thread. Keyword `move` menimpa default konservatif Rust dalam meminjam; ia tidak membiarkan kita melanggar aturan ownership.

Sekarang setelah kita membahas apa itu thread dan method-method yang disediakan oleh API thread, mari kita lihat beberapa situasi di mana kita bisa menggunakan thread.

[capture]: ch13-01-closures.html#capturing-references-or-moving-ownership
