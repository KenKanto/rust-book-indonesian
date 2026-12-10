## Shared-State Concurrency

Message passing adalah cara yang bagus untuk menangani concurrency, tapi bukan satu-satunya cara. Metode lain adalah dengan membiarkan beberapa thread mengakses data yang sama secara bersamaan. Perhatikan lagi bagian dari slogan dokumentasi bahasa Go ini: "Do not communicate by sharing memory."

Seperti apa communicating by sharing memory itu? Selain itu, kenapa para penggemar message passing menyarankan untuk tidak menggunakan memory sharing?

Dalam arti tertentu, channel di bahasa pemrograman apa pun mirip dengan single ownership karena begitu kamu memindahkan sebuah nilai ke dalam channel, kamu tidak boleh lagi menggunakan nilai itu. Shared-memory concurrency itu seperti multiple ownership: beberapa thread bisa mengakses lokasi memori yang sama pada saat yang bersamaan. Seperti yang kamu lihat di Bab 15, di mana smart pointer memungkinkan multiple ownership, multiple ownership bisa menambah kompleksitas karena pemilik-pemilik yang berbeda ini perlu dikelola. Sistem tipe dan aturan ownership Rust sangat membantu agar pengelolaan ini benar. Sebagai contoh, mari kita lihat mutex, salah satu concurrency primitive yang lebih umum untuk shared memory.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-mutexes-to-allow-access-to-data-from-one-thread-at-a-time"></a>

### Controlling Access with Mutexes

_Mutex_ adalah singkatan dari _mutual exclusion_, dalam arti mutex hanya mengizinkan satu thread untuk mengakses suatu data pada waktu tertentu. Untuk mengakses data di dalam mutex, sebuah thread harus terlebih dahulu memberi sinyal bahwa ia ingin mengakses dengan meminta untuk memperoleh lock milik mutex tersebut. _Lock_ adalah struktur data yang merupakan bagian dari mutex yang melacak siapa yang saat ini memiliki akses eksklusif ke data. Oleh karena itu, mutex digambarkan sebagai _guarding_ (menjaga) data yang dipegangnya melalui sistem penguncian.

Mutex punya reputasi sulit digunakan karena kamu harus mengingat dua aturan:

1. Kamu harus mencoba memperoleh lock sebelum menggunakan data.
2. Saat kamu selesai dengan data yang dijaga oleh mutex, kamu harus membuka lock data tersebut agar thread lain bisa memperoleh lock.

Untuk metafora dunia nyata tentang mutex, bayangkan sebuah diskusi panel di sebuah konferensi dengan hanya satu mikrofon. Sebelum seorang panelis bisa berbicara, mereka harus meminta atau memberi sinyal bahwa mereka ingin menggunakan mikrofon. Saat mereka mendapat mikrofon, mereka bisa berbicara selama yang mereka mau lalu menyerahkan mikrofon ke panelis berikutnya yang meminta untuk berbicara. Jika seorang panelis lupa menyerahkan mikrofon saat sudah selesai, tidak ada orang lain yang bisa berbicara. Jika pengelolaan mikrofon bersama ini salah, panel tidak akan berjalan sesuai rencana!

Pengelolaan mutex bisa sangat rumit untuk dilakukan dengan benar, itulah sebabnya banyak orang begitu antusias dengan channel. Namun, berkat sistem tipe dan aturan ownership Rust, kamu tidak bisa salah dalam melakukan locking dan unlocking.

#### The API of `Mutex<T>`

Sebagai contoh cara menggunakan mutex, mari kita mulai dengan menggunakan mutex dalam konteks single-threaded, seperti yang ditunjukkan pada Listing 16-12.

<Listing number="16-12" file-name="src/main.rs" caption="Exploring the API of `Mutex<T>` in a single-threaded context for simplicity">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-12/src/main.rs}}
```

</Listing>

Seperti banyak tipe lain, kita membuat `Mutex<T>` menggunakan associated function `new`. Untuk mengakses data di dalam mutex, kita menggunakan method `lock` untuk memperoleh lock. Pemanggilan ini akan memblokir thread saat ini sehingga ia tidak bisa melakukan pekerjaan apa pun sampai giliran kita untuk memegang lock.

Pemanggilan `lock` akan gagal jika thread lain yang memegang lock mengalami panic. Dalam kasus itu, tidak ada yang akan pernah bisa mendapatkan lock, jadi kita memilih untuk `unwrap` dan membuat thread ini panic jika kita berada dalam situasi tersebut.

Setelah kita memperoleh lock, kita bisa memperlakukan nilai kembaliannya, yang dalam kasus ini dinamai `num`, sebagai reference mutable ke data di dalamnya. Sistem tipe memastikan bahwa kita memperoleh lock sebelum menggunakan nilai di `m`. Tipe dari `m` adalah `Mutex<i32>`, bukan `i32`, jadi kita _harus_ memanggil `lock` untuk bisa menggunakan nilai `i32` tersebut. Kita tidak bisa lupa; sistem tipe tidak akan membiarkan kita mengakses `i32` di dalamnya jika tidak.

Pemanggilan `lock` mengembalikan tipe bernama `MutexGuard`, yang dibungkus dalam `LockResult` yang kita tangani dengan pemanggilan `unwrap`. Tipe `MutexGuard` mengimplementasikan `Deref` untuk menunjuk ke data di dalamnya; tipe ini juga memiliki implementasi `Drop` yang melepaskan lock secara otomatis saat sebuah `MutexGuard` keluar dari scope, yang terjadi di akhir scope dalam. Hasilnya, kita tidak berisiko lupa melepaskan lock dan memblokir mutex agar tidak bisa digunakan oleh thread lain karena pelepasan lock terjadi secara otomatis.

Setelah melepas lock, kita bisa mencetak nilai mutex dan melihat bahwa kita berhasil mengubah `i32` di dalamnya menjadi `6`.

<!-- Old headings. Do not remove or links may break. -->

<a id="sharing-a-mutext-between-multiple-threads"></a>

#### Shared Access to `Mutex<T>`

Sekarang mari kita coba membagikan sebuah nilai di antara beberapa thread menggunakan `Mutex<T>`. Kita akan membuat 10 thread dan membuat masing-masing menambah nilai counter sebesar 1, sehingga counter bergerak dari 0 ke 10. Contoh pada Listing 16-13 akan menghasilkan compiler error, dan kita akan menggunakan error itu untuk mempelajari lebih lanjut tentang penggunaan `Mutex<T>` dan bagaimana Rust membantu kita menggunakannya dengan benar.

<Listing number="16-13" file-name="src/main.rs" caption="Ten threads, each incrementing a counter guarded by a `Mutex<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-13/src/main.rs}}
```

</Listing>

Kita membuat variabel `counter` untuk menampung sebuah `i32` di dalam `Mutex<T>`, seperti yang kita lakukan pada Listing 16-12. Selanjutnya, kita membuat 10 thread dengan melakukan iterasi atas sebuah range angka. Kita menggunakan `thread::spawn` dan memberikan closure yang sama ke semua thread: closure yang memindahkan counter ke dalam thread, memperoleh lock pada `Mutex<T>` dengan memanggil method `lock`, lalu menambahkan 1 ke nilai di dalam mutex. Saat sebuah thread selesai menjalankan closure-nya, `num` akan keluar dari scope dan melepaskan lock sehingga thread lain bisa memperolehnya.

Di thread utama, kita mengumpulkan semua join handle. Kemudian, seperti yang kita lakukan pada Listing 16-2, kita memanggil `join` pada setiap handle untuk memastikan semua thread selesai. Pada titik itu, thread utama akan memperoleh lock dan mencetak hasil program ini.

Kita sudah mengisyaratkan bahwa contoh ini tidak akan compile. Sekarang mari kita cari tahu kenapa!

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-13/output.txt}}
```

Pesan error menyatakan bahwa nilai `counter` telah dipindahkan pada iterasi loop sebelumnya. Rust memberi tahu kita bahwa kita tidak bisa memindahkan ownership lock `counter` ke beberapa thread. Mari kita perbaiki compiler error ini dengan metode multiple-ownership yang kita bahas di Bab 15.

#### Multiple Ownership with Multiple Threads

Di Bab 15, kita memberikan sebuah nilai ke beberapa pemilik dengan menggunakan smart pointer `Rc<T>` untuk membuat nilai yang dihitung referensinya (reference-counted). Mari kita lakukan hal yang sama di sini dan lihat apa yang terjadi. Kita akan membungkus `Mutex<T>` di dalam `Rc<T>` pada Listing 16-14 dan meng-clone `Rc<T>` sebelum memindahkan ownership ke thread.

<Listing number="16-14" file-name="src/main.rs" caption="Attempting to use `Rc<T>` to allow multiple threads to own the `Mutex<T>`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-14/src/main.rs}}
```

</Listing>

Sekali lagi, kita compile dan mendapatkan... error yang berbeda! Compiler sedang mengajari kita banyak hal:

```console
{{#include ../listings/ch16-fearless-concurrency/listing-16-14/output.txt}}
```

Wah, pesan error itu sangat panjang! Berikut bagian penting yang perlu difokuskan: `` `Rc<Mutex<i32>>` cannot be sent between threads safely ``. Compiler juga memberi tahu kita alasannya: `` the trait `Send` is not implemented for `Rc<Mutex<i32>>` ``. Kita akan membahas `Send` di bagian berikutnya: Ini adalah salah satu trait yang memastikan bahwa tipe yang kita gunakan dengan thread memang dimaksudkan untuk digunakan dalam situasi concurrent.

Sayangnya, `Rc<T>` tidak aman untuk dibagikan antar thread. Saat `Rc<T>` mengelola reference count, ia menambah hitungan untuk setiap pemanggilan `clone` dan mengurangi hitungan saat setiap clone di-drop. Tapi ia tidak menggunakan concurrency primitive apa pun untuk memastikan bahwa perubahan pada hitungan tidak bisa disela oleh thread lain. Ini bisa menyebabkan hitungan yang salah—bug halus yang pada gilirannya bisa menyebabkan memory leak atau sebuah nilai di-drop sebelum kita selesai menggunakannya. Yang kita butuhkan adalah tipe yang persis seperti `Rc<T>`, tapi yang melakukan perubahan pada reference count dengan cara yang thread-safe.

#### Atomic Reference Counting with `Arc<T>`

Untungnya, `Arc<T>` _adalah_ tipe seperti `Rc<T>` yang aman digunakan dalam situasi concurrent. Huruf _a_ adalah singkatan dari _atomic_, artinya ini adalah tipe yang _atomically reference-counted_. Atomic adalah jenis tambahan dari concurrency primitive yang tidak akan kita bahas secara detail di sini: Lihat dokumentasi standard library untuk [`std::sync::atomic`][atomic]<!-- ignore --> untuk detail lebih lanjut. Pada titik ini, kamu hanya perlu tahu bahwa atomic bekerja seperti tipe primitif tapi aman untuk dibagikan antar thread.

Kamu mungkin lalu bertanya-tanya kenapa semua tipe primitif tidak atomic dan kenapa tipe-tipe standard library tidak diimplementasikan untuk menggunakan `Arc<T>` secara default. Alasannya adalah thread safety datang dengan penalti performa yang hanya ingin kamu bayar saat kamu benar-benar membutuhkannya. Jika kamu hanya melakukan operasi pada nilai-nilai di dalam satu thread, kodemu bisa berjalan lebih cepat jika tidak harus menegakkan jaminan yang diberikan atomic.

Mari kita kembali ke contoh kita: `Arc<T>` dan `Rc<T>` memiliki API yang sama, jadi kita perbaiki program kita dengan mengubah baris `use`, pemanggilan `new`, dan pemanggilan `clone`. Kode pada Listing 16-15 akhirnya akan compile dan berjalan.

<Listing number="16-15" file-name="src/main.rs" caption="Using an `Arc<T>` to wrap the `Mutex<T>` to be able to share ownership across multiple threads">

```rust
{{#rustdoc_include ../listings/ch16-fearless-concurrency/listing-16-15/src/main.rs}}
```

</Listing>

Kode ini akan mencetak yang berikut:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
Result: 10
```

Kita berhasil! Kita menghitung dari 0 sampai 10, yang mungkin tidak terlihat terlalu mengesankan, tapi ini mengajari kita banyak hal tentang `Mutex<T>` dan thread safety. Kamu juga bisa menggunakan struktur program ini untuk melakukan operasi yang lebih rumit daripada sekadar menambah counter. Dengan strategi ini, kamu bisa membagi sebuah perhitungan menjadi bagian-bagian independen, membagi bagian-bagian itu ke beberapa thread, lalu menggunakan `Mutex<T>` agar setiap thread memperbarui hasil akhir dengan bagiannya.

Perhatikan bahwa jika kamu melakukan operasi numerik sederhana, ada tipe yang lebih sederhana daripada tipe `Mutex<T>` yang disediakan oleh [`std::sync::atomic` module of the standard library][atomic]<!-- ignore -->. Tipe-tipe ini menyediakan akses atomic yang aman dan concurrent ke tipe primitif. Kita memilih menggunakan `Mutex<T>` dengan tipe primitif untuk contoh ini agar kita bisa berkonsentrasi pada cara kerja `Mutex<T>`.

<!-- Old headings. Do not remove or links may break. -->

<a id="similarities-between-refcelltrct-and-mutextarct"></a>

### Comparing `RefCell<T>`/`Rc<T>` and `Mutex<T>`/`Arc<T>`

Kamu mungkin menyadari bahwa `counter` bersifat immutable tapi kita bisa mendapatkan reference mutable ke nilai di dalamnya; ini berarti `Mutex<T>` menyediakan interior mutability, seperti yang dilakukan keluarga `Cell`. Dengan cara yang sama kita menggunakan `RefCell<T>` di Bab 15 untuk memungkinkan kita memutasi isi di dalam `Rc<T>`, kita menggunakan `Mutex<T>` untuk memutasi isi di dalam `Arc<T>`.

Detail lain yang perlu diperhatikan adalah Rust tidak bisa melindungimu dari segala jenis logic error saat kamu menggunakan `Mutex<T>`. Ingat dari Bab 15 bahwa menggunakan `Rc<T>` membawa risiko menciptakan reference cycle, di mana dua nilai `Rc<T>` saling merujuk, menyebabkan memory leak. Serupa dengan itu, `Mutex<T>` membawa risiko menciptakan _deadlock_. Ini terjadi ketika sebuah operasi perlu mengunci dua resource dan dua thread masing-masing telah memperoleh salah satu lock, membuat mereka saling menunggu selamanya. Jika kamu tertarik dengan deadlock, coba buat program Rust yang mengalami deadlock; lalu, teliti strategi mitigasi deadlock untuk mutex dalam bahasa apa pun dan coba implementasikan di Rust. Dokumentasi API standard library untuk `Mutex<T>` dan `MutexGuard` menawarkan informasi yang berguna.

Kita akan menutup bab ini dengan membahas trait `Send` dan `Sync` serta bagaimana kita bisa menggunakannya dengan tipe kustom.

[atomic]: ../std/sync/atomic/index.html
