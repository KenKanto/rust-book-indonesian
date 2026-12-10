## Refactoring untuk Meningkatkan Modularitas dan Error Handling

Untuk memperbaiki program kita, kita akan membenahi empat masalah yang berkaitan dengan struktur program dan cara program menangani potensi error. Pertama, fungsi `main` kita sekarang melakukan dua tugas: mem-parsing argumen dan membaca file. Seiring program kita berkembang, jumlah tugas terpisah yang ditangani fungsi `main` akan bertambah. Ketika sebuah function mendapat lebih banyak tanggung jawab, ia menjadi lebih sulit untuk dipahami, lebih sulit untuk di-test, dan lebih sulit untuk diubah tanpa merusak salah satu bagiannya. Sebaiknya pisahkan fungsionalitas sehingga setiap function bertanggung jawab atas satu tugas.

Masalah ini juga berkaitan dengan masalah kedua: Meskipun `query` dan `file_path` adalah variable konfigurasi untuk program kita, variable seperti `contents` digunakan untuk menjalankan logika program. Semakin panjang `main`, semakin banyak variable yang perlu kita bawa ke scope; semakin banyak variable dalam scope, semakin sulit untuk melacak tujuan masing-masing. Sebaiknya kelompokkan variable konfigurasi ke dalam satu struct agar tujuannya jelas.

Masalah ketiga adalah kita telah menggunakan `expect` untuk mencetak pesan error ketika pembacaan file gagal, tetapi pesan error tersebut hanya mencetak `Should have been able to read the file`. Membaca file bisa gagal dengan berbagai cara: Misalnya, file mungkin tidak ada, atau kita mungkin tidak memiliki izin untuk membukanya. Saat ini, terlepas dari situasinya, kita akan mencetak pesan error yang sama untuk semuanya, yang tidak akan memberikan informasi apa pun kepada pengguna!

Keempat, kita menggunakan `expect` untuk menangani error, dan jika pengguna menjalankan program kita tanpa menentukan argumen yang cukup, mereka akan mendapatkan error `index out of bounds` dari Rust yang tidak menjelaskan masalahnya dengan jelas. Akan lebih baik jika semua kode error handling berada di satu tempat sehingga pemelihara di masa depan hanya perlu melihat satu tempat jika logika error handling perlu diubah. Menempatkan semua kode error handling di satu tempat juga akan memastikan bahwa kita mencetak pesan yang bermakna bagi pengguna akhir kita.

Mari kita atasi keempat masalah ini dengan me-refactor proyek kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="separation-of-concerns-for-binary-projects"></a>

### Memisahkan Concern dalam Proyek Binary

Masalah organisasi dalam mengalokasikan tanggung jawab untuk berbagai tugas ke fungsi `main` adalah hal umum di banyak proyek binary. Akibatnya, banyak programmer Rust merasa berguna untuk memisahkan concern yang berbeda dari sebuah program binary ketika fungsi `main` mulai membesar. Proses ini memiliki langkah-langkah berikut:

- Pisahkan program kamu menjadi file _main.rs_ dan file _lib.rs_ dan pindahkan logika program ke _lib.rs_.
- Selama logika parsing command line kamu masih kecil, ia bisa tetap berada di fungsi `main`.
- Ketika logika parsing command line mulai rumit, ekstrak dari fungsi `main` ke function atau type lain.

Tanggung jawab yang tersisa di fungsi `main` setelah proses ini sebaiknya dibatasi pada hal berikut:

- Memanggil logika parsing command line dengan nilai-nilai argumen
- Menyiapkan konfigurasi lain
- Memanggil fungsi `run` di _lib.rs_
- Menangani error jika `run` mengembalikan error

Pola ini adalah tentang memisahkan concern: _main.rs_ menangani menjalankan program dan _lib.rs_ menangani semua logika tugas yang ada. Karena kamu tidak bisa men-test fungsi `main` secara langsung, struktur ini memungkinkan kamu men-test semua logika program dengan memindahkannya keluar dari fungsi `main`. Kode yang tersisa di fungsi `main` akan cukup kecil untuk memverifikasi kebenarannya dengan membacanya. Mari kita kerjakan ulang program kita dengan mengikuti proses ini.

#### Mengekstrak Argument Parser

Kita akan mengekstrak fungsionalitas untuk parsing argumen ke dalam sebuah function yang akan dipanggil oleh `main`. Listing 12-5 menunjukkan awal baru dari fungsi `main` yang memanggil fungsi baru `parse_config`, yang akan kita definisikan di _src/main.rs_.

<Listing number="12-5" file-name="src/main.rs" caption="Mengekstrak fungsi `parse_config` dari `main`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-05/src/main.rs:here}}
```

</Listing>

Kita masih mengumpulkan argumen command line ke dalam vector, tetapi alih-alih menetapkan nilai argumen pada indeks 1 ke variable `query` dan nilai argumen pada indeks 2 ke variable `file_path` di dalam fungsi `main`, kita meneruskan seluruh vector ke fungsi `parse_config`. Fungsi `parse_config` kemudian menyimpan logika yang menentukan argumen mana masuk ke variable mana dan meneruskan nilainya kembali ke `main`. Kita masih membuat variable `query` dan `file_path` di `main`, tetapi `main` tidak lagi memiliki tanggung jawab untuk menentukan bagaimana argumen command line dan variable saling berkorespondensi.

Perubahan ini mungkin tampak berlebihan untuk program kecil kita, tetapi kita me-refactor dalam langkah-langkah kecil yang bertahap. Setelah membuat perubahan ini, jalankan program lagi untuk memverifikasi bahwa parsing argumen masih berfungsi. Ada baiknya memeriksa kemajuan kamu secara berkala, untuk membantu mengidentifikasi penyebab masalah ketika terjadi.

#### Mengelompokkan Nilai Konfigurasi

Kita bisa mengambil langkah kecil lain untuk lebih meningkatkan fungsi `parse_config`. Saat ini, kita mengembalikan tuple, tetapi kemudian kita langsung memecah tuple itu menjadi bagian-bagian individual lagi. Ini adalah tanda bahwa mungkin kita belum memiliki abstraksi yang tepat.

Indikator lain yang menunjukkan masih ada ruang untuk perbaikan adalah bagian `config` dari `parse_config`, yang menyiratkan bahwa dua nilai yang kita kembalikan saling terkait dan keduanya merupakan bagian dari satu nilai konfigurasi. Saat ini kita tidak menyampaikan makna ini dalam struktur data selain dengan mengelompokkan dua nilai ke dalam tuple; sebagai gantinya kita akan menempatkan dua nilai ke dalam satu struct dan memberi setiap field struct nama yang bermakna. Melakukan hal ini akan memudahkan pemelihara kode di masa depan untuk memahami bagaimana nilai-nilai yang berbeda saling terkait dan apa tujuannya.

Listing 12-6 menunjukkan perbaikan pada fungsi `parse_config`.

<Listing number="12-6" file-name="src/main.rs" caption="Me-refactor `parse_config` untuk mengembalikan instance struct `Config`">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-06/src/main.rs:here}}
```

</Listing>

Kita telah menambahkan struct bernama `Config` yang didefinisikan memiliki field bernama `query` dan `file_path`. Signature dari `parse_config` sekarang menunjukkan bahwa ia mengembalikan nilai `Config`. Di body `parse_config`, di mana sebelumnya kita mengembalikan string slice yang mereferensikan nilai `String` di `args`, sekarang kita mendefinisikan `Config` untuk berisi nilai `String` yang dimiliki. Variable `args` di `main` adalah pemilik nilai-nilai argumen dan hanya membiarkan fungsi `parse_config` meminjamnya, yang berarti kita akan melanggar aturan borrowing Rust jika `Config` mencoba mengambil ownership atas nilai-nilai di `args`.

Ada beberapa cara kita bisa mengelola data `String`; cara termudah, meskipun agak tidak efisien, adalah memanggil method `clone` pada nilai-nilai tersebut. Ini akan membuat salinan penuh data untuk dimiliki oleh instance `Config`, yang memakan lebih banyak waktu dan memori daripada menyimpan reference ke data string. Namun, meng-clone data juga membuat kode kita sangat lugas karena kita tidak perlu mengelola lifetime dari reference; dalam situasi ini, mengorbankan sedikit performa untuk mendapatkan kesederhanaan adalah trade-off yang sepadan.

> ### Trade-Off Menggunakan `clone`
>
> Ada kecenderungan di antara banyak Rustacean untuk menghindari penggunaan `clone` untuk memperbaiki masalah ownership karena biaya runtime-nya. Di
> [Bab 13][ch13]<!-- ignore -->, kamu akan mempelajari cara menggunakan method yang lebih efisien dalam situasi seperti ini. Tetapi untuk sekarang, tidak apa-apa menyalin beberapa string untuk terus membuat kemajuan karena kamu hanya akan membuat salinan ini sekali dan file path serta query string kamu sangat kecil. Lebih baik memiliki program yang berfungsi meskipun sedikit tidak efisien daripada mencoba mengoptimalkan kode secara berlebihan pada percobaan pertama. Seiring kamu menjadi lebih berpengalaman dengan Rust, akan lebih mudah untuk memulai dengan solusi yang paling efisien, tetapi untuk sekarang, memanggil `clone` sepenuhnya dapat diterima.

Kita telah memperbarui `main` sehingga ia menempatkan instance `Config` yang dikembalikan oleh `parse_config` ke dalam variable bernama `config`, dan kita memperbarui kode yang sebelumnya menggunakan variable `query` dan `file_path` terpisah sehingga sekarang menggunakan field pada struct `Config`.

Sekarang kode kita lebih jelas menyampaikan bahwa `query` dan `file_path` saling terkait dan bahwa tujuan mereka adalah untuk mengonfigurasi bagaimana program akan bekerja. Kode apa pun yang menggunakan nilai-nilai ini tahu untuk menemukannya di instance `config` pada field yang dinamai sesuai tujuannya.

#### Membuat Constructor untuk `Config`

Sejauh ini, kita telah mengekstrak logika yang bertanggung jawab untuk parsing argumen command line dari `main` dan menempatkannya di fungsi `parse_config`. Melakukan hal ini membantu kita melihat bahwa nilai `query` dan `file_path` saling terkait, dan hubungan itu harus disampaikan dalam kode kita. Kita kemudian menambahkan struct `Config` untuk menamai tujuan terkait dari `query` dan `file_path` dan untuk dapat mengembalikan nama-nama nilai sebagai nama field struct dari fungsi `parse_config`.

Jadi, sekarang karena tujuan fungsi `parse_config` adalah membuat instance `Config`, kita dapat mengubah `parse_config` dari function biasa menjadi function bernama `new` yang diasosiasikan dengan struct `Config`. Membuat perubahan ini akan membuat kode lebih idiomatik. Kita dapat membuat instance dari type di standard library, seperti `String`, dengan memanggil `String::new`. Serupa dengan itu, dengan mengubah `parse_config` menjadi fungsi `new` yang diasosiasikan dengan `Config`, kita akan dapat membuat instance `Config` dengan memanggil `Config::new`. Listing 12-7 menunjukkan perubahan yang perlu kita buat.

<Listing number="12-7" file-name="src/main.rs" caption="Mengubah `parse_config` menjadi `Config::new`">

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-07/src/main.rs:here}}
```

</Listing>

Kita telah memperbarui `main` di mana kita memanggil `parse_config` menjadi memanggil `Config::new`. Kita telah mengubah nama `parse_config` menjadi `new` dan memindahkannya ke dalam blok `impl`, yang mengasosiasikan fungsi `new` dengan `Config`. Coba compile kode ini lagi untuk memastikan ia berfungsi.

### Memperbaiki Error Handling

Sekarang kita akan mengerjakan perbaikan error handling kita. Ingat bahwa mencoba mengakses nilai-nilai di vector `args` pada indeks 1 atau indeks 2 akan menyebabkan program panic jika vector berisi kurang dari tiga item. Coba jalankan program tanpa argumen apa pun; hasilnya akan seperti ini:

```console
{{#include ../listings/ch12-an-io-project/listing-12-07/output.txt}}
```

Baris `index out of bounds: the len is 1 but the index is 1` adalah pesan error yang ditujukan untuk programmer. Itu tidak akan membantu pengguna akhir kita memahami apa yang seharusnya mereka lakukan. Mari kita perbaiki sekarang.

#### Meningkatkan Pesan Error

Di Listing 12-8, kita menambahkan pemeriksaan di fungsi `new` yang akan memverifikasi bahwa slice cukup panjang sebelum mengakses indeks 1 dan indeks 2. Jika slice tidak cukup panjang, program panic dan menampilkan pesan error yang lebih baik.

<Listing number="12-8" file-name="src/main.rs" caption="Menambahkan pemeriksaan untuk jumlah argumen">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-08/src/main.rs:here}}
```

</Listing>

Kode ini mirip dengan [fungsi `Guess::new` yang kita tulis di Listing 9-13][ch9-custom-types]<!-- ignore -->, di mana kita memanggil `panic!` ketika argumen `value` berada di luar rentang nilai yang valid. Alih-alih memeriksa rentang nilai di sini, kita memeriksa bahwa panjang `args` setidaknya `3` dan sisa fungsi dapat beroperasi dengan asumsi bahwa kondisi ini telah terpenuhi. Jika `args` memiliki kurang dari tiga item, kondisi ini akan bernilai `true`, dan kita memanggil macro `panic!` untuk mengakhiri program segera.

Dengan beberapa baris kode tambahan di `new` ini, mari kita jalankan program tanpa argumen apa pun lagi untuk melihat seperti apa error-nya sekarang:

```console
{{#include ../listings/ch12-an-io-project/listing-12-08/output.txt}}
```

Output ini lebih baik: Kita sekarang memiliki pesan error yang wajar. Namun, kita juga memiliki informasi tambahan yang tidak ingin kita berikan kepada pengguna kita. Mungkin teknik yang kita gunakan di Listing 9-13 bukan yang terbaik untuk digunakan di sini: Panggilan ke `panic!` lebih cocok untuk masalah pemrograman daripada masalah penggunaan, [seperti yang dibahas di Bab 9][ch9-error-guidelines]<!-- ignore -->. Sebagai gantinya, kita akan menggunakan teknik lain yang kamu pelajari di Bab 9—[mengembalikan `Result`][ch9-result]<!-- ignore --> yang menunjukkan keberhasilan atau error.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-a-result-from-new-instead-of-calling-panic"></a>

#### Mengembalikan `Result` Alih-alih Memanggil `panic!`

Kita bisa sebagai gantinya mengembalikan nilai `Result` yang akan berisi instance `Config` dalam kasus sukses dan akan menjelaskan masalahnya dalam kasus error. Kita juga akan mengubah nama fungsi dari `new` menjadi `build` karena banyak programmer mengharapkan fungsi `new` untuk tidak pernah gagal. Ketika `Config::build` berkomunikasi ke `main`, kita dapat menggunakan type `Result` untuk menandakan ada masalah. Kemudian, kita dapat mengubah `main` untuk mengonversi varian `Err` menjadi error yang lebih praktis bagi pengguna kita tanpa teks di sekitarnya tentang `thread 'main'` dan `RUST_BACKTRACE` yang disebabkan oleh panggilan ke `panic!`.

Listing 12-9 menunjukkan perubahan yang perlu kita buat pada return value dari fungsi yang sekarang kita sebut `Config::build` dan body fungsi yang diperlukan untuk mengembalikan `Result`. Perhatikan bahwa ini tidak akan compile sampai kita memperbarui `main` juga, yang akan kita lakukan di listing berikutnya.

<Listing number="12-9" file-name="src/main.rs" caption="Mengembalikan `Result` dari `Config::build`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-09/src/main.rs:here}}
```

</Listing>

Fungsi `build` kita mengembalikan `Result` dengan instance `Config` dalam kasus sukses dan string literal dalam kasus error. Nilai error kita akan selalu berupa string literal yang memiliki lifetime `'static`.

Kita telah membuat dua perubahan di body fungsi: Alih-alih memanggil `panic!` ketika pengguna tidak memberikan argumen yang cukup, sekarang kita mengembalikan nilai `Err`, dan kita telah membungkus return value `Config` dalam `Ok`. Perubahan ini membuat fungsi sesuai dengan signature type barunya.

Mengembalikan nilai `Err` dari `Config::build` memungkinkan fungsi `main` untuk menangani nilai `Result` yang dikembalikan dari fungsi `build` dan keluar dari proses dengan lebih bersih dalam kasus error.

<!-- Old headings. Do not remove or links may break. -->

<a id="calling-confignew-and-handling-errors"></a>

#### Memanggil `Config::build` dan Menangani Error

Untuk menangani kasus error dan mencetak pesan yang ramah pengguna, kita perlu memperbarui `main` untuk menangani `Result` yang dikembalikan oleh `Config::build`, seperti yang ditunjukkan di Listing 12-10. Kita juga akan mengambil tanggung jawab untuk keluar dari command line tool dengan kode error nonzero dari `panic!` dan sebagai gantinya mengimplementasikannya secara manual. Status keluar nonzero adalah konvensi untuk menandakan kepada proses yang memanggil program kita bahwa program keluar dengan status error.

<Listing number="12-10" file-name="src/main.rs" caption="Keluar dengan kode error jika pembuatan `Config` gagal">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-10/src/main.rs:here}}
```

</Listing>

Di listing ini, kita telah menggunakan method yang belum kita bahas secara detail: `unwrap_or_else`, yang didefinisikan pada `Result<T, E>` oleh standard library. Menggunakan `unwrap_or_else` memungkinkan kita mendefinisikan error handling kustom yang bukan `panic!`. Jika `Result` adalah nilai `Ok`, perilaku method ini mirip dengan `unwrap`: Ia mengembalikan nilai dalam yang dibungkus oleh `Ok`. Namun, jika nilainya adalah nilai `Err`, method ini memanggil kode di closure, yang merupakan fungsi anonim yang kita definisikan dan teruskan sebagai argumen ke `unwrap_or_else`. Kita akan membahas closure lebih detail di [Bab 13][ch13]<!-- ignore -->. Untuk sekarang, kamu hanya perlu tahu bahwa `unwrap_or_else` akan meneruskan nilai dalam dari `Err`, yang dalam kasus ini adalah string statis `"not enough arguments"` yang kita tambahkan di Listing 12-9, ke closure kita dalam argumen `err` yang muncul di antara vertical pipe. Kode di closure kemudian dapat menggunakan nilai `err` ketika ia berjalan.

Kita telah menambahkan baris `use` baru untuk membawa `process` dari standard library ke scope. Kode di closure yang akan dijalankan dalam kasus error hanya dua baris: Kita mencetak nilai `err` dan kemudian memanggil `process::exit`. Fungsi `process::exit` akan menghentikan program segera dan mengembalikan angka yang diteruskan sebagai kode status keluar. Ini mirip dengan penanganan berbasis `panic!` yang kita gunakan di Listing 12-8, tetapi kita tidak lagi mendapatkan semua output tambahan. Mari kita coba:

```console
{{#include ../listings/ch12-an-io-project/listing-12-10/output.txt}}
```

Bagus! Output ini jauh lebih ramah bagi pengguna kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="extracting-logic-from-the-main-function"></a>

### Mengekstrak Logika dari `main`

Sekarang setelah kita selesai me-refactor parsing konfigurasi, mari kita beralih ke logika program. Seperti yang kita nyatakan di [“Memisahkan Concern dalam Proyek Binary”](#separation-of-concerns-for-binary-projects)<!-- ignore -->, kita akan mengekstrak fungsi bernama `run` yang akan menyimpan semua logika yang saat ini ada di fungsi `main` yang tidak terlibat dengan menyiapkan konfigurasi atau menangani error. Setelah selesai, fungsi `main` akan ringkas dan mudah diverifikasi dengan inspeksi, dan kita akan dapat menulis test untuk semua logika lainnya.

Listing 12-11 menunjukkan perbaikan kecil dan bertahap dengan mengekstrak fungsi `run`.

<Listing number="12-11" file-name="src/main.rs" caption="Mengekstrak fungsi `run` yang berisi sisa logika program">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-11/src/main.rs:here}}
```

</Listing>

Fungsi `run` sekarang berisi semua logika yang tersisa dari `main`, mulai dari membaca file. Fungsi `run` menerima instance `Config` sebagai argumen.

<!-- Old headings. Do not remove or links may break. -->

<a id="returning-errors-from-the-run-function"></a>

#### Mengembalikan Error dari `run`

Dengan sisa logika program dipisahkan ke dalam fungsi `run`, kita dapat meningkatkan error handling, seperti yang kita lakukan dengan `Config::build` di Listing 12-9. Alih-alih membiarkan program panic dengan memanggil `expect`, fungsi `run` akan mengembalikan `Result<T, E>` ketika ada yang salah. Ini akan memungkinkan kita untuk lebih mengonsolidasikan logika seputar penanganan error ke `main` dengan cara yang ramah pengguna. Listing 12-12 menunjukkan perubahan yang perlu kita buat pada signature dan body `run`.

<Listing number="12-12" file-name="src/main.rs" caption="Mengubah fungsi `run` untuk mengembalikan `Result`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-12/src/main.rs:here}}
```

</Listing>

Kita telah membuat tiga perubahan signifikan di sini. Pertama, kita mengubah return type dari fungsi `run` menjadi `Result<(), Box<dyn Error>>`. Fungsi ini sebelumnya mengembalikan unit type, `()`, dan kita mempertahankannya sebagai nilai yang dikembalikan dalam kasus `Ok`.

Untuk type error, kita menggunakan trait object `Box<dyn Error>` (dan kita membawa `std::error::Error` ke scope dengan statement `use` di bagian atas). Kita akan membahas trait object di [Bab 18][ch18]<!-- ignore -->. Untuk sekarang, ketahuilah bahwa `Box<dyn Error>` berarti fungsi akan mengembalikan type yang mengimplementasikan trait `Error`, tetapi kita tidak perlu menentukan type tertentu apa yang akan menjadi return value. Ini memberi kita fleksibilitas untuk mengembalikan nilai error yang mungkin bertipe berbeda dalam kasus error yang berbeda. Keyword `dyn` adalah singkatan dari _dynamic_.

Kedua, kita telah menghapus panggilan ke `expect` dan menggantinya dengan operator `?`, seperti yang kita bahas di [Bab 9][ch9-question-mark]<!-- ignore -->. Alih-alih `panic!` saat error, `?` akan mengembalikan nilai error dari fungsi saat ini untuk ditangani oleh pemanggil.

Ketiga, fungsi `run` sekarang mengembalikan nilai `Ok` dalam kasus sukses. Kita telah mendeklarasikan type sukses fungsi `run` sebagai `()` dalam signature, yang berarti kita perlu membungkus nilai unit type dalam nilai `Ok`. Sintaks `Ok(())` ini mungkin terlihat agak aneh pada awalnya. Tetapi menggunakan `()` seperti ini adalah cara idiomatik untuk menunjukkan bahwa kita memanggil `run` hanya untuk efek sampingnya; ia tidak mengembalikan nilai yang kita butuhkan.

Ketika kamu menjalankan kode ini, ia akan compile tetapi akan menampilkan warning:

```console
{{#include ../listings/ch12-an-io-project/listing-12-12/output.txt}}
```

Rust memberi tahu kita bahwa kode kita mengabaikan nilai `Result` dan nilai `Result` mungkin menunjukkan bahwa terjadi error. Tetapi kita tidak memeriksa apakah ada error atau tidak, dan compiler mengingatkan kita bahwa kita mungkin bermaksud memiliki beberapa kode error handling di sini! Mari kita perbaiki masalah itu sekarang.

#### Menangani Error yang Dikembalikan dari `run` di `main`

Kita akan memeriksa error dan menanganinya menggunakan teknik yang mirip dengan yang kita gunakan dengan `Config::build` di Listing 12-10, tetapi dengan sedikit perbedaan:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/no-listing-01-handling-errors-in-main/src/main.rs:here}}
```

Kita menggunakan `if let` alih-alih `unwrap_or_else` untuk memeriksa apakah `run` mengembalikan nilai `Err` dan untuk memanggil `process::exit(1)` jika demikian. Fungsi `run` tidak mengembalikan nilai yang ingin kita `unwrap` dengan cara yang sama seperti `Config::build` mengembalikan instance `Config`. Karena `run` mengembalikan `()` dalam kasus sukses, kita hanya peduli untuk mendeteksi error, jadi kita tidak perlu `unwrap_or_else` untuk mengembalikan nilai yang di-unwrap, yang hanya akan berupa `()`.

Body dari `if let` dan fungsi `unwrap_or_else` sama dalam kedua kasus: Kita mencetak error dan keluar.

### Memisahkan Kode ke dalam Library Crate

Proyek `minigrep` kita terlihat bagus sejauh ini! Sekarang kita akan memisahkan file _src/main.rs_ dan menempatkan sebagian kode ke dalam file _src/lib.rs_. Dengan begitu, kita dapat men-test kode dan memiliki file _src/main.rs_ dengan lebih sedikit tanggung jawab.

Mari kita definisikan kode yang bertanggung jawab untuk mencari teks di _src/lib.rs_ alih-alih di _src/main.rs_, yang akan memungkinkan kita (atau siapa pun yang menggunakan library `minigrep` kita) memanggil fungsi pencarian dari lebih banyak konteks daripada binary `minigrep` kita.

Pertama, mari kita definisikan signature fungsi `search` di _src/lib.rs_ seperti yang ditunjukkan di Listing 12-13, dengan body yang memanggil macro `unimplemented!`. Kita akan menjelaskan signature lebih detail ketika kita mengisi implementasinya.

<Listing number="12-13" file-name="src/lib.rs" caption="Mendefinisikan fungsi `search` di *src/lib.rs*">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-13/src/lib.rs}}
```

</Listing>

Kita telah menggunakan keyword `pub` pada definisi fungsi untuk menetapkan `search` sebagai bagian dari public API library crate kita. Kita sekarang memiliki library crate yang dapat kita gunakan dari binary crate kita dan yang dapat kita test!

Sekarang kita perlu membawa kode yang didefinisikan di _src/lib.rs_ ke scope binary crate di _src/main.rs_ dan memanggilnya, seperti yang ditunjukkan di Listing 12-14.

<Listing number="12-14" file-name="src/main.rs" caption="Menggunakan fungsi `search` dari library crate `minigrep` di *src/main.rs*">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-14/src/main.rs:here}}
```

</Listing>

Kita menambahkan baris `use minigrep::search` untuk membawa fungsi `search` dari library crate ke scope binary crate. Kemudian, di fungsi `run`, alih-alih mencetak isi file, kita memanggil fungsi `search` dan meneruskan nilai `config.query` dan `contents` sebagai argumen. Kemudian, `run` akan menggunakan loop `for` untuk mencetak setiap baris yang dikembalikan dari `search` yang cocok dengan query. Ini juga waktu yang tepat untuk menghapus panggilan `println!` di fungsi `main` yang menampilkan query dan file path sehingga program kita hanya mencetak hasil pencarian (jika tidak ada error yang terjadi).

Perhatikan bahwa fungsi search akan mengumpulkan semua hasil ke dalam vector yang dikembalikannya sebelum pencetakan apa pun terjadi. Implementasi ini bisa lambat untuk menampilkan hasil saat mencari file besar, karena hasil tidak dicetak saat ditemukan; kita akan membahas cara yang mungkin untuk memperbaikinya menggunakan iterator di Bab 13.

Wah! Itu banyak sekali pekerjaan, tetapi kita telah menyiapkan diri kita untuk sukses di masa depan. Sekarang jauh lebih mudah untuk menangani error, dan kita telah membuat kode lebih modular. Hampir semua pekerjaan kita akan dilakukan di _src/lib.rs_ mulai dari sini.

Mari kita manfaatkan modularitas baru ini dengan melakukan sesuatu yang akan sulit dengan kode lama tetapi mudah dengan kode baru: Kita akan menulis beberapa test!

[ch13]: ch13-00-functional-features.html
[ch9-custom-types]: ch09-03-to-panic-or-not-to-panic.html#creating-custom-types-for-validation
[ch9-error-guidelines]: ch09-03-to-panic-or-not-to-panic.html#guidelines-for-error-handling
[ch9-result]: ch09-02-recoverable-errors-with-result.html
[ch18]: ch18-00-oop.html
[ch9-question-mark]: ch09-02-recoverable-errors-with-result.html#a-shortcut-for-propagating-errors-the--operator
