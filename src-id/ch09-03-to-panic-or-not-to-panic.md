## Memakai `panic!` atau Tidak

Jadi, bagaimana kamu memutuskan kapan harus memanggil `panic!` dan kapan harus mengembalikan `Result`? Saat kode panic, tidak ada cara untuk pulih. Kamu bisa memanggil `panic!` untuk situasi error apa pun, apakah ada kemungkinan untuk pulih atau tidak, tapi dengan begitu kamu membuat keputusan bahwa suatu situasi tidak bisa dipulihkan atas nama kode yang memanggil. Saat kamu memilih mengembalikan nilai `Result`, kamu memberi pilihan kepada kode yang memanggil. Kode yang memanggil bisa memilih untuk mencoba pulih dengan cara yang sesuai dengan situasinya, atau bisa memutuskan bahwa nilai `Err` dalam kasus ini tidak bisa dipulihkan, sehingga bisa memanggil `panic!` dan mengubah error yang bisa dipulihkan menjadi error yang tidak bisa dipulihkan. Oleh karena itu, mengembalikan `Result` adalah pilihan default yang baik saat kamu mendefinisikan function yang mungkin gagal.

Dalam situasi seperti contoh, kode prototipe, dan test, lebih tepat menulis kode yang panic daripada mengembalikan `Result`. Mari kita telusuri alasannya, lalu membahas situasi di mana compiler tidak bisa tahu bahwa kegagalan itu mustahil, tapi kamu sebagai manusia bisa. Bab ini akan ditutup dengan beberapa panduan umum tentang cara memutuskan apakah harus panic di kode library.

### Contoh, Kode Prototipe, dan Test

Saat kamu menulis contoh untuk mengilustrasikan suatu konsep, menyertakan kode error handling yang robust juga bisa membuat contoh tersebut kurang jelas. Dalam contoh, dipahami bahwa pemanggilan method seperti `unwrap` yang bisa panic dimaksudkan sebagai placeholder untuk cara kamu ingin aplikasimu menangani error, yang bisa berbeda-beda tergantung apa yang dilakukan sisa kodemu.

Serupa dengan itu, method `unwrap` dan `expect` sangat praktis saat kamu sedang membuat prototipe dan belum siap memutuskan bagaimana menangani error. Keduanya meninggalkan penanda yang jelas di kodemu untuk saat kamu siap membuat programmu lebih robust.

Jika pemanggilan method gagal dalam sebuah test, kamu ingin seluruh test gagal, meskipun method tersebut bukan fungsionalitas yang sedang diuji. Karena `panic!` adalah cara sebuah test ditandai sebagai gagal, memanggil `unwrap` atau `expect` adalah hal yang tepat.

<!-- Old headings. Do not remove or links may break. -->

<a id="cases-in-which-you-have-more-information-than-the-compiler"></a>

### Saat Kamu Punya Informasi Lebih Banyak daripada Compiler

Memanggil `expect` juga tepat saat kamu punya logika lain yang memastikan bahwa `Result` akan bernilai `Ok`, tapi logika tersebut bukan sesuatu yang dipahami compiler. Kamu tetap punya nilai `Result` yang perlu ditangani: Operasi apa pun yang kamu panggil tetap punya kemungkinan gagal secara umum, meskipun secara logis mustahil dalam situasimu yang spesifik. Jika kamu bisa memastikan dengan memeriksa kode secara manual bahwa kamu tidak akan pernah punya varian `Err`, sangat wajar memanggil `expect` dan mendokumentasikan alasan kamu yakin tidak akan pernah punya varian `Err` di teks argumennya. Berikut contohnya:

```rust
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-08-unwrap-that-cant-fail/src/main.rs:here}}
```

Kita membuat instance `IpAddr` dengan mem-parse string yang di-hardcode. Kita bisa melihat bahwa `127.0.0.1` adalah alamat IP yang valid, jadi wajar menggunakan `expect` di sini. Namun, memiliki string valid yang di-hardcode tidak mengubah tipe return dari method `parse`: Kita tetap mendapat nilai `Result`, dan compiler tetap akan membuat kita menangani `Result` seolah-olah varian `Err` mungkin terjadi karena compiler tidak cukup pintar untuk melihat bahwa string ini selalu alamat IP yang valid. Jika string alamat IP berasal dari user alih-alih di-hardcode ke dalam program dan karenanya _memang_ punya kemungkinan gagal, kita pasti ingin menangani `Result` dengan cara yang lebih robust. Menyebutkan asumsi bahwa alamat IP ini di-hardcode akan mendorong kita untuk mengubah `expect` menjadi kode error handling yang lebih baik jika, di masa depan, kita perlu mendapatkan alamat IP dari sumber lain.

### Panduan untuk Error Handling

Sebaiknya kodemu panic saat ada kemungkinan kodemu berakhir dalam bad state. Dalam konteks ini, _bad state_ adalah ketika suatu asumsi, jaminan, kontrak, atau invariant telah dilanggar, seperti ketika nilai tidak valid, nilai yang bertentangan, atau nilai yang hilang diberikan ke kodemu—ditambah satu atau lebih dari yang berikut:

- Bad state tersebut adalah sesuatu yang tidak terduga, bukan sesuatu yang kemungkinan akan terjadi sesekali, seperti user memasukkan data dalam format yang salah.
- Kodemu setelah titik ini perlu mengandalkan bahwa ia tidak berada dalam bad state ini, alih-alih memeriksa masalahnya di setiap langkah.
- Tidak ada cara yang baik untuk mengodekan informasi ini dalam tipe yang kamu gunakan. Kita akan membahas contoh tentang apa yang kita maksud di [“Encoding States and Behavior as Types”][encoding]<!-- ignore --> di Bab 18.

Jika seseorang memanggil kodemu dan memberikan nilai yang tidak masuk akal, sebaiknya kembalikan error jika kamu bisa agar user library dapat memutuskan apa yang ingin mereka lakukan dalam kasus tersebut. Namun, dalam kasus di mana melanjutkan bisa jadi tidak aman atau berbahaya, pilihan terbaik mungkin adalah memanggil `panic!` dan memberi tahu orang yang menggunakan library-mu tentang bug di kode mereka agar mereka bisa memperbaikinya selama pengembangan. Serupa dengan itu, `panic!` sering kali tepat jika kamu memanggil kode eksternal yang di luar kendalimu dan mengembalikan state tidak valid yang tidak punya cara untuk kamu perbaiki.

Namun, ketika kegagalan sudah diperkirakan, lebih tepat mengembalikan `Result` daripada memanggil `panic!`. Contohnya termasuk parser yang diberi data yang malformed atau HTTP request yang mengembalikan status yang menandakan kamu telah mencapai rate limit. Dalam kasus ini, mengembalikan `Result` menandakan bahwa kegagalan adalah kemungkinan yang diperkirakan yang harus diputuskan cara penanganannya oleh kode yang memanggil.

Ketika kodemu melakukan operasi yang bisa membahayakan user jika dipanggil dengan nilai tidak valid, kodemu harus memverifikasi bahwa nilainya valid terlebih dahulu dan panic jika nilainya tidak valid. Ini sebagian besar untuk alasan keamanan: Mencoba mengoperasikan data tidak valid bisa mengekspos kodemu terhadap kerentanan. Ini adalah alasan utama standard library akan memanggil `panic!` jika kamu mencoba mengakses memori di luar batas: Mencoba mengakses memori yang bukan milik struktur data saat ini adalah masalah keamanan yang umum. Function sering kali punya _contract_: Perilakunya hanya dijamin jika input memenuhi persyaratan tertentu. Panic ketika kontrak dilanggar masuk akal karena pelanggaran kontrak selalu menandakan bug di sisi pemanggil, dan itu bukan jenis error yang kamu ingin kode pemanggil harus tangani secara eksplisit. Faktanya, tidak ada cara yang wajar bagi kode pemanggil untuk pulih; _programmer_ pemanggil perlu memperbaiki kodenya. Kontrak untuk sebuah function, terutama ketika pelanggarannya akan menyebabkan panic, harus dijelaskan dalam dokumentasi API untuk function tersebut.

Namun, memiliki banyak pemeriksaan error di semua function-mu akan menjadi verbose dan menjengkelkan. Untungnya, kamu bisa menggunakan type system Rust (dan karenanya pemeriksaan tipe yang dilakukan compiler) untuk melakukan banyak pemeriksaan untukmu. Jika function-mu punya tipe tertentu sebagai parameter, kamu bisa melanjutkan logika kodemu dengan mengetahui bahwa compiler telah memastikan kamu punya nilai yang valid. Misalnya, jika kamu punya sebuah tipe alih-alih `Option`, programmu mengharapkan ada _sesuatu_ alih-alih _tidak ada_. Kodemu kemudian tidak perlu menangani dua kasus untuk varian `Some` dan `None`: Ia hanya akan punya satu kasus untuk pasti memiliki nilai. Kode yang mencoba memberikan tidak ada apa-apa ke function-mu bahkan tidak akan compile, jadi function-mu tidak perlu memeriksa kasus itu saat runtime. Contoh lain adalah menggunakan tipe integer unsigned seperti `u32`, yang memastikan bahwa parameternya tidak pernah negatif.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-custom-types-for-validation"></a>

### Custom Type untuk Validasi

Mari kita bawa ide menggunakan type system Rust untuk memastikan kita punya nilai yang valid selangkah lebih jauh dan melihat pembuatan custom type untuk validasi. Ingat kembali guessing game di Bab 2 di mana kode kita meminta user menebak angka antara 1 dan 100. Kita tidak pernah memvalidasi bahwa tebakan user berada di antara angka-angka tersebut sebelum membandingkannya dengan angka rahasia kita; kita hanya memvalidasi bahwa tebakannya positif. Dalam kasus ini, konsekuensinya tidak terlalu parah: Output kita “Too high” atau “Too low” tetap akan benar. Tapi akan menjadi peningkatan yang berguna untuk membimbing user menuju tebakan yang valid dan memiliki perilaku berbeda ketika user menebak angka di luar rentang versus ketika user mengetik, misalnya, huruf.

Salah satu cara untuk melakukan ini adalah mem-parse tebakan sebagai `i32` alih-alih hanya `u32` untuk memungkinkan angka yang berpotensi negatif, lalu menambahkan pemeriksaan bahwa angka tersebut berada dalam rentang, seperti ini:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch09-error-handling/no-listing-09-guess-out-of-range/src/main.rs:here}}
```

</Listing>

Ekspresi `if` memeriksa apakah nilai kita di luar rentang, memberi tahu user tentang masalahnya, dan memanggil `continue` untuk memulai iterasi loop berikutnya dan meminta tebakan lain. Setelah ekspresi `if`, kita bisa melanjutkan perbandingan antara `guess` dan angka rahasia dengan mengetahui bahwa `guess` berada di antara 1 dan 100.

Namun, ini bukan solusi yang ideal: Jika sangat kritis bahwa program hanya beroperasi pada nilai antara 1 dan 100, dan program tersebut punya banyak function dengan persyaratan ini, memiliki pemeriksaan seperti ini di setiap function akan melelahkan (dan mungkin memengaruhi performa).

Sebagai gantinya, kita bisa membuat tipe baru di module khusus dan menaruh validasinya di sebuah function untuk membuat instance tipe tersebut alih-alih mengulang validasi di mana-mana. Dengan begitu, aman bagi function untuk menggunakan tipe baru tersebut di signature-nya dan dengan percaya diri menggunakan nilai yang mereka terima. Listing 9-13 menunjukkan salah satu cara mendefinisikan tipe `Guess` yang hanya akan membuat instance `Guess` jika function `new` menerima nilai antara 1 dan 100.

<Listing number="9-13" caption="Tipe `Guess` yang hanya akan melanjutkan dengan nilai antara 1 dan 100" file-name="src/guessing_game.rs">

```rust
{{#rustdoc_include ../listings/ch09-error-handling/listing-09-13/src/guessing_game.rs}}
```

</Listing>

Perhatikan bahwa kode ini di *src/guessing_game.rs* bergantung pada penambahan deklarasi module `mod guessing_game;` di *src/lib.rs* yang tidak kami tampilkan di sini. Di dalam file module baru ini, kita mendefinisikan struct bernama `Guess` yang punya field bernama `value` yang menyimpan `i32`. Di sinilah angka akan disimpan.

Kemudian, kita mengimplementasikan associated function bernama `new` pada `Guess` yang membuat instance nilai `Guess`. Function `new` didefinisikan memiliki satu parameter bernama `value` bertipe `i32` dan mengembalikan `Guess`. Kode di body function `new` menguji `value` untuk memastikan nilainya antara 1 dan 100. Jika `value` tidak lolos uji ini, kita memanggil `panic!`, yang akan memberi tahu programmer yang menulis kode pemanggil bahwa mereka punya bug yang perlu diperbaiki, karena membuat `Guess` dengan `value` di luar rentang ini akan melanggar kontrak yang diandalkan `Guess::new`. Kondisi di mana `Guess::new` mungkin panic harus dibahas dalam dokumentasi API yang menghadap publik; kita akan membahas konvensi dokumentasi yang menandakan kemungkinan `panic!` dalam dokumentasi API yang kamu buat di Bab 14. Jika `value` lolos uji, kita membuat `Guess` baru dengan field `value`-nya diatur ke parameter `value` dan mengembalikan `Guess`.

Selanjutnya, kita mengimplementasikan method bernama `value` yang meminjam `self`, tidak punya parameter lain, dan mengembalikan `i32`. Method seperti ini kadang disebut _getter_ karena tujuannya adalah mengambil sebagian data dari field-nya dan mengembalikannya. Method publik ini diperlukan karena field `value` dari struct `Guess` bersifat private. Penting bahwa field `value` bersifat private agar kode yang menggunakan struct `Guess` tidak diizinkan mengatur `value` secara langsung: Kode di luar module `guessing_game` _harus_ menggunakan function `Guess::new` untuk membuat instance `Guess`, sehingga memastikan tidak ada cara bagi `Guess` untuk memiliki `value` yang belum diperiksa oleh kondisi di function `Guess::new`.

Sebuah function yang punya parameter atau mengembalikan hanya angka antara 1 dan 100 kemudian bisa mendeklarasikan di signature-nya bahwa ia menerima atau mengembalikan `Guess` alih-alih `i32` dan tidak perlu melakukan pemeriksaan tambahan apa pun di body-nya.

## Ringkasan

Fitur error handling di Rust dirancang untuk membantumu menulis kode yang lebih tangguh. Macro `panic!` menandakan bahwa programmu berada dalam kondisi yang tidak bisa ditangani dan memungkinkanmu memberi tahu proses untuk berhenti alih-alih mencoba melanjutkan dengan nilai yang tidak valid atau salah. Enum `Result` menggunakan sistem tipe Rust untuk menunjukkan bahwa suatu operasi mungkin gagal dengan cara yang bisa dipulihkan oleh kodemu. Kamu bisa menggunakan `Result` untuk memberi tahu kode yang memanggil kodemu bahwa kode tersebut juga perlu menangani kemungkinan berhasil atau gagal. Menggunakan `panic!` dan `Result` pada situasi yang tepat akan membuat kodemu lebih andal dalam menghadapi masalah yang tak terhindarkan.

Sekarang setelah kamu melihat cara-cara berguna di mana standard library menggunakan generic dengan enum `Option` dan `Result`, kita akan membahas bagaimana generic bekerja dan bagaimana kamu bisa menggunakannya dalam kodemu.

[encoding]: ch18-03-oo-design-patterns.html#encoding-states-and-behavior-as-types
