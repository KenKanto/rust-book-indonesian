## Futures dan Sintaks Async

Elemen kunci dari pemrograman asinkron di Rust adalah _futures_ serta keyword `async` dan `await` milik Rust.

Sebuah _future_ adalah nilai yang mungkin belum siap sekarang tetapi akan menjadi siap pada suatu titik di masa depan. (Konsep yang sama muncul di banyak bahasa, kadang dengan nama lain seperti _task_ atau _promise_.) Rust menyediakan trait `Future` sebagai building block sehingga berbagai operasi async dapat diimplementasikan dengan struktur data yang berbeda tetapi dengan interface yang sama. Di Rust, futures adalah tipe yang mengimplementasikan trait `Future`. Setiap future menyimpan informasinya sendiri tentang kemajuan yang telah dicapai dan apa arti "siap".

Kamu bisa menerapkan keyword `async` pada block dan function untuk menyatakan bahwa keduanya dapat diinterupsi dan dilanjutkan kembali. Di dalam async block atau async function, kamu bisa menggunakan keyword `await` untuk _await sebuah future_ (yaitu, menunggunya sampai menjadi siap). Setiap titik di mana kamu meng-await sebuah future di dalam async block atau function adalah tempat potensial bagi block atau function tersebut untuk berhenti sejenak dan dilanjutkan kembali. Proses memeriksa sebuah future untuk melihat apakah nilainya sudah tersedia disebut _polling_.

Beberapa bahasa lain, seperti C# dan JavaScript, juga menggunakan keyword `async` dan `await` untuk pemrograman async. Jika kamu familiar dengan bahasa-bahasa tersebut, kamu mungkin menyadari beberapa perbedaan signifikan dalam cara Rust menangani sintaksnya. Itu ada alasannya, seperti yang akan kita lihat!

Saat menulis async Rust, kita menggunakan keyword `async` dan `await` hampir sepanjang waktu. Rust meng-compile keduanya menjadi kode yang setara menggunakan trait `Future`, mirip seperti ia meng-compile loop `for` menjadi kode yang setara menggunakan trait `Iterator`. Namun, karena Rust menyediakan trait `Future`, kamu juga bisa mengimplementasikannya untuk tipe data milikmu sendiri saat kamu membutuhkannya. Banyak function yang akan kita lihat di sepanjang bab ini mengembalikan tipe dengan implementasi `Future` miliknya sendiri. Kita akan kembali ke definisi trait tersebut di akhir bab dan menggali lebih dalam cara kerjanya, tetapi ini sudah cukup detail untuk membuat kita terus maju.

Ini semua mungkin terasa agak abstrak, jadi mari kita tulis program async pertama kita: sebuah web scraper kecil. Kita akan memasukkan dua URL dari command line, mengambil keduanya secara bersamaan, dan mengembalikan hasil dari salah satu yang selesai lebih dulu. Contoh ini akan memiliki cukup banyak sintaks baru, tetapi jangan khawatir—kita akan menjelaskan semua yang perlu kamu ketahui seiring berjalannya pembahasan.

## Program Async Pertama Kita

Supaya fokus bab ini tetap pada pembelajaran async dan bukan mengurus berbagai bagian ekosistem, kita sudah membuat crate `trpl` (`trpl` singkatan dari "The Rust Programming Language"). Crate ini me-re-export semua tipe, trait, dan function yang kamu butuhkan, terutama dari crate [`futures`][futures-crate]<!-- ignore --> dan [`tokio`][tokio]<!-- ignore -->. Crate `futures` adalah rumah resmi untuk eksperimen Rust dalam kode async, dan sebenarnya di sinilah trait `Future` pertama kali dirancang. Tokio adalah runtime async yang paling banyak dipakai di Rust saat ini, terutama untuk aplikasi web. Ada runtime lain yang juga bagus di luar sana, dan mungkin lebih cocok untuk kebutuhanmu. Kita memakai crate `tokio` di balik layar untuk `trpl` karena sudah teruji dengan baik dan banyak digunakan.

Dalam beberapa kasus, `trpl` juga mengganti nama atau membungkus API aslinya supaya kamu tetap fokus pada detail yang relevan dengan bab ini. Kalau kamu ingin memahami apa yang dilakukan crate ini, kami sarankan kamu melihat [source code-nya][crate-source]. Kamu bisa melihat dari crate mana setiap re-export berasal, dan kami sudah meninggalkan banyak komentar yang menjelaskan apa yang dilakukan crate ini.

Buat project binary baru bernama `hello-async` dan tambahkan crate `trpl` sebagai dependency:

```console
$ cargo new hello-async
$ cd hello-async
$ cargo add trpl
```

Sekarang kita bisa memakai berbagai bagian yang disediakan `trpl` untuk menulis program async pertama kita. Kita akan membangun tool command line kecil yang mengambil dua halaman web, mengambil elemen `<title>` dari masing-masing, dan mencetak judul dari halaman mana pun yang menyelesaikan seluruh proses itu lebih dulu.

### Mendefinisikan Function page_title

Mari mulai dengan menulis function yang menerima satu URL halaman sebagai parameter, membuat request ke URL itu, dan mengembalikan teks dari elemen `<title>` (lihat Listing 17-1).

<Listing number="17-1" file-name="src/main.rs" caption="Mendefinisikan function async untuk mendapatkan elemen title dari sebuah halaman HTML">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-01/src/main.rs:all}}
```

</Listing>

Pertama, kita mendefinisikan function bernama `page_title` dan menandainya dengan keyword `async`. Lalu kita memakai function `trpl::get` untuk mengambil URL apa pun yang diberikan dan menambahkan keyword `await` untuk menunggu response-nya. Untuk mendapatkan teks dari `response`, kita memanggil method `text`-nya dan sekali lagi menunggunya dengan keyword `await`. Kedua langkah ini bersifat asynchronous. Untuk function `get`, kita harus menunggu server mengirimkan bagian pertama dari response-nya, yang akan mencakup HTTP header, cookie, dan sebagainya dan bisa dikirim terpisah dari body response. Terutama kalau body-nya sangat besar, bisa butuh waktu sampai semuanya tiba. Karena kita harus menunggu _seluruh_ response tiba, method `text` juga async.

Kita harus secara eksplisit menunggu kedua future ini, karena future di Rust bersifat _lazy_: mereka tidak melakukan apa pun sampai kamu memintanya dengan keyword `await`. (Bahkan, Rust akan menampilkan compiler warning kalau kamu tidak memakai sebuah future.) Ini mungkin mengingatkanmu pada pembahasan iterator di bagian [“Processing a Series of Items with Iterators”][iterators-lazy]<!-- ignore --> di Bab 13. Iterator tidak melakukan apa pun kecuali kamu memanggil method `next`-nya—baik secara langsung maupun dengan memakai `for` loop atau method seperti `map` yang memakai `next` di balik layar. Begitu juga, future tidak melakukan apa pun kecuali kamu secara eksplisit memintanya. Sifat lazy ini memungkinkan Rust menghindari menjalankan kode async sampai benar-benar dibutuhkan.

> Catatan: Ini berbeda dari perilaku yang kita lihat saat memakai `thread::spawn` di bagian [“Creating a New Thread with spawn”][thread-spawn]<!-- ignore --> di Bab 16, di mana closure yang kita berikan ke thread lain langsung mulai berjalan. Ini juga berbeda dari cara banyak bahasa lain menangani async. Tapi ini penting agar Rust bisa memberikan jaminan performanya, sama seperti pada iterator.

Setelah kita punya `response_text`, kita bisa mem-parse-nya menjadi instance dari tipe `Html` memakai `Html::parse`. Alih-alih string mentah, sekarang kita punya tipe data yang bisa kita pakai untuk bekerja dengan HTML sebagai struktur data yang lebih kaya. Secara khusus, kita bisa memakai method `select_first` untuk menemukan instance pertama dari CSS selector tertentu. Dengan memberikan string `"title"`, kita akan mendapatkan elemen `<title>` pertama di dokumen, kalau ada. Karena mungkin tidak ada elemen yang cocok, `select_first` mengembalikan `Option<ElementRef>`. Terakhir, kita memakai method `Option::map`, yang memungkinkan kita bekerja dengan item di dalam `Option` kalau ada, dan tidak melakukan apa pun kalau tidak ada. (Kita juga bisa memakai ekspresi `match` di sini, tapi `map` lebih idiomatik.) Di dalam body function yang kita berikan ke `map`, kita memanggil `inner_html` pada `title` untuk mendapatkan kontennya, yang berupa `String`. Setelah semuanya selesai, kita punya `Option<String>`.

Perhatikan bahwa keyword `await` di Rust berada _setelah_ ekspresi yang kamu tunggu, bukan sebelumnya. Artinya, ini adalah keyword _postfix_. Ini mungkin berbeda dari yang biasa kamu gunakan kalau kamu pernah memakai `async` di bahasa lain, tapi di Rust ini membuat rantai method jauh lebih nyaman digunakan. Hasilnya, kita bisa mengubah body `page_title` untuk merangkai pemanggilan function `trpl::get` dan `text` dengan `await` di antaranya, seperti yang ditunjukkan di Listing 17-2.

<Listing number="17-2" file-name="src/main.rs" caption="Merangkai dengan keyword `await`">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-02/src/main.rs:chaining}}
```

</Listing>

Dengan itu, kita berhasil menulis function async pertama kita! Sebelum kita menambahkan kode di `main` untuk memanggilnya, mari kita bahas sedikit lebih banyak tentang apa yang sudah kita tulis dan apa artinya.

Ketika Rust melihat sebuah _block_ yang ditandai dengan keyword `async`, ia meng-compile-nya menjadi tipe data anonim yang unik yang mengimplementasikan trait `Future`. Ketika Rust melihat sebuah _function_ yang ditandai dengan `async`, ia meng-compile-nya menjadi function non-async yang body-nya adalah block async. Tipe return dari function async adalah tipe data anonim yang dibuat compiler untuk block async tersebut.

Jadi, menulis `async fn` setara dengan menulis function yang mengembalikan sebuah _future_ dari tipe return-nya. Bagi compiler, definisi function seperti `async fn page_title` di Listing 17-1 kira-kira setara dengan function non-async yang didefinisikan seperti ini:

```rust
# extern crate trpl; // required for mdbook test
use std::future::Future;
use trpl::Html;

fn page_title(url: &str) -> impl Future<Output = Option<String>> {
    async move {
        let text = trpl::get(url).await.text().await;
        Html::parse(&text)
            .select_first("title")
            .map(|title| title.inner_html())
    }
}
```

Mari kita telusuri setiap bagian dari versi yang sudah ditransformasi ini:

- Ia memakai sintaks `impl Trait` yang kita bahas di Bab 10 pada bagian [“Traits as Parameters”][impl-trait]<!-- ignore -->.
- Nilai yang dikembalikan mengimplementasikan trait `Future` dengan associated type `Output`. Perhatikan bahwa tipe `Output` adalah `Option<String>`, yang sama dengan tipe return asli dari versi `async fn` dari `page_title`.
- Semua kode yang dipanggil di body function asli dibungkus dalam block `async move`. Ingat bahwa block adalah ekspresi. Seluruh block ini adalah ekspresi yang dikembalikan dari function.
- Block async ini menghasilkan nilai dengan tipe `Option<String>`, seperti yang baru dijelaskan. Nilai itu cocok dengan tipe `Output` di tipe return. Ini sama seperti block lain yang pernah kamu lihat.
- Body function yang baru adalah block `async move` karena cara ia memakai parameter `url`. (Kita akan membahas jauh lebih banyak tentang `async` versus `async move` nanti di bab ini.)

Sekarang kita bisa memanggil `page_title` di `main`.

<!-- Old headings. Do not remove or links may break. -->

<a id ="determining-a-single-pages-title"></a>

### Menjalankan Function Async dengan Runtime

Sebagai permulaan, kita akan mendapatkan judul untuk satu halaman, ditunjukkan di Listing 17-3. Sayangnya, kode ini belum bisa di-compile.

<Listing number="17-3" file-name="src/main.rs" caption="Memanggil function `page_title` dari `main` dengan argumen yang diberikan pengguna">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-03/src/main.rs:main}}
```

</Listing>

Kita mengikuti pola yang sama yang kita pakai untuk mendapatkan command line argument di bagian [“Accepting Command Line Arguments”][cli-args]<!-- ignore --> di Bab 12. Lalu kita memberikan argumen URL ke `page_title` dan menunggu hasilnya. Karena nilai yang dihasilkan future adalah `Option<String>`, kita memakai ekspresi `match` untuk mencetak pesan yang berbeda tergantung apakah halaman itu punya `<title>`.

Satu-satunya tempat kita bisa memakai keyword `await` adalah di function atau block async, dan Rust tidak akan membiarkan kita menandai function `main` yang spesial sebagai `async`.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-03
cargo build
copy just the compiler error
-->

```text
error[E0752]: `main` function is not allowed to be `async`
 --> src/main.rs:6:1
  |
6 | async fn main() {
  | ^^^^^^^^^^^^^^^ `main` function is not allowed to be `async`
```

Alasan `main` tidak bisa ditandai `async` adalah karena kode async membutuhkan sebuah _runtime_: crate Rust yang mengelola detail eksekusi kode asynchronous. Function `main` sebuah program bisa _menginisialisasi_ runtime, tapi ia bukan runtime itu sendiri. (Kita akan melihat lebih banyak tentang mengapa demikian sebentar lagi.) Setiap program Rust yang menjalankan kode async punya setidaknya satu tempat di mana ia menyiapkan runtime yang menjalankan future-future tersebut.

Sebagian besar bahasa yang mendukung async membundel runtime, tapi Rust tidak. Sebagai gantinya, ada banyak runtime async berbeda yang tersedia, masing-masing dengan tradeoff berbeda yang cocok untuk use case yang ditargetkannya. Misalnya, web server berthroughput tinggi dengan banyak core CPU dan RAM besar punya kebutuhan yang sangat berbeda dari mikrokontroler dengan satu core, RAM kecil, dan tanpa kemampuan alokasi heap. Crate yang menyediakan runtime tersebut juga sering menyediakan versi async dari fungsionalitas umum seperti file atau network I/O.

Di sini, dan sepanjang sisa bab ini, kita akan memakai function `block_on` dari crate `trpl`, yang menerima sebuah future sebagai argumen dan memblokir thread saat ini sampai future ini berjalan hingga selesai. Di balik layar, memanggil `block_on` menyiapkan runtime memakai crate `tokio` yang dipakai untuk menjalankan future yang diberikan (perilaku `block_on` dari crate `trpl` mirip dengan function `block_on` dari crate runtime lain). Setelah future selesai, `block_on` mengembalikan nilai apa pun yang dihasilkan future tersebut.

Kita bisa memberikan future yang dikembalikan `page_title` langsung ke `block_on` dan, setelah selesai, kita bisa melakukan match pada `Option<String>` yang dihasilkan seperti yang kita coba lakukan di Listing 17-3. Namun, untuk sebagian besar contoh di bab ini (dan sebagian besar kode async di dunia nyata), kita akan melakukan lebih dari sekadar satu pemanggilan function async, jadi sebagai gantinya kita akan memberikan block `async` dan secara eksplisit menunggu hasil pemanggilan `page_title`, seperti di Listing 17-4.

<Listing number="17-4" caption="Menunggu block async dengan `trpl::block_on`" file-name="src/main.rs">

<!-- should_panic,noplayground because mdbook test does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-04/src/main.rs:run}}
```

</Listing>

Ketika kita menjalankan kode ini, kita mendapatkan perilaku yang kita harapkan di awal:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-04
cargo build # skip all the build noise
cargo run -- "https://www.rust-lang.org"
# copy the output here
-->

```console
$ cargo run -- "https://www.rust-lang.org"
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.05s
     Running `target/debug/async_await 'https://www.rust-lang.org'`
The title for https://www.rust-lang.org was
            Rust Programming Language
```

Fiuh—akhirnya kita punya kode async yang berfungsi! Tapi sebelum kita menambahkan kode untuk mengadu dua situs satu sama lain, mari kita sebentar mengalihkan perhatian kembali ke bagaimana future bekerja.

Setiap _await point_—yaitu, setiap tempat di mana kode memakai keyword `await`—mewakili tempat di mana kontrol dikembalikan ke runtime. Supaya itu bisa bekerja, Rust perlu melacak state yang terlibat dalam block async sehingga runtime bisa memulai pekerjaan lain dan kemudian kembali ketika siap untuk mencoba memajukan yang pertama lagi. Ini adalah state machine yang tak terlihat, seolah-olah kamu menulis enum seperti ini untuk menyimpan state saat ini di setiap await point:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-state-machine/src/lib.rs:enum}}
```

Menulis kode untuk bertransisi antar setiap state secara manual akan melelahkan dan rawan error, terutama ketika kamu perlu menambahkan lebih banyak fungsionalitas dan lebih banyak state ke kode nanti. Untungnya, compiler Rust membuat dan mengelola struktur data state machine untuk kode async secara otomatis. Aturan borrowing dan ownership normal seputar struktur data tetap berlaku, dan senangnya, compiler juga menangani pengecekannya untuk kita dan memberikan pesan error yang berguna. Kita akan membahas beberapa di antaranya nanti di bab ini.

Pada akhirnya, sesuatu harus menjalankan state machine ini, dan sesuatu itu adalah runtime. (Inilah sebabnya kamu mungkin menemukan penyebutan _executor_ saat mencari tentang runtime: executor adalah bagian dari runtime yang bertanggung jawab menjalankan kode async.)

Sekarang kamu bisa melihat mengapa compiler menghentikan kita dari menjadikan `main` sendiri sebagai function async di Listing 17-3. Kalau `main` adalah function async, sesuatu yang lain perlu mengelola state machine untuk future apa pun yang dikembalikan `main`, tapi `main` adalah titik awal program! Sebagai gantinya, kita memanggil function `trpl::block_on` di `main` untuk menyiapkan runtime dan menjalankan future yang dikembalikan block `async` sampai selesai.

> Catatan: Beberapa runtime menyediakan macro sehingga kamu _bisa_ menulis function `main` async. Macro tersebut menulis ulang `async fn main() { ... }` menjadi `fn main` biasa, yang melakukan hal yang sama seperti yang kita lakukan secara manual di Listing 17-4: memanggil function yang menjalankan future hingga selesai seperti yang dilakukan `trpl::block_on`.

Sekarang mari kita satukan semua bagian ini dan lihat bagaimana kita bisa menulis kode concurrent.

<!-- Old headings. Do not remove or links may break. -->

<a id="racing-our-two-urls-against-each-other"></a>

### Mengadu Dua URL Satu Sama Lain Secara Concurrent

Di Listing 17-5, kita memanggil `page_title` dengan dua URL berbeda yang diberikan dari command line dan mengadunya dengan memilih future mana pun yang selesai lebih dulu.

<Listing number="17-5" caption="Memanggil `page_title` untuk dua URL untuk melihat mana yang kembali lebih dulu" file-name="src/main.rs">

<!-- should_panic,noplayground because mdbook does not pass args -->

```rust,should_panic,noplayground
{{#rustdoc_include ../listings/ch17-async-await/listing-17-05/src/main.rs:all}}
```

</Listing>

Kita mulai dengan memanggil `page_title` untuk masing-masing URL yang diberikan pengguna. Kita menyimpan future yang dihasilkan sebagai `title_fut_1` dan `title_fut_2`. Ingat, ini belum melakukan apa pun, karena future bersifat lazy dan kita belum menunggunya. Lalu kita memberikan future-future tersebut ke `trpl::select`, yang mengembalikan nilai untuk menunjukkan future mana yang diberikan padanya yang selesai lebih dulu.

> Catatan: Di balik layar, `trpl::select` dibangun di atas function `select` yang lebih umum yang didefinisikan di crate `futures`. Function `select` dari crate `futures` bisa melakukan banyak hal yang tidak bisa dilakukan function `trpl::select`, tapi ia juga punya beberapa kompleksitas tambahan yang bisa kita lewati untuk sekarang.

Kedua future sama-sama bisa "menang" secara sah, jadi tidak masuk akal untuk mengembalikan `Result`. Sebagai gantinya, `trpl::select` mengembalikan tipe yang belum pernah kita lihat, `trpl::Either`. Tipe `Either` agak mirip dengan `Result` karena ia punya dua kasus. Berbeda dengan `Result`, bagaimanapun, tidak ada gagasan sukses atau gagal yang tertanam di `Either`. Sebagai gantinya, ia memakai `Left` dan `Right` untuk menunjukkan "salah satu atau yang lain":

```rust
enum Either<A, B> {
    Left(A),
    Right(B),
}
```

Function `select` mengembalikan `Left` dengan output future tersebut kalau argumen pertama menang, dan `Right` dengan output argumen future kedua kalau _yang itu_ menang. Ini cocok dengan urutan argumen saat memanggil function: argumen pertama berada di kiri argumen kedua.

Kita juga memperbarui `page_title` untuk mengembalikan URL yang sama yang diberikan. Dengan begitu, kalau halaman yang kembali lebih dulu tidak punya `<title>` yang bisa kita selesaikan, kita tetap bisa mencetak pesan yang bermakna. Dengan informasi itu tersedia, kita menutupnya dengan memperbarui output `println!` kita untuk menunjukkan baik URL mana yang selesai lebih dulu maupun apa, kalau ada, `<title>` untuk halaman web di URL tersebut.

Kamu sekarang sudah membangun web scraper kecil yang berfungsi! Pilih beberapa URL dan jalankan tool command line-nya. Kamu mungkin menemukan bahwa beberapa situs secara konsisten lebih cepat dari yang lain, sementara dalam kasus lain situs yang lebih cepat bervariasi dari satu run ke run berikutnya. Yang lebih penting, kamu sudah mempelajari dasar-dasar bekerja dengan future, jadi sekarang kita bisa menggali lebih dalam tentang apa yang bisa kita lakukan dengan async.

[impl-trait]: ch10-02-traits.html#traits-as-parameters
[iterators-lazy]: ch13-02-iterators.html
[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[cli-args]: ch12-01-accepting-command-line-arguments.html

<!-- TODO: map source link version to version of Rust? -->

[crate-source]: https://github.com/rust-lang/book/tree/main/packages/trpl
[futures-crate]: https://crates.io/crates/futures
[tokio]: https://tokio.rs
