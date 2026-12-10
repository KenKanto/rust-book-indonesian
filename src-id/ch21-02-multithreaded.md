<!-- Old headings. Do not remove or links may break. -->

<a id="turning-our-single-threaded-server-into-a-multithreaded-server"></a>
<a id="from-single-threaded-to-multithreaded-server"></a>

## Dari Server Single-Threaded ke Multithreaded

Saat ini, server akan memproses setiap request secara bergantian, artinya server tidak akan memproses koneksi kedua sampai koneksi pertama selesai diproses. Jika server menerima semakin banyak request, eksekusi serial ini akan semakin tidak optimal. Jika server menerima request yang butuh waktu lama untuk diproses, request berikutnya harus menunggu sampai request yang lama selesai, bahkan jika request baru tersebut bisa diproses dengan cepat. Kita perlu memperbaiki ini, tapi pertama-tama kita akan lihat masalahnya secara langsung.

<!-- Old headings. Do not remove or links may break. -->

<a id="simulating-a-slow-request-in-the-current-server-implementation"></a>

### Mensimulasikan Request yang Lambat

Kita akan melihat bagaimana request yang diproses dengan lambat bisa memengaruhi request lain yang dibuat ke implementasi server kita saat ini. Listing 21-10 mengimplementasikan penanganan request ke _/sleep_ dengan respons lambat yang disimulasikan, yang akan membuat server tidur selama lima detik sebelum merespons.

<Listing number="21-10" file-name="src/main.rs" caption="Mensimulasikan request yang lambat dengan tidur selama lima detik">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-10/src/main.rs:here}}
```

</Listing>

Kita beralih dari `if` ke `match` sekarang karena kita punya tiga kasus. Kita perlu secara eksplisit melakukan match pada slice dari `request_line` untuk pattern-match terhadap nilai string literal; `match` tidak melakukan referencing dan dereferencing otomatis, seperti yang dilakukan method equality.

Arm pertama sama dengan blok `if` dari Listing 21-9. Arm kedua mencocokkan request ke _/sleep_. Ketika request itu diterima, server akan tidur selama lima detik sebelum merender halaman HTML yang sukses. Arm ketiga sama dengan blok `else` dari Listing 21-9.

Kamu bisa melihat betapa primitifnya server kita: Library sungguhan akan menangani pengenalan multiple request dengan cara yang jauh lebih ringkas!

Jalankan server menggunakan `cargo run`. Lalu, buka dua jendela browser: satu untuk _http://127.0.0.1:7878_ dan yang lain untuk _http://127.0.0.1:7878/sleep_. Jika kamu memasukkan URI _/_ beberapa kali, seperti sebelumnya, kamu akan melihatnya merespons dengan cepat. Tapi jika kamu memasukkan _/sleep_ lalu memuat _/_, kamu akan melihat bahwa _/_ menunggu sampai `sleep` selesai tidur selama lima detik penuh sebelum memuat.

Ada banyak teknik yang bisa kita gunakan untuk menghindari request menumpuk di belakang request yang lambat, termasuk menggunakan async seperti yang kita lakukan di Bab 17; yang akan kita implementasikan adalah thread pool.

### Meningkatkan Throughput dengan Thread Pool

Sebuah _thread pool_ adalah sekelompok thread yang sudah di-spawn dan siap menunggu untuk menangani sebuah task. Ketika program menerima task baru, program menugaskan salah satu thread di pool untuk task tersebut, dan thread itu akan memproses task tersebut. Thread yang tersisa di pool tersedia untuk menangani task lain yang masuk saat thread pertama sedang memproses. Ketika thread pertama selesai memproses task-nya, thread itu dikembalikan ke pool thread yang idle, siap menangani task baru. Thread pool memungkinkan kamu memproses koneksi secara bersamaan, meningkatkan throughput server kamu.

Kita akan membatasi jumlah thread di pool ke angka yang kecil untuk melindungi kita dari serangan DoS; jika program kita membuat thread baru untuk setiap request yang masuk, seseorang yang membuat 10 juta request ke server kita bisa membuat kekacauan dengan menghabiskan semua resource server kita dan membuat pemrosesan request berhenti total.

Jadi, daripada melakukan spawn thread tanpa batas, kita akan memiliki jumlah thread tetap yang menunggu di pool. Request yang masuk dikirim ke pool untuk diproses. Pool akan memelihara sebuah queue berisi request yang masuk. Setiap thread di pool akan mengambil satu request dari queue ini, menangani request tersebut, lalu meminta request lain dari queue. Dengan desain ini, kita bisa memproses hingga _`N`_ request secara bersamaan, di mana _`N`_ adalah jumlah thread. Jika setiap thread sedang merespons request yang berjalan lama, request berikutnya masih bisa menumpuk di queue, tapi kita sudah meningkatkan jumlah request berjalan lama yang bisa kita tangani sebelum mencapai titik itu.

Teknik ini hanyalah salah satu dari banyak cara untuk meningkatkan throughput sebuah web server. Opsi lain yang mungkin ingin kamu eksplorasi adalah model fork/join, model async I/O single-threaded, dan model async I/O multithreaded. Jika kamu tertarik dengan topik ini, kamu bisa membaca lebih lanjut tentang solusi lain dan mencoba mengimplementasikannya; dengan bahasa low-level seperti Rust, semua opsi ini memungkinkan.

Sebelum kita mulai mengimplementasikan thread pool, mari kita bicarakan bagaimana penggunaan pool seharusnya terlihat. Ketika kamu mencoba mendesain kode, menulis client interface terlebih dahulu bisa membantu memandu desain kamu. Tulis API dari kode sehingga terstruktur sesuai cara kamu ingin memanggilnya; lalu, implementasikan fungsionalitas di dalam struktur tersebut, bukan mengimplementasikan fungsionalitas lalu mendesain public API.

Mirip dengan bagaimana kita menggunakan test-driven development di proyek pada Bab 12, kita akan menggunakan compiler-driven development di sini. Kita akan menulis kode yang memanggil fungsi yang kita inginkan, lalu kita akan melihat error dari compiler untuk menentukan apa yang harus kita ubah selanjutnya agar kode bisa bekerja. Namun, sebelum itu, kita akan mengeksplorasi teknik yang tidak akan kita gunakan sebagai titik awal.

<!-- Old headings. Do not remove or links may break. -->

<a id="code-structure-if-we-could-spawn-a-thread-for-each-request"></a>

#### Melakukan Spawn Thread untuk Setiap Request

Pertama, mari kita eksplorasi bagaimana kode kita mungkin terlihat jika ia benar-benar membuat thread baru untuk setiap koneksi. Seperti yang disebutkan sebelumnya, ini bukan rencana akhir kita karena masalah dengan potensi melakukan spawn jumlah thread yang tidak terbatas, tapi ini adalah titik awal untuk mendapatkan server multithreaded yang berfungsi terlebih dahulu. Kemudian, kita akan menambahkan thread pool sebagai peningkatan, dan membandingkan kedua solusi akan lebih mudah.

Listing 21-11 menunjukkan perubahan yang perlu dilakukan pada `main` untuk melakukan spawn thread baru guna menangani setiap stream di dalam loop `for`.

<Listing number="21-11" file-name="src/main.rs" caption="Melakukan spawn thread baru untuk setiap stream">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-11/src/main.rs:here}}
```

</Listing>

Seperti yang kamu pelajari di Bab 16, `thread::spawn` akan membuat thread baru lalu menjalankan kode di dalam closure pada thread baru tersebut. Jika kamu menjalankan kode ini dan memuat _/sleep_ di browser kamu, lalu _/_ di dua tab browser lainnya, kamu memang akan melihat bahwa request ke _/_ tidak harus menunggu _/sleep_ selesai. Namun, seperti yang kita sebutkan, ini pada akhirnya akan membebani sistem karena kamu akan membuat thread baru tanpa batas apa pun.

Kamu mungkin juga ingat dari Bab 17 bahwa inilah jenis situasi di mana async dan await benar-benar bersinar! Ingatlah hal itu saat kita membangun thread pool dan pikirkan bagaimana hal-hal akan terlihat berbeda atau sama dengan async.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-similar-interface-for-a-finite-number-of-threads"></a>

#### Membuat Jumlah Thread yang Terbatas

Kita ingin thread pool kita bekerja dengan cara yang serupa dan familiar sehingga beralih dari thread ke thread pool tidak memerlukan perubahan besar pada kode yang menggunakan API kita. Listing 21-12 menunjukkan interface hipotetis untuk struct `ThreadPool` yang ingin kita gunakan sebagai pengganti `thread::spawn`.

<Listing number="21-12" file-name="src/main.rs" caption="Interface `ThreadPool` ideal kita">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-12/src/main.rs:here}}
```

</Listing>

Kita menggunakan `ThreadPool::new` untuk membuat thread pool baru dengan jumlah thread yang bisa dikonfigurasi, dalam hal ini empat. Lalu, di dalam loop `for`, `pool.execute` memiliki interface yang mirip dengan `thread::spawn` karena ia menerima closure yang harus dijalankan oleh pool untuk setiap stream. Kita perlu mengimplementasikan `pool.execute` sehingga ia menerima closure tersebut dan memberikannya ke thread di pool untuk dijalankan. Kode ini belum akan compile, tapi kita akan mencobanya agar compiler bisa memandu kita dalam memperbaikinya.

<!-- Old headings. Do not remove or links may break. -->

<a id="building-the-threadpool-struct-using-compiler-driven-development"></a>

#### Membangun `ThreadPool` Menggunakan Compiler-Driven Development

Lakukan perubahan pada Listing 21-12 di _src/main.rs_, lalu mari kita gunakan error compiler dari `cargo check` untuk memandu pengembangan kita. Berikut adalah error pertama yang kita dapatkan:

```console
{{#include ../listings/ch21-web-server/listing-21-12/output.txt}}
```

Bagus! Error ini memberitahu kita bahwa kita memerlukan tipe atau module `ThreadPool`, jadi kita akan membuatnya sekarang. Implementasi `ThreadPool` kita akan independen dari jenis pekerjaan yang dilakukan web server kita. Jadi, mari kita ubah crate `hello` dari binary crate menjadi library crate untuk menampung implementasi `ThreadPool` kita. Setelah kita beralih ke library crate, kita juga bisa menggunakan library thread pool terpisah untuk pekerjaan apa pun yang ingin kita lakukan menggunakan thread pool, bukan hanya untuk melayani web request.

Buat file _src/lib.rs_ yang berisi berikut ini, yang merupakan definisi paling sederhana dari struct `ThreadPool` yang bisa kita miliki untuk saat ini:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/lib.rs}}
```

</Listing>


Lalu, edit file _main.rs_ untuk membawa `ThreadPool` ke scope dari library crate dengan menambahkan kode berikut di bagian atas _src/main.rs_:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/src/main.rs:here}}
```

</Listing>

Kode ini masih belum akan bekerja, tapi mari kita periksa lagi untuk mendapatkan error berikutnya yang perlu kita tangani:

```console
{{#include ../listings/ch21-web-server/no-listing-01-define-threadpool-struct/output.txt}}
```

Error ini menunjukkan bahwa selanjutnya kita perlu membuat associated function bernama `new` untuk `ThreadPool`. Kita juga tahu bahwa `new` perlu memiliki satu parameter yang bisa menerima `4` sebagai argumen dan harus mengembalikan instance `ThreadPool`. Mari kita implementasikan fungsi `new` paling sederhana yang akan memiliki karakteristik tersebut:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/src/lib.rs}}
```

</Listing>

Kita memilih `usize` sebagai tipe parameter `size` karena kita tahu bahwa jumlah thread negatif tidak masuk akal. Kita juga tahu kita akan menggunakan `4` ini sebagai jumlah elemen dalam sebuah collection thread, yang memang kegunaan tipe `usize`, seperti yang dibahas di bagian [“Integer Types”][integer-types]<!--
ignore --> di Bab 3.

Mari kita periksa kodenya lagi:

```console
{{#include ../listings/ch21-web-server/no-listing-02-impl-threadpool-new/output.txt}}
```

Sekarang error terjadi karena kita tidak memiliki method `execute` pada `ThreadPool`. Ingat dari bagian [“Creating a Finite Number of
Threads”](#creating-a-finite-number-of-threads)<!-- ignore --> bahwa kita memutuskan thread pool kita harus memiliki interface yang mirip dengan `thread::spawn`. Selain itu, kita akan mengimplementasikan fungsi `execute` sehingga ia menerima closure yang diberikan dan memberikannya ke thread idle di pool untuk dijalankan.

Kita akan mendefinisikan method `execute` pada `ThreadPool` untuk menerima closure sebagai parameter. Ingat dari [“Moving Captured Values Out of
Closures”][moving-out-of-closures]<!-- ignore --> di Bab 13 bahwa kita bisa menerima closure sebagai parameter dengan tiga trait berbeda: `Fn`, `FnMut`, dan `FnOnce`. Kita perlu memutuskan jenis closure mana yang akan digunakan di sini. Kita tahu kita pada akhirnya akan melakukan sesuatu yang mirip dengan implementasi `thread::spawn` di standard library, jadi kita bisa melihat bound apa yang dimiliki signature `thread::spawn` pada parameternya. Dokumentasinya menunjukkan kepada kita berikut ini:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

Type parameter `F` adalah yang kita perhatikan di sini; type parameter `T` berkaitan dengan return value, dan kita tidak memperhatikannya. Kita bisa melihat bahwa `spawn` menggunakan `FnOnce` sebagai trait bound pada `F`. Ini mungkin juga yang kita inginkan, karena kita pada akhirnya akan meneruskan argumen yang kita dapatkan di `execute` ke `spawn`. Kita bisa lebih yakin lagi bahwa `FnOnce` adalah trait yang ingin kita gunakan karena thread untuk menjalankan sebuah request hanya akan mengeksekusi closure request tersebut satu kali, yang cocok dengan `Once` dalam `FnOnce`.

Type parameter `F` juga memiliki trait bound `Send` dan lifetime bound `'static`, yang berguna dalam situasi kita: Kita memerlukan `Send` untuk mentransfer closure dari satu thread ke thread lain dan `'static` karena kita tidak tahu berapa lama thread akan memakan waktu untuk mengeksekusi. Mari kita buat method `execute` pada `ThreadPool` yang akan menerima parameter generic bertipe `F` dengan bound tersebut:

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-03-define-execute/src/lib.rs:here}}
```

</Listing>

Kita masih menggunakan `()` setelah `FnOnce` karena `FnOnce` ini merepresentasikan closure yang tidak menerima parameter dan mengembalikan unit type `()`. Sama seperti definisi fungsi, return type bisa dihilangkan dari signature, tapi meskipun kita tidak memiliki parameter, kita tetap memerlukan tanda kurung.

Sekali lagi, ini adalah implementasi paling sederhana dari method `execute`: Ia tidak melakukan apa-apa, tapi kita hanya mencoba membuat kode kita compile. Mari kita periksa lagi:

```console
{{#include ../listings/ch21-web-server/no-listing-03-define-execute/output.txt}}
```

Kode ini compile! Tapi perhatikan bahwa jika kamu mencoba `cargo run` dan membuat request di browser, kamu akan melihat error di browser yang kita lihat di awal bab ini. Library kita belum benar-benar memanggil closure yang diteruskan ke `execute`!

> Catatan: Sebuah pepatah yang mungkin kamu dengar tentang bahasa dengan compiler yang ketat, seperti Haskell dan Rust, adalah "Jika kodenya compile, ia bekerja." Tapi pepatah ini tidak selalu benar. Proyek kita compile, tapi ia sama sekali tidak melakukan apa-apa! Jika kita sedang membangun proyek yang nyata dan lengkap, ini adalah waktu yang tepat untuk mulai menulis unit test untuk memeriksa bahwa kode tersebut compile _dan_ memiliki perilaku yang kita inginkan.

Pertimbangkan: Apa yang akan berbeda di sini jika kita akan mengeksekusi sebuah future alih-alih closure?

#### Memvalidasi Jumlah Thread di `new`

Kita tidak melakukan apa pun dengan parameter pada `new` dan `execute`. Mari kita implementasikan body dari fungsi-fungsi ini dengan perilaku yang kita inginkan. Sebagai permulaan, mari kita pikirkan tentang `new`. Sebelumnya kita memilih tipe unsigned untuk parameter `size` karena pool dengan jumlah thread negatif tidak masuk akal. Namun, pool dengan nol thread juga tidak masuk akal, padahal nol adalah nilai `usize` yang sepenuhnya valid. Kita akan menambahkan kode untuk memeriksa bahwa `size` lebih besar dari nol sebelum kita mengembalikan instance `ThreadPool`, dan kita akan membuat program panic jika menerima nol dengan menggunakan macro `assert!`, seperti yang ditunjukkan pada Listing 21-13.

<Listing number="21-13" file-name="src/lib.rs" caption="Mengimplementasikan `ThreadPool::new` untuk panic jika `size` bernilai nol">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-13/src/lib.rs:here}}
```

</Listing>

Kita juga telah menambahkan beberapa dokumentasi untuk `ThreadPool` kita dengan doc comment. Perhatikan bahwa kita mengikuti praktik dokumentasi yang baik dengan menambahkan bagian yang menyebutkan situasi di mana fungsi kita bisa panic, seperti yang dibahas di Bab 14. Coba jalankan `cargo doc --open` dan klik struct `ThreadPool` untuk melihat bagaimana dokumentasi yang dihasilkan untuk `new` terlihat!

Daripada menambahkan macro `assert!` seperti yang kita lakukan di sini, kita bisa mengubah `new` menjadi `build` dan mengembalikan `Result` seperti yang kita lakukan dengan `Config::build` di proyek I/O pada Listing 12-9. Tapi kita telah memutuskan dalam kasus ini bahwa mencoba membuat thread pool tanpa thread apa pun seharusnya menjadi error yang tidak bisa dipulihkan. Jika kamu merasa tertantang, coba tulis fungsi bernama `build` dengan signature berikut untuk dibandingkan dengan fungsi `new`:

```rust,ignore
pub fn build(size: usize) -> Result<ThreadPool, PoolCreationError> {
```

#### Membuat Ruang untuk Menyimpan Thread

Sekarang kita memiliki cara untuk mengetahui bahwa kita memiliki jumlah thread yang valid untuk disimpan di pool, kita bisa membuat thread-thread tersebut dan menyimpannya di struct `ThreadPool` sebelum mengembalikan struct tersebut. Tapi bagaimana kita "menyimpan" sebuah thread? Mari kita lihat lagi signature `thread::spawn`:

```rust,ignore
pub fn spawn<F, T>(f: F) -> JoinHandle<T>
    where
        F: FnOnce() -> T,
        F: Send + 'static,
        T: Send + 'static,
```

Fungsi `spawn` mengembalikan `JoinHandle<T>`, di mana `T` adalah tipe yang dikembalikan oleh closure. Mari kita coba menggunakan `JoinHandle` juga dan lihat apa yang terjadi. Dalam kasus kita, closure yang kita teruskan ke thread pool akan menangani koneksi dan tidak mengembalikan apa pun, jadi `T` akan menjadi unit type `()`.

Kode pada Listing 21-14 akan compile, tapi ia belum membuat thread apa pun. Kita telah mengubah definisi `ThreadPool` untuk menampung sebuah vector berisi instance `thread::JoinHandle<()>`, menginisialisasi vector tersebut dengan kapasitas `size`, menyiapkan loop `for` yang akan menjalankan beberapa kode untuk membuat thread, dan mengembalikan instance `ThreadPool` yang menampungnya.

<Listing number="21-14" file-name="src/lib.rs" caption="Membuat vector untuk `ThreadPool` guna menampung thread">

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-14/src/lib.rs:here}}
```

</Listing>

Kita telah membawa `std::thread` ke scope di library crate karena kita menggunakan `thread::JoinHandle` sebagai tipe item di vector dalam `ThreadPool`.

Setelah ukuran yang valid diterima, `ThreadPool` kita membuat vector baru yang bisa menampung `size` item. Fungsi `with_capacity` melakukan tugas yang sama dengan `Vec::new` tapi dengan perbedaan penting: Ia melakukan pre-alokasi ruang di vector. Karena kita tahu kita perlu menyimpan `size` elemen di vector, melakukan alokasi ini di awal sedikit lebih efisien daripada menggunakan `Vec::new`, yang mengubah ukurannya sendiri saat elemen dimasukkan.

Ketika kamu menjalankan `cargo check` lagi, ia seharusnya berhasil.

<!-- Old headings. Do not remove or links may break. -->
<a id ="a-worker-struct-responsible-for-sending-code-from-the-threadpool-to-a-thread"></a>

#### Mengirim Kode dari `ThreadPool` ke Thread

Kita meninggalkan komentar di loop `for` pada Listing 21-14 mengenai pembuatan thread. Di sini, kita akan melihat bagaimana kita benar-benar membuat thread. Standard library menyediakan `thread::spawn` sebagai cara untuk membuat thread, dan `thread::spawn` mengharapkan mendapatkan beberapa kode yang harus dijalankan thread segera setelah thread dibuat. Namun, dalam kasus kita, kita ingin membuat thread dan membuat mereka _menunggu_ kode yang akan kita kirim nanti. Implementasi thread di standard library tidak menyertakan cara apa pun untuk melakukan itu; kita harus mengimplementasikannya secara manual.

Kita akan mengimplementasikan perilaku ini dengan memperkenalkan struktur data baru antara `ThreadPool` dan thread yang akan mengelola perilaku baru ini. Kita akan menyebut struktur data ini _Worker_, yang merupakan istilah umum dalam implementasi pooling. `Worker` mengambil kode yang perlu dijalankan dan menjalankan kode tersebut di thread-nya.

Bayangkan orang-orang yang bekerja di dapur sebuah restoran: Para worker menunggu sampai pesanan datang dari pelanggan, lalu mereka bertanggung jawab untuk mengambil pesanan tersebut dan memenuhinya.

Daripada menyimpan vector berisi instance `JoinHandle<()>` di thread pool, kita akan menyimpan instance dari struct `Worker`. Setiap `Worker` akan menyimpan satu instance `JoinHandle<()>`. Lalu, kita akan mengimplementasikan method pada `Worker` yang akan menerima closure berisi kode untuk dijalankan dan mengirimkannya ke thread yang sudah berjalan untuk dieksekusi. Kita juga akan memberikan setiap `Worker` sebuah `id` sehingga kita bisa membedakan antara instance `Worker` yang berbeda di pool saat logging atau debugging.

Berikut adalah proses baru yang akan terjadi ketika kita membuat `ThreadPool`. Kita akan mengimplementasikan kode yang mengirim closure ke thread setelah kita menyiapkan `Worker` dengan cara ini:

1. Definisikan struct `Worker` yang menampung `id` dan `JoinHandle<()>`.
2. Ubah `ThreadPool` untuk menampung vector berisi instance `Worker`.
3. Definisikan fungsi `Worker::new` yang menerima nomor `id` dan mengembalikan instance `Worker` yang menampung `id` dan thread yang di-spawn dengan closure kosong.
4. Di `ThreadPool::new`, gunakan counter loop `for` untuk menghasilkan `id`, buat `Worker` baru dengan `id` tersebut, dan simpan `Worker` di vector.

Jika kamu siap untuk tantangan, coba implementasikan perubahan-perubahan ini sendiri sebelum melihat kode pada Listing 21-15.

Siap? Berikut adalah Listing 21-15 dengan salah satu cara untuk melakukan modifikasi sebelumnya.

<Listing number="21-15" file-name="src/lib.rs" caption="Memodifikasi `ThreadPool` untuk menampung instance `Worker` alih-alih menampung thread secara langsung">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-15/src/lib.rs:here}}
```

</Listing>

Kita telah mengubah nama field pada `ThreadPool` dari `threads` menjadi `workers` karena sekarang ia menampung instance `Worker` alih-alih instance `JoinHandle<()>`. Kita menggunakan counter di loop `for` sebagai argumen untuk `Worker::new`, dan kita menyimpan setiap `Worker` baru di vector bernama `workers`.

Kode eksternal (seperti server kita di _src/main.rs_) tidak perlu mengetahui detail implementasi mengenai penggunaan struct `Worker` di dalam `ThreadPool`, jadi kita membuat struct `Worker` dan fungsi `new`-nya menjadi private. Fungsi `Worker::new` menggunakan `id` yang kita berikan dan menyimpan instance `JoinHandle<()>` yang dibuat dengan melakukan spawn thread baru menggunakan closure kosong.

> Catatan: Jika sistem operasi tidak bisa membuat thread karena resource sistem tidak cukup, `thread::spawn` akan panic. Itu akan menyebabkan seluruh server kita panic, meskipun pembuatan beberapa thread mungkin berhasil. Untuk kesederhanaan, perilaku ini tidak masalah, tapi dalam implementasi thread pool untuk production, kamu mungkin ingin menggunakan [`std::thread::Builder`][builder]<!-- ignore --> dan method [`spawn`][builder-spawn]<!-- ignore -->-nya yang mengembalikan `Result` sebagai gantinya.

Kode ini akan compile dan akan menyimpan jumlah instance `Worker` yang kita tentukan sebagai argumen ke `ThreadPool::new`. Tapi kita _masih_ belum memproses closure yang kita dapatkan di `execute`. Mari kita lihat bagaimana melakukannya selanjutnya.

#### Mengirim Request ke Thread melalui Channel

Masalah berikutnya yang akan kita tangani adalah bahwa closure yang diberikan ke `thread::spawn` sama sekali tidak melakukan apa-apa. Saat ini, kita mendapatkan closure yang ingin kita eksekusi di method `execute`. Tapi kita perlu memberikan `thread::spawn` sebuah closure untuk dijalankan ketika kita membuat setiap `Worker` selama pembuatan `ThreadPool`.

Kita ingin struct `Worker` yang baru saja kita buat untuk mengambil kode yang akan dijalankan dari sebuah queue yang dipegang di `ThreadPool` dan mengirim kode tersebut ke thread-nya untuk dijalankan.

Channel yang kita pelajari di Bab 16—cara sederhana untuk berkomunikasi antara dua thread—akan sempurna untuk kasus penggunaan ini. Kita akan menggunakan channel untuk berfungsi sebagai queue job, dan `execute` akan mengirim job dari `ThreadPool` ke instance `Worker`, yang akan mengirim job tersebut ke thread-nya. Berikut adalah rencananya:

1. `ThreadPool` akan membuat channel dan memegang sender.
2. Setiap `Worker` akan memegang receiver.
3. Kita akan membuat struct `Job` baru yang akan menampung closure yang ingin kita kirim melalui channel.
4. Method `execute` akan mengirim job yang ingin dieksekusi melalui sender.
5. Di thread-nya, `Worker` akan melakukan loop pada receiver-nya dan mengeksekusi closure dari job apa pun yang diterimanya.

Mari kita mulai dengan membuat channel di `ThreadPool::new` dan memegang sender di instance `ThreadPool`, seperti yang ditunjukkan pada Listing 21-16. Struct `Job` tidak menampung apa pun untuk saat ini tapi akan menjadi tipe item yang kita kirim melalui channel.

<Listing number="21-16" file-name="src/lib.rs" caption="Memodifikasi `ThreadPool` untuk menyimpan sender dari channel yang mentransmisikan instance `Job`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-16/src/lib.rs:here}}
```

</Listing>

Di `ThreadPool::new`, kita membuat channel baru kita dan membuat pool memegang sender. Ini akan berhasil compile.

Mari kita coba meneruskan receiver dari channel ke setiap `Worker` saat thread pool membuat channel. Kita tahu kita ingin menggunakan receiver di thread yang di-spawn oleh instance `Worker`, jadi kita akan mereferensikan parameter `receiver` di dalam closure. Kode pada Listing 21-17 belum akan compile.

<Listing number="21-17" file-name="src/lib.rs" caption="Meneruskan receiver ke setiap `Worker`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-17/src/lib.rs:here}}
```

</Listing>

Kita telah membuat beberapa perubahan kecil dan sederhana: Kita meneruskan receiver ke `Worker::new`, lalu kita menggunakannya di dalam closure.

Ketika kita mencoba memeriksa kode ini, kita mendapatkan error ini:

```console
{{#include ../listings/ch21-web-server/listing-21-17/output.txt}}
```

Kode ini mencoba meneruskan `receiver` ke beberapa instance `Worker`. Ini tidak akan bekerja, seperti yang kamu ingat dari Bab 16: Implementasi channel yang disediakan Rust adalah multiple _producer_, single _consumer_. Ini berarti kita tidak bisa hanya meng-clone ujung consuming dari channel untuk memperbaiki kode ini. Kita juga tidak ingin mengirim pesan beberapa kali ke beberapa consumer; kita ingin satu daftar pesan dengan beberapa instance `Worker` sehingga setiap pesan diproses sekali.

Selain itu, mengambil job dari queue channel melibatkan mutasi `receiver`, jadi thread-thread memerlukan cara yang aman untuk berbagi dan memodifikasi `receiver`; jika tidak, kita mungkin mendapatkan race condition (seperti yang dibahas di Bab 16).

Ingat kembali smart pointer yang thread-safe yang dibahas di Bab 16: Untuk berbagi ownership di beberapa thread dan memungkinkan thread-thread memodifikasi nilai, kita perlu menggunakan `Arc<Mutex<T>>`. Tipe `Arc` akan memungkinkan beberapa instance `Worker` memiliki receiver, dan `Mutex` akan memastikan bahwa hanya satu `Worker` yang mendapatkan job dari receiver pada satu waktu. Listing 21-18 menunjukkan perubahan yang perlu kita lakukan.

<Listing number="21-18" file-name="src/lib.rs" caption="Berbagi receiver di antara instance `Worker` menggunakan `Arc` dan `Mutex`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-18/src/lib.rs:here}}
```

</Listing>

Di `ThreadPool::new`, kita menaruh receiver di dalam `Arc` dan `Mutex`. Untuk setiap `Worker` baru, kita meng-clone `Arc` untuk menaikkan reference count sehingga instance `Worker` bisa berbagi ownership dari receiver.

Dengan perubahan ini, kode compile! Kita semakin dekat!

#### Mengimplementasikan Method `execute`

Akhirnya mari kita implementasikan method `execute` pada `ThreadPool`. Kita juga akan mengubah `Job` dari struct menjadi type alias untuk trait object yang menampung tipe closure yang diterima `execute`. Seperti yang dibahas di bagian [“Type Synonyms and Type
Aliases”][type-aliases]<!-- ignore --> di Bab 20, type alias memungkinkan kita membuat tipe yang panjang menjadi lebih pendek agar mudah digunakan. Lihat Listing 21-19.

<Listing number="21-19" file-name="src/lib.rs" caption="Membuat type alias `Job` untuk `Box` yang menampung setiap closure lalu mengirim job melalui channel">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-19/src/lib.rs:here}}
```

</Listing>

Setelah membuat instance `Job` baru menggunakan closure yang kita dapatkan di `execute`, kita mengirim job tersebut melalui ujung pengirim dari channel. Kita memanggil `unwrap` pada `send` untuk kasus jika pengiriman gagal. Ini mungkin terjadi jika, misalnya, kita menghentikan semua thread kita dari eksekusi, yang berarti ujung penerima telah berhenti menerima pesan baru. Saat ini, kita tidak bisa menghentikan thread kita dari eksekusi: Thread kita terus mengeksekusi selama pool ada. Alasan kita menggunakan `unwrap` adalah karena kita tahu kasus kegagalan tidak akan terjadi, tapi compiler tidak mengetahuinya.

Tapi kita belum selesai! Di `Worker`, closure kita yang diteruskan ke `thread::spawn` masih hanya _mereferensikan_ ujung penerima dari channel. Sebaliknya, kita perlu closure untuk melakukan loop selamanya, meminta job dari ujung penerima channel dan menjalankan job tersebut ketika mendapatkannya. Mari kita lakukan perubahan yang ditunjukkan pada Listing 21-20 pada `Worker::new`.

<Listing number="21-20" file-name="src/lib.rs" caption="Menerima dan mengeksekusi job di thread instance `Worker`">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-20/src/lib.rs:here}}
```

</Listing>

Di sini, pertama kita memanggil `lock` pada `receiver` untuk memperoleh mutex, lalu kita memanggil `unwrap` untuk panic pada error apa pun. Memperoleh lock mungkin gagal jika mutex dalam keadaan _poisoned_, yang bisa terjadi jika beberapa thread lain panic saat memegang lock alih-alih melepaskan lock. Dalam situasi ini, memanggil `unwrap` untuk membuat thread ini panic adalah tindakan yang tepat. Silakan ubah `unwrap` ini menjadi `expect` dengan pesan error yang bermakna bagi kamu.

Jika kita mendapatkan lock pada mutex, kita memanggil `recv` untuk menerima `Job` dari channel. `unwrap` terakhir melewati error apa pun di sini juga, yang mungkin terjadi jika thread yang memegang sender telah dimatikan, mirip dengan bagaimana method `send` mengembalikan `Err` jika receiver dimatikan.

Panggilan ke `recv` memblokir, jadi jika belum ada job, thread saat ini akan menunggu sampai job tersedia. `Mutex<T>` memastikan bahwa hanya satu thread `Worker` pada satu waktu yang mencoba meminta job.

Thread pool kita sekarang dalam keadaan berfungsi! Coba `cargo run` dan buat beberapa request:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-20
cargo run
make some requests to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
warning: field `workers` is never read
 --> src/lib.rs:7:5
  |
6 | pub struct ThreadPool {
  |            ---------- field in this struct
7 |     workers: Vec<Worker>,
  |     ^^^^^^^
  |
  = note: `#[warn(dead_code)]` on by default

warning: fields `id` and `thread` are never read
  --> src/lib.rs:48:5
   |
47 | struct Worker {
   |        ------ fields in this struct
48 |     id: usize,
   |     ^^
49 |     thread: thread::JoinHandle<()>,
   |     ^^^^^^

warning: `hello` (lib) generated 2 warnings
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 4.91s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
Worker 1 got a job; executing.
Worker 3 got a job; executing.
Worker 0 got a job; executing.
Worker 2 got a job; executing.
```

Sukses! Kita sekarang memiliki thread pool yang mengeksekusi koneksi secara asinkron. Tidak pernah ada lebih dari empat thread yang dibuat, jadi sistem kita tidak akan kelebihan beban jika server menerima banyak request. Jika kita membuat request ke _/sleep_, server akan bisa melayani request lain dengan menjalankannya di thread lain.

> Catatan: Jika kamu membuka _/sleep_ di beberapa jendela browser secara bersamaan, mereka mungkin memuat satu per satu dalam interval lima detik. Beberapa web browser mengeksekusi beberapa instance dari request yang sama secara berurutan karena alasan caching. Keterbatasan ini bukan disebabkan oleh web server kita.

Ini adalah waktu yang tepat untuk berhenti sejenak dan mempertimbangkan bagaimana kode pada Listing 21-18, 21-19, dan 21-20 akan berbeda jika kita menggunakan future alih-alih closure untuk pekerjaan yang harus dilakukan. Tipe apa yang akan berubah? Bagaimana signature method-nya akan berbeda, jika memang berbeda? Bagian kode mana yang akan tetap sama?

Setelah mempelajari tentang loop `while let` di Bab 17 dan Bab 19, kamu mungkin bertanya-tanya mengapa kita tidak menulis kode thread `Worker` seperti yang ditunjukkan pada Listing 21-21.

<Listing number="21-21" file-name="src/lib.rs" caption="Implementasi alternatif `Worker::new` menggunakan `while let`">

```rust,ignore,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-21/src/lib.rs:here}}
```

</Listing>

Kode ini compile dan berjalan tapi tidak menghasilkan perilaku threading yang diinginkan: Request yang lambat masih akan menyebabkan request lain menunggu untuk diproses. Alasannya agak halus: Struct `Mutex` tidak memiliki method `unlock` publik karena ownership dari lock didasarkan pada lifetime dari `MutexGuard<T>` di dalam `LockResult<MutexGuard<T>>` yang dikembalikan oleh method `lock`. Pada compile time, borrow checker kemudian bisa menegakkan aturan bahwa resource yang dijaga oleh `Mutex` tidak bisa diakses kecuali kita memegang lock. Namun, implementasi ini juga bisa mengakibatkan lock dipegang lebih lama dari yang dimaksudkan jika kita tidak memperhatikan lifetime dari `MutexGuard<T>`.

Kode pada Listing 21-20 yang menggunakan `let job =
receiver.lock().unwrap().recv().unwrap();` bekerja karena dengan `let`, nilai temporary apa pun yang digunakan dalam ekspresi di sisi kanan tanda sama dengan langsung di-drop ketika statement `let` berakhir. Namun, `while
let` (dan `if let` dan `match`) tidak men-drop nilai temporary sampai akhir blok terkait. Pada Listing 21-21, lock tetap dipegang selama durasi panggilan ke `job()`, yang berarti instance `Worker` lain tidak bisa menerima job.

[type-aliases]: ch20-03-advanced-types.html#type-synonyms-and-type-aliases
[integer-types]: ch03-02-data-types.html#integer-types
[moving-out-of-closures]: ch13-01-closures.html#moving-captured-values-out-of-closures
[builder]: ../std/thread/struct.Builder.html
[builder-spawn]: ../std/thread/struct.Builder.html#method.spawn
