## Membangun Web Server Single-Threaded

Kita akan mulai dengan membuat web server single-threaded yang berfungsi. Sebelum mulai, mari kita lihat sekilas gambaran umum protokol yang terlibat dalam membangun web server. Detail protokol-protokol ini di luar cakupan buku ini, tapi gambaran singkat akan memberi kamu informasi yang kamu butuhkan.

Dua protokol utama yang terlibat dalam web server adalah _Hypertext Transfer Protocol_ _(HTTP)_ dan _Transmission Control Protocol_ _(TCP)_. Kedua protokol ini adalah protokol _request-response_, artinya sebuah _client_ memulai request dan sebuah _server_ mendengarkan request tersebut lalu memberikan response kepada client. Isi dari request dan response tersebut didefinisikan oleh protokolnya.

TCP adalah protokol tingkat lebih rendah yang mendeskripsikan detail bagaimana informasi berpindah dari satu server ke server lain tapi tidak menentukan informasi apa itu. HTTP dibangun di atas TCP dengan mendefinisikan isi dari request dan response. Secara teknis memungkinkan menggunakan HTTP dengan protokol lain, tapi dalam mayoritas besar kasus, HTTP mengirim datanya lewat TCP. Kita akan bekerja dengan byte mentah dari request dan response TCP dan HTTP.

### Mendengarkan Koneksi TCP

Web server kita perlu mendengarkan koneksi TCP, jadi itulah bagian pertama yang akan kita kerjakan. Standard library menyediakan modul `std::net` yang memungkinkan kita melakukan ini. Mari kita buat proyek baru dengan cara biasa:

```console
$ cargo new hello
     Created binary (application) `hello` project
$ cd hello
```

Sekarang masukkan kode di Listing 21-1 ke _src/main.rs_ untuk memulai. Kode ini akan mendengarkan di alamat lokal `127.0.0.1:7878` untuk stream TCP yang masuk. Ketika mendapat stream yang masuk, ia akan mencetak `Connection established!`.

<Listing number="21-1" file-name="src/main.rs" caption="Mendengarkan stream yang masuk dan mencetak pesan ketika kita menerima stream">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-01/src/main.rs}}
```

</Listing>

Dengan menggunakan `TcpListener`, kita bisa mendengarkan koneksi TCP di alamat `127.0.0.1:7878`. Di alamat tersebut, bagian sebelum titik dua adalah alamat IP yang merepresentasikan komputermu (ini sama di setiap komputer dan tidak merepresentasikan komputer penulis secara spesifik), dan `7878` adalah port. Kita memilih port ini karena dua alasan: HTTP biasanya tidak diterima di port ini, jadi server kita kemungkinan tidak akan bentrok dengan web server lain yang mungkin berjalan di mesinmu, dan 7878 adalah _rust_ yang diketik di telepon.

Fungsi `bind` dalam skenario ini bekerja seperti fungsi `new` karena ia akan mengembalikan instance `TcpListener` baru. Fungsi ini disebut `bind` karena, dalam networking, menghubungkan ke sebuah port untuk didengarkan dikenal sebagai "binding to a port."

Fungsi `bind` mengembalikan `Result<T, E>`, yang mengindikasikan bahwa binding bisa gagal, misalnya jika kita menjalankan dua instance program kita sehingga ada dua program yang mendengarkan port yang sama. Karena kita menulis server dasar hanya untuk tujuan belajar, kita tidak akan khawatir menangani error semacam ini; sebagai gantinya, kita menggunakan `unwrap` untuk menghentikan program jika terjadi error.

Method `incoming` pada `TcpListener` mengembalikan iterator yang memberi kita urutan stream (lebih spesifiknya, stream bertipe `TcpStream`). Sebuah _stream_ merepresentasikan koneksi terbuka antara client dan server. _Connection_ adalah nama untuk proses request dan response lengkap di mana client terhubung ke server, server menghasilkan response, dan server menutup koneksi. Dengan demikian, kita akan membaca dari `TcpStream` untuk melihat apa yang dikirim client lalu menulis response kita ke stream untuk mengirim data kembali ke client. Secara keseluruhan, `for` loop ini akan memproses setiap koneksi secara bergantian dan menghasilkan serangkaian stream untuk kita tangani.

Untuk sekarang, penanganan stream kita terdiri dari memanggil `unwrap` untuk menghentikan program jika stream memiliki error apa pun; jika tidak ada error, program mencetak pesan. Kita akan menambahkan lebih banyak fungsionalitas untuk kasus sukses di listing berikutnya. Alasan kita mungkin menerima error dari method `incoming` ketika client terhubung ke server adalah karena kita sebenarnya tidak melakukan iterasi atas koneksi. Sebaliknya, kita melakukan iterasi atas _percobaan koneksi_. Koneksi mungkin tidak berhasil karena sejumlah alasan, banyak di antaranya spesifik sistem operasi. Misalnya, banyak sistem operasi memiliki batas jumlah koneksi terbuka simultan yang bisa mereka dukung; percobaan koneksi baru di atas jumlah itu akan menghasilkan error sampai beberapa koneksi terbuka ditutup.

Mari kita coba jalankan kode ini! Panggil `cargo run` di terminal lalu muat _127.0.0.1:7878_ di web browser. Browser seharusnya menampilkan pesan error seperti "Connection reset" karena server saat ini tidak mengirim kembali data apa pun. Tapi ketika kamu melihat terminalmu, kamu seharusnya melihat beberapa pesan yang dicetak ketika browser terhubung ke server!

```text
     Running `target/debug/hello`
Connection established!
Connection established!
Connection established!
```

Kadang kamu akan melihat beberapa pesan dicetak untuk satu request browser; alasannya mungkin karena browser membuat request untuk halaman tersebut sekaligus request untuk sumber daya lain, seperti ikon _favicon.ico_ yang muncul di tab browser.

Bisa juga browser mencoba terhubung ke server beberapa kali karena server tidak merespons dengan data apa pun. Ketika `stream` keluar dari scope dan di-drop di akhir loop, koneksi ditutup sebagai bagian dari implementasi `drop`. Browser kadang menangani koneksi yang ditutup dengan mencoba ulang, karena masalahnya mungkin sementara.

Browser juga kadang membuka beberapa koneksi ke server tanpa mengirim request apa pun supaya jika mereka *memang* mengirim request nanti, request tersebut bisa terjadi lebih cepat. Ketika ini terjadi, server kita akan melihat setiap koneksi, terlepas dari apakah ada request di koneksi tersebut. Banyak versi browser berbasis Chrome melakukan ini, misalnya; kamu bisa menonaktifkan optimasi itu dengan menggunakan mode private browsing atau menggunakan browser lain.

Faktor pentingnya adalah kita telah berhasil mendapatkan handle ke koneksi TCP!

Ingat untuk menghentikan program dengan menekan <kbd>ctrl</kbd>-<kbd>C</kbd> ketika kamu selesai menjalankan versi kode tertentu. Lalu, restart program dengan memanggil perintah `cargo run` setelah kamu membuat setiap set perubahan kode untuk memastikan kamu menjalankan kode terbaru.

### Membaca Request

Mari kita implementasikan fungsionalitas untuk membaca request dari browser! Untuk memisahkan urusan pertama mendapatkan koneksi lalu mengambil tindakan dengan koneksi tersebut, kita akan memulai fungsi baru untuk memproses koneksi. Dalam fungsi `handle_connection` yang baru ini, kita akan membaca data dari stream TCP dan mencetaknya supaya kita bisa melihat data yang dikirim dari browser. Ubah kode agar terlihat seperti Listing 21-2.

<Listing number="21-2" file-name="src/main.rs" caption="Membaca dari `TcpStream` dan mencetak datanya">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-02/src/main.rs}}
```

</Listing>

Kita membawa `std::io::BufReader` dan `std::io::prelude` ke scope untuk mendapatkan akses ke trait dan tipe yang memungkinkan kita membaca dari dan menulis ke stream. Dalam `for` loop di fungsi `main`, alih-alih mencetak pesan yang menyatakan kita membuat koneksi, sekarang kita memanggil fungsi `handle_connection` yang baru dan meneruskan `stream` ke sana.

Dalam fungsi `handle_connection`, kita membuat instance `BufReader` baru yang membungkus reference ke `stream`. `BufReader` menambahkan buffering dengan mengelola panggilan ke method trait `std::io::Read` untuk kita.

Kita membuat variabel bernama `http_request` untuk mengumpulkan baris-baris request yang dikirim browser ke server kita. Kita mengindikasikan bahwa kita ingin mengumpulkan baris-baris ini dalam sebuah vector dengan menambahkan anotasi tipe `Vec<_>`.

`BufReader` mengimplementasikan trait `std::io::BufRead`, yang menyediakan method `lines`. Method `lines` mengembalikan iterator dari `Result<String, std::io::Error>` dengan memecah aliran data setiap kali melihat byte newline. Untuk mendapatkan setiap `String`, kita `map` dan `unwrap` setiap `Result`. `Result` mungkin berupa error jika data bukan UTF-8 yang valid atau jika ada masalah saat membaca dari stream. Sekali lagi, program produksi seharusnya menangani error ini dengan lebih baik, tapi kita memilih untuk menghentikan program dalam kasus error demi kesederhanaan.

Browser menandai akhir dari request HTTP dengan mengirim dua karakter newline berturut-turut, jadi untuk mendapatkan satu request dari stream, kita mengambil baris sampai kita mendapatkan baris yang merupakan string kosong. Setelah kita mengumpulkan baris-baris ke dalam vector, kita mencetaknya menggunakan pretty debug formatting supaya kita bisa melihat instruksi yang dikirim web browser ke server kita.

Mari kita coba kode ini! Jalankan program dan buat request di web browser lagi. Perhatikan bahwa kita masih akan mendapatkan halaman error di browser, tapi output program kita di terminal sekarang akan terlihat mirip dengan ini:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-02
cargo run
make a request to 127.0.0.1:7878
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.42s
     Running `target/debug/hello`
Request: [
    "GET / HTTP/1.1",
    "Host: 127.0.0.1:7878",
    "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:99.0) Gecko/20100101 Firefox/99.0",
    "Accept: text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language: en-US,en;q=0.5",
    "Accept-Encoding: gzip, deflate, br",
    "DNT: 1",
    "Connection: keep-alive",
    "Upgrade-Insecure-Requests: 1",
    "Sec-Fetch-Dest: document",
    "Sec-Fetch-Mode: navigate",
    "Sec-Fetch-Site: none",
    "Sec-Fetch-User: ?1",
    "Cache-Control: max-age=0",
]
```

Tergantung browsermu, kamu mungkin mendapatkan output yang sedikit berbeda. Sekarang kita mencetak data request, kita bisa melihat mengapa kita mendapatkan beberapa koneksi dari satu request browser dengan melihat path setelah `GET` di baris pertama request. Jika koneksi berulang semuanya meminta _/_, kita tahu browser mencoba mengambil _/_ berulang kali karena tidak mendapatkan response dari program kita.

Mari kita uraikan data request ini untuk memahami apa yang browser minta dari program kita.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-closer-look-at-an-http-request"></a>
<a id="looking-closer-at-an-http-request"></a>

### Melihat Lebih Dekat Request HTTP

HTTP adalah protokol berbasis teks, dan request mengambil format ini:

```text
Method Request-URI HTTP-Version CRLF
headers CRLF
message-body
```

Baris pertama adalah _request line_ yang menyimpan informasi tentang apa yang diminta client. Bagian pertama dari request line mengindikasikan method yang digunakan, seperti `GET` atau `POST`, yang mendeskripsikan bagaimana client membuat request ini. Client kita menggunakan request `GET`, yang berarti ia meminta informasi.

Bagian berikutnya dari request line adalah _/_, yang mengindikasikan _uniform resource identifier_ _(URI)_ yang diminta client: URI hampir, tapi tidak persis, sama dengan _uniform resource locator_ _(URL)_. Perbedaan antara URI dan URL tidak penting untuk tujuan kita di bab ini, tapi spesifikasi HTTP menggunakan istilah _URI_, jadi kita bisa saja secara mental mengganti _URL_ dengan _URI_ di sini.

Bagian terakhir adalah versi HTTP yang digunakan client, lalu request line diakhiri dengan urutan CRLF. (_CRLF_ adalah singkatan dari _carriage return_ dan _line feed_, yang merupakan istilah dari zaman mesin tik!) Urutan CRLF juga bisa ditulis sebagai `\r\n`, di mana `\r` adalah carriage return dan `\n` adalah line feed. _Urutan CRLF_ memisahkan request line dari sisa data request. Perhatikan bahwa ketika CRLF dicetak, kita melihat baris baru dimulai alih-alih `\r\n`.

Melihat data request line yang kita terima dari menjalankan program kita sejauh ini, kita melihat bahwa `GET` adalah method-nya, _/_ adalah request URI, dan `HTTP/1.1` adalah versinya.

Setelah request line, baris-baris sisanya mulai dari `Host:` dan seterusnya adalah header. Request `GET` tidak memiliki body.

Coba buat request dari browser berbeda atau minta alamat berbeda, seperti _127.0.0.1:7878/test_, untuk melihat bagaimana data request berubah.

Sekarang kita tahu apa yang browser minta, mari kita kirim kembali beberapa data!

### Menulis Response

Kita akan mengimplementasikan pengiriman data sebagai response terhadap request client. Response memiliki format berikut:

```text
HTTP-Version Status-Code Reason-Phrase CRLF
headers CRLF
message-body
```

Baris pertama adalah _status line_ yang berisi versi HTTP yang digunakan dalam response, kode status numerik yang merangkum hasil request, dan reason phrase yang memberikan deskripsi teks dari kode status. Setelah urutan CRLF ada header apa pun, urutan CRLF lain, dan body dari response.

Berikut adalah contoh response yang menggunakan versi HTTP 1.1 dan memiliki kode status 200, reason phrase OK, tanpa header, dan tanpa body:

```text
HTTP/1.1 200 OK\r\n\r\n
```

Kode status 200 adalah response sukses standar. Teks tersebut adalah response HTTP sukses yang sangat kecil. Mari kita tulis ini ke stream sebagai response kita terhadap request yang sukses! Dari fungsi `handle_connection`, hapus `println!` yang mencetak data request dan ganti dengan kode di Listing 21-3.

<Listing number="21-3" file-name="src/main.rs" caption="Menulis response HTTP sukses yang kecil ke stream">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-03/src/main.rs:here}}
```

</Listing>

Baris baru pertama mendefinisikan variabel `response` yang menyimpan data pesan sukses. Lalu, kita memanggil `as_bytes` pada `response` kita untuk mengonversi data string menjadi byte. Method `write_all` pada `stream` mengambil `&[u8]` dan mengirim byte-byte tersebut langsung ke koneksi. Karena operasi `write_all` bisa gagal, kita menggunakan `unwrap` pada hasil error apa pun seperti sebelumnya. Sekali lagi, dalam aplikasi nyata, kamu akan menambahkan error handling di sini.

Dengan perubahan ini, mari kita jalankan kode kita dan buat request. Kita tidak lagi mencetak data apa pun ke terminal, jadi kita tidak akan melihat output selain output dari Cargo. Ketika kamu memuat _127.0.0.1:7878_ di web browser, kamu seharusnya mendapatkan halaman kosong alih-alih error. Kamu baru saja mengkode secara manual menerima request HTTP dan mengirim response!

### Mengembalikan HTML Sungguhan

Mari kita implementasikan fungsionalitas untuk mengembalikan lebih dari sekadar halaman kosong. Buat file baru _hello.html_ di root direktori proyekmu, bukan di direktori _src_. Kamu bisa memasukkan HTML apa pun yang kamu mau; Listing 21-4 menunjukkan salah satu kemungkinan.

<Listing number="21-4" file-name="hello.html" caption="Contoh file HTML untuk dikembalikan dalam response">

```html
{{#include ../listings/ch21-web-server/listing-21-05/hello.html}}
```

</Listing>

Ini adalah dokumen HTML5 minimal dengan heading dan beberapa teks. Untuk mengembalikan ini dari server ketika request diterima, kita akan memodifikasi `handle_connection` seperti yang ditunjukkan di Listing 21-5 untuk membaca file HTML, menambahkannya ke response sebagai body, dan mengirimnya.

<Listing number="21-5" file-name="src/main.rs" caption="Mengirim isi *hello.html* sebagai body dari response">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-05/src/main.rs:here}}
```

</Listing>

Kita telah menambahkan `fs` ke statement `use` untuk membawa modul filesystem dari standard library ke scope. Kode untuk membaca isi file ke string seharusnya terlihat familiar; kita menggunakannya ketika membaca isi file untuk proyek I/O kita di Listing 12-4.

Selanjutnya, kita menggunakan `format!` untuk menambahkan isi file sebagai body dari response sukses. Untuk memastikan response HTTP yang valid, kita menambahkan header `Content-Length`, yang diatur ke ukuran body response kita—dalam kasus ini, ukuran `hello.html`.

Jalankan kode ini dengan `cargo run` dan muat _127.0.0.1:7878_ di browsermu; kamu seharusnya melihat HTML-mu dirender!

Saat ini, kita mengabaikan data request di `http_request` dan hanya mengirim kembali isi file HTML tanpa syarat. Itu berarti jika kamu mencoba meminta _127.0.0.1:7878/something-else_ di browsermu, kamu masih akan mendapatkan response HTML yang sama. Saat ini, server kita sangat terbatas dan tidak melakukan apa yang dilakukan kebanyakan web server. Kita ingin menyesuaikan response kita tergantung request dan hanya mengirim kembali file HTML untuk request yang well-formed ke _/_.

### Memvalidasi Request dan Merespons Secara Selektif

Saat ini, web server kita akan mengembalikan HTML di file tersebut tidak peduli apa yang diminta client. Mari kita tambahkan fungsionalitas untuk memeriksa bahwa browser meminta _/_ sebelum mengembalikan file HTML dan untuk mengembalikan error jika browser meminta hal lain. Untuk ini kita perlu memodifikasi `handle_connection`, seperti yang ditunjukkan di Listing 21-6. Kode baru ini memeriksa isi request yang diterima terhadap apa yang kita tahu tentang request untuk _/_ dan menambahkan blok `if` dan `else` untuk memperlakukan request secara berbeda.

<Listing number="21-6" file-name="src/main.rs" caption="Menangani request ke */* secara berbeda dari request lain">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-06/src/main.rs:here}}
```

</Listing>

Kita hanya akan melihat baris pertama dari request HTTP, jadi alih-alih membaca seluruh request ke dalam vector, kita memanggil `next` untuk mendapatkan item pertama dari iterator. `unwrap` pertama menangani `Option` dan menghentikan program jika iterator tidak memiliki item. `unwrap` kedua menangani `Result` dan memiliki efek yang sama dengan `unwrap` yang ada di `map` yang ditambahkan di Listing 21-2.

Selanjutnya, kita memeriksa `request_line` untuk melihat apakah ia sama dengan request line dari request GET ke path _/_. Jika ya, blok `if` mengembalikan isi file HTML kita.

Jika `request_line` _tidak_ sama dengan request GET ke path _/_, itu berarti kita menerima request lain. Kita akan menambahkan kode ke blok `else` sebentar lagi untuk merespons semua request lainnya.

Jalankan kode ini sekarang dan minta _127.0.0.1:7878_; kamu seharusnya mendapatkan HTML di _hello.html_. Jika kamu membuat request lain, seperti _127.0.0.1:7878/something-else_, kamu akan mendapatkan error koneksi seperti yang kamu lihat ketika menjalankan kode di Listing 21-1 dan Listing 21-2.

Sekarang mari kita tambahkan kode di Listing 21-7 ke blok `else` untuk mengembalikan response dengan kode status 404, yang menandakan bahwa konten untuk request tersebut tidak ditemukan. Kita juga akan mengembalikan beberapa HTML untuk halaman yang dirender di browser yang mengindikasikan response kepada pengguna akhir.

<Listing number="21-7" file-name="src/main.rs" caption="Merespons dengan kode status 404 dan halaman error jika ada yang diminta selain */*">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-07/src/main.rs:here}}
```

</Listing>

Di sini, response kita memiliki status line dengan kode status 404 dan reason phrase `NOT FOUND`. Body dari response akan menjadi HTML di file _404.html_. Kamu perlu membuat file _404.html_ di samping _hello.html_ untuk halaman error; sekali lagi, silakan gunakan HTML apa pun yang kamu mau, atau gunakan contoh HTML di Listing 21-8.

<Listing number="21-8" file-name="404.html" caption="Contoh konten untuk halaman yang dikirim kembali dengan response 404 apa pun">

```html
{{#include ../listings/ch21-web-server/listing-21-07/404.html}}
```

</Listing>

Dengan perubahan ini, jalankan server-mu lagi. Meminta _127.0.0.1:7878_ seharusnya mengembalikan isi _hello.html_, dan request lain apa pun, seperti _127.0.0.1:7878/foo_, seharusnya mengembalikan HTML error dari _404.html_.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-touch-of-refactoring"></a>

### Refactoring

Saat ini, blok `if` dan `else` memiliki banyak pengulangan: Keduanya membaca file dan menulis isi file ke stream. Satu-satunya perbedaan adalah status line dan nama file. Mari kita buat kode lebih ringkas dengan menarik perbedaan tersebut ke baris `if` dan `else` terpisah yang akan menetapkan nilai status line dan nama file ke variabel; kita kemudian bisa menggunakan variabel tersebut tanpa syarat dalam kode untuk membaca file dan menulis response. Listing 21-9 menunjukkan kode hasil setelah mengganti blok `if` dan `else` yang besar.

<Listing number="21-9" file-name="src/main.rs" caption="Refactoring blok `if` dan `else` agar hanya berisi kode yang berbeda antara kedua kasus">

```rust,no_run
{{#rustdoc_include ../listings/ch21-web-server/listing-21-09/src/main.rs:here}}
```

</Listing>

Sekarang blok `if` dan `else` hanya mengembalikan nilai yang sesuai untuk status line dan nama file dalam sebuah tuple; kita kemudian menggunakan destructuring untuk menetapkan kedua nilai ini ke `status_line` dan `filename` menggunakan pattern di statement `let`, seperti yang dibahas di Bab 19.

Kode yang sebelumnya terduplikasi sekarang berada di luar blok `if` dan `else` dan menggunakan variabel `status_line` dan `filename`. Ini membuat lebih mudah melihat perbedaan antara kedua kasus, dan berarti kita hanya memiliki satu tempat untuk memperbarui kode jika kita ingin mengubah cara pembacaan file dan penulisan response bekerja. Perilaku kode di Listing 21-9 akan sama dengan yang ada di Listing 21-7.

Luar biasa! Kita sekarang memiliki web server sederhana dalam sekitar 40 baris kode Rust yang merespons satu request dengan halaman konten dan merespons semua request lain dengan response 404.

Saat ini, server kita berjalan dalam satu thread, artinya ia hanya bisa melayani satu request pada satu waktu. Mari kita periksa bagaimana itu bisa menjadi masalah dengan mensimulasikan beberapa request yang lambat. Lalu, kita akan memperbaikinya supaya server kita bisa menangani beberapa request sekaligus.
