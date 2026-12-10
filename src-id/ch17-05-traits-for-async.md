<!-- Old headings. Do not remove or links may break. -->

<a id="digging-into-the-traits-for-async"></a>

## Melihat Lebih Dekat Trait-trait untuk Async

Sepanjang bab ini, kita telah menggunakan trait `Future`, `Stream`, dan `StreamExt` dengan berbagai cara. Sejauh ini, kita menghindari masuk terlalu jauh ke detail bagaimana mereka bekerja atau bagaimana mereka saling terhubung, yang biasanya tidak masalah untuk pekerjaan Rust sehari-hari. Namun, kadang-kadang kamu akan menemui situasi di mana kamu perlu memahami beberapa detail trait ini lebih lanjut, bersama dengan tipe `Pin` dan trait `Unpin`. Di bagian ini, kita akan menggali secukupnya untuk membantu dalam skenario tersebut, tetap menyisakan pembahasan yang _benar-benar_ mendalam untuk dokumentasi lain.

<!-- Old headings. Do not remove or links may break. -->

<a id="future"></a>

### Trait `Future`

Mari kita mulai dengan melihat lebih dekat bagaimana trait `Future` bekerja. Berikut cara Rust mendefinisikannya:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

Definisi trait itu mencakup banyak tipe baru dan juga beberapa sintaks yang belum pernah kita lihat sebelumnya, jadi mari kita telusuri definisinya bagian demi bagian.

Pertama, associated type `Output` milik `Future` menyatakan apa yang dihasilkan oleh future tersebut. Ini analog dengan associated type `Item` untuk trait `Iterator`. Kedua, `Future` memiliki method `poll`, yang mengambil reference `Pin` khusus untuk parameter `self`-nya dan mutable reference ke tipe `Context`, serta mengembalikan `Poll<Self::Output>`. Kita akan membahas lebih lanjut tentang `Pin` dan `Context` sebentar lagi. Untuk sekarang, mari kita fokus pada apa yang dikembalikan method tersebut, yaitu tipe `Poll`:

```rust
pub enum Poll<T> {
    Ready(T),
    Pending,
}
```

Tipe `Poll` ini mirip dengan `Option`. Ia memiliki satu variant yang memiliki nilai, `Ready(T)`, dan satu yang tidak, `Pending`. Namun, `Poll` berarti sesuatu yang cukup berbeda dari `Option`! Variant `Pending` menunjukkan bahwa future masih memiliki pekerjaan yang harus dilakukan, jadi pemanggil perlu memeriksa lagi nanti. Variant `Ready` menunjukkan bahwa `Future` telah menyelesaikan pekerjaannya dan nilai `T` tersedia.

> Catatan: Jarang sekali kita perlu memanggil `poll` secara langsung, tetapi jika kamu memang perlu melakukannya, ingatlah bahwa pada sebagian besar future, pemanggil tidak boleh memanggil `poll` lagi setelah future mengembalikan `Ready`. Banyak future akan panic jika di-poll lagi setelah menjadi ready. Future yang aman untuk di-poll lagi akan menyatakannya secara eksplisit dalam dokumentasinya. Ini mirip dengan perilaku `Iterator::next`.

Ketika kamu melihat kode yang menggunakan `await`, Rust mengompilasinya di balik layar menjadi kode yang memanggil `poll`. Jika kamu melihat kembali Listing 17-4, di mana kita mencetak judul halaman untuk satu URL setelah selesai, Rust mengompilasinya menjadi sesuatu yang kira-kira (walaupun tidak persis) seperti ini:

```rust,ignore
match page_title(url).poll() {
    Ready(page_title) => match page_title {
        Some(title) => println!("The title for {url} was {title}"),
        None => println!("{url} had no title"),
    }
    Pending => {
        // But what goes here?
    }
}
```

Apa yang harus kita lakukan ketika future masih `Pending`? Kita memerlukan cara untuk mencoba lagi, dan lagi, dan lagi, sampai future akhirnya ready. Dengan kata lain, kita memerlukan sebuah loop:

```rust,ignore
let mut page_title_fut = page_title(url);
loop {
    match page_title_fut.poll() {
        Ready(value) => match page_title {
            Some(title) => println!("The title for {url} was {title}"),
            None => println!("{url} had no title"),
        }
        Pending => {
            // continue
        }
    }
}
```

Namun, jika Rust mengompilasinya menjadi kode persis seperti itu, setiap `await` akan bersifat blocking—persis kebalikan dari yang kita inginkan! Sebaliknya, Rust memastikan bahwa loop dapat menyerahkan kendali kepada sesuatu yang dapat menjeda pekerjaan pada future ini untuk mengerjakan future lain dan kemudian memeriksa yang ini lagi nanti. Seperti yang telah kita lihat, sesuatu itu adalah async runtime, dan pekerjaan penjadwalan serta koordinasi ini adalah salah satu tugas utamanya.

Di bagian [“Sending Data Between Two Tasks Using Message Passing”][message-passing]<!-- ignore -->, kita menjelaskan tentang menunggu `rx.recv`. Panggilan `recv` mengembalikan sebuah future, dan meng-await future tersebut akan mem-poll-nya. Kita mencatat bahwa runtime akan menjeda future sampai ia ready dengan `Some(message)` atau `None` ketika channel ditutup. Dengan pemahaman kita yang lebih mendalam tentang trait `Future`, dan khususnya `Future::poll`, kita dapat melihat bagaimana itu bekerja. Runtime mengetahui bahwa future belum ready ketika ia mengembalikan `Poll::Pending`. Sebaliknya, runtime mengetahui bahwa future _sudah_ ready dan memajukannya ketika `poll` mengembalikan `Poll::Ready(Some(message))` atau `Poll::Ready(None)`.

Detail persis bagaimana runtime melakukan itu berada di luar cakupan buku ini, tetapi kuncinya adalah melihat mekanisme dasar future: runtime _mem-poll_ setiap future yang menjadi tanggung jawabnya, menidurkan kembali future tersebut ketika ia belum ready.

<!-- Old headings. Do not remove or links may break. -->

<a id="pinning-and-the-pin-and-unpin-traits"></a>
<a id="the-pin-and-unpin-traits"></a>

### Tipe `Pin` dan Trait `Unpin`

Kembali di Listing 17-13, kita menggunakan macro `trpl::join!` untuk meng-await tiga future. Namun, umum terjadi ketika kita memiliki sebuah koleksi seperti vector yang berisi sejumlah future yang tidak diketahui sampai runtime. Mari kita ubah Listing 17-13 menjadi kode di Listing 17-23 yang menempatkan tiga future ke dalam sebuah vector dan memanggil fungsi `trpl::join_all`, yang belum akan dikompilasi.

<Listing number="17-23" caption="Awaiting futures in a collection"  file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-23/src/main.rs:here}}
```

</Listing>

Kita menempatkan setiap future di dalam sebuah `Box` untuk menjadikannya _trait object_, seperti yang kita lakukan di bagian “Returning Errors from `run`” di Bab 12. (Kita akan membahas trait object secara detail di Bab 18.) Menggunakan trait object memungkinkan kita memperlakukan setiap future anonim yang dihasilkan oleh tipe-tipe ini sebagai tipe yang sama, karena semuanya mengimplementasikan trait `Future`.

Ini mungkin mengejutkan. Lagi pula, tidak ada blok async yang mengembalikan apa pun, jadi masing-masing menghasilkan `Future<Output = ()>`. Ingatlah bahwa `Future` adalah sebuah trait, dan bahwa compiler membuat enum unik untuk setiap blok async, bahkan ketika mereka memiliki tipe output yang identik. Sama seperti kamu tidak dapat menempatkan dua struct tulisan tangan yang berbeda ke dalam sebuah `Vec`, kamu juga tidak dapat mencampur enum yang dihasilkan compiler.

Kemudian kita meneruskan koleksi future tersebut ke fungsi `trpl::join_all` dan meng-await hasilnya. Namun, ini tidak dikompilasi; berikut adalah bagian yang relevan dari pesan error-nya.

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-23
cargo build
copy *only* the final `error` block from the errors
-->

```text
error[E0277]: `dyn Future<Output = ()>` cannot be unpinned
  --> src/main.rs:48:33
   |
48 |         trpl::join_all(futures).await;
   |                                 ^^^^^ the trait `Unpin` is not implemented for `dyn Future<Output = ()>`
   |
   = note: consider using the `pin!` macro
           consider using `Box::pin` if you need to access the pinned value outside of the current scope
   = note: required for `Box<dyn Future<Output = ()>>` to implement `Future`
note: required by a bound in `futures_util::future::join_all::JoinAll`
  --> file:///home/.cargo/registry/src/index.crates.io-1949cf8c6b5b557f/futures-util-0.3.30/src/future/join_all.rs:29:8
   |
27 | pub struct JoinAll<F>
   |            ------- required by a bound in this struct
28 | where
29 |     F: Future,
   |        ^^^^^^ required by this bound in `JoinAll`
```

Catatan dalam pesan error ini memberi tahu kita bahwa kita harus menggunakan macro `pin!` untuk _mem-pin_ nilai-nilai tersebut, yang berarti menempatkannya di dalam tipe `Pin` yang menjamin nilai-nilai tersebut tidak akan dipindahkan di memori. Pesan error mengatakan bahwa pinning diperlukan karena `dyn Future<Output = ()>` perlu mengimplementasikan trait `Unpin` dan saat ini belum.

Fungsi `trpl::join_all` mengembalikan sebuah struct bernama `JoinAll`. Struct tersebut generic terhadap tipe `F`, yang dibatasi untuk mengimplementasikan trait `Future`. Meng-await future secara langsung dengan `await` akan mem-pin future tersebut secara implisit. Itulah sebabnya kita tidak perlu menggunakan `pin!` di mana-mana ketika kita ingin meng-await future.

Namun, di sini kita tidak meng-await future secara langsung. Sebaliknya, kita membangun future baru, JoinAll, dengan meneruskan koleksi future ke fungsi `join_all`. Signature untuk `join_all` mengharuskan tipe-tipe item dalam koleksi semuanya mengimplementasikan trait `Future`, dan `Box<T>` mengimplementasikan `Future` hanya jika `T` yang dibungkusnya adalah future yang mengimplementasikan trait `Unpin`.

Itu banyak sekali untuk dicerna! Untuk benar-benar memahaminya, mari kita menyelam sedikit lebih jauh ke bagaimana trait `Future` sebenarnya bekerja, khususnya seputar pinning. Lihat lagi definisi trait `Future`:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

pub trait Future {
    type Output;

    // Required method
    fn poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>;
}
```

Parameter `cx` dan tipe `Context`-nya adalah kunci bagaimana runtime benar-benar mengetahui kapan harus memeriksa future tertentu sambil tetap bersifat lazy. Sekali lagi, detail bagaimana itu bekerja berada di luar cakupan bab ini, dan kamu umumnya hanya perlu memikirkan hal ini ketika menulis implementasi `Future` kustom. Kita akan fokus pada tipe untuk `self`, karena ini adalah pertama kalinya kita melihat method di mana `self` memiliki anotasi tipe. Anotasi tipe untuk `self` bekerja seperti anotasi tipe untuk parameter fungsi lainnya tetapi dengan dua perbedaan utama:

- Ia memberi tahu Rust tipe apa `self` harus berupa agar method dapat dipanggil.
- Ia tidak bisa sembarang tipe. Ia dibatasi pada tipe tempat method diimplementasikan, sebuah reference atau smart pointer ke tipe tersebut, atau sebuah `Pin` yang membungkus reference ke tipe tersebut.

Kita akan melihat lebih banyak tentang sintaks ini di [Bab 18][ch-18]<!-- ignore -->. Untuk sekarang, cukup mengetahui bahwa jika kita ingin mem-poll sebuah future untuk memeriksa apakah ia `Pending` atau `Ready(Output)`, kita memerlukan mutable reference yang dibungkus `Pin` ke tipe tersebut.

`Pin` adalah wrapper untuk tipe-tipe mirip pointer seperti `&`, `&mut`, `Box`, dan `Rc`. (Secara teknis, `Pin` bekerja dengan tipe-tipe yang mengimplementasikan trait `Deref` atau `DerefMut`, tetapi ini secara efektif setara dengan hanya bekerja dengan reference dan smart pointer.) `Pin` bukanlah pointer itu sendiri dan tidak memiliki perilaku sendiri seperti yang dimiliki `Rc` dan `Arc` dengan reference counting; ia murni alat yang dapat digunakan compiler untuk menegakkan batasan pada penggunaan pointer.

Mengingat bahwa `await` diimplementasikan dalam bentuk panggilan ke `poll` mulai menjelaskan pesan error yang kita lihat sebelumnya, tetapi itu dalam hal `Unpin`, bukan `Pin`. Jadi bagaimana tepatnya `Pin` berhubungan dengan `Unpin`, dan mengapa `Future` memerlukan `self` berada dalam tipe `Pin` untuk memanggil `poll`?

Ingat dari bagian sebelumnya di bab ini bahwa serangkaian await point dalam sebuah future dikompilasi menjadi state machine, dan compiler memastikan bahwa state machine tersebut mengikuti semua aturan normal Rust seputar safety, termasuk borrowing dan ownership. Untuk membuat itu bekerja, Rust melihat data apa yang diperlukan antara satu await point dan baik await point berikutnya atau akhir blok async. Ia kemudian membuat variant yang sesuai dalam state machine yang dikompilasi. Setiap variant mendapatkan akses yang dibutuhkannya ke data yang akan digunakan di bagian kode sumber tersebut, baik dengan mengambil ownership data tersebut atau dengan mendapatkan mutable atau immutable reference ke data tersebut.

Sejauh ini, bagus: jika kita melakukan kesalahan tentang ownership atau reference dalam blok async tertentu, borrow checker akan memberi tahu kita. Ketika kita ingin memindahkan future yang sesuai dengan blok tersebut—seperti memindahkannya ke dalam `Vec` untuk diteruskan ke `join_all`—keadaan menjadi lebih rumit.

Ketika kita memindahkan sebuah future—baik dengan mendorongnya ke dalam struktur data untuk digunakan sebagai iterator dengan `join_all` atau dengan mengembalikannya dari sebuah fungsi—itu sebenarnya berarti memindahkan state machine yang dibuat Rust untuk kita. Dan tidak seperti sebagian besar tipe lain di Rust, future yang dibuat Rust untuk blok async dapat berakhir dengan reference ke dirinya sendiri di field-field dari variant mana pun, seperti yang ditunjukkan dalam ilustrasi yang disederhanakan pada Gambar 17-4.

<figure>

<img alt="A single-column, three-row table representing a future, fut1, which has data values 0 and 1 in the first two rows and an arrow pointing from the third row back to the second row, representing an internal reference within the future." src="img/trpl17-04.svg" class="center" />

<figcaption>Gambar 17-4: Tipe data yang mereferensikan dirinya sendiri</figcaption>

</figure>

Namun, secara default, objek apa pun yang memiliki reference ke dirinya sendiri tidak aman untuk dipindahkan, karena reference selalu menunjuk ke alamat memori aktual dari apa pun yang mereka rujuk (lihat Gambar 17-5). Jika kamu memindahkan struktur data itu sendiri, reference internal tersebut akan tertinggal menunjuk ke lokasi lama. Namun, lokasi memori itu sekarang tidak valid. Pertama, nilainya tidak akan diperbarui ketika kamu membuat perubahan pada struktur data. Kedua—yang lebih penting—komputer sekarang bebas menggunakan kembali memori itu untuk tujuan lain! Kamu bisa berakhir membaca data yang sama sekali tidak terkait nanti.

<figure>

<img alt="Two tables, depicting two futures, fut1 and fut2, each of which has one column and three rows, representing the result of having moved a future out of fut1 into fut2. The first, fut1, is grayed out, with a question mark in each index, representing unknown memory. The second, fut2, has 0 and 1 in the first and second rows and an arrow pointing from its third row back to the second row of fut1, representing a pointer that is referencing the old location in memory of the future before it was moved." src="img/trpl17-05.svg" class="center" />

<figcaption>Gambar 17-5: Hasil tidak aman dari memindahkan tipe data yang mereferensikan dirinya sendiri</figcaption>

</figure>

Secara teoritis, compiler Rust dapat mencoba memperbarui setiap reference ke sebuah objek setiap kali objek tersebut dipindahkan, tetapi itu bisa menambah banyak overhead performa, terutama jika seluruh jaringan reference perlu diperbarui. Jika kita bisa memastikan bahwa struktur data yang dimaksud _tidak berpindah di memori_, kita tidak perlu memperbarui reference apa pun. Inilah tepatnya kegunaan borrow checker Rust: dalam kode aman, ia mencegahmu memindahkan item apa pun yang memiliki reference aktif ke dirinya.

`Pin` dibangun di atas itu untuk memberi kita jaminan yang tepat yang kita butuhkan. Ketika kita _mem-pin_ sebuah nilai dengan membungkus pointer ke nilai tersebut dalam `Pin`, ia tidak dapat dipindahkan lagi. Jadi, jika kamu memiliki `Pin<Box<SomeType>>`, kamu sebenarnya mem-pin nilai `SomeType`, _bukan_ pointer `Box`-nya. Gambar 17-6 mengilustrasikan proses ini.

<figure>

<img alt="Three boxes laid out side by side. The first is labeled “Pin”, the second “b1”, and the third “pinned”. Within “pinned” is a table labeled “fut”, with a single column; it represents a future with cells for each part of the data structure. Its first cell has the value “0”, its second cell has an arrow coming out of it and pointing to the fourth and final cell, which has the value “1” in it, and the third cell has dashed lines and an ellipsis to indicate there may be other parts to the data structure. All together, the “fut” table represents a future which is self-referential. An arrow leaves the box labeled “Pin”, goes through the box labeled “b1” and terminates inside the “pinned” box at the “fut” table." src="img/trpl17-06.svg" class="center" />

<figcaption>Gambar 17-6: Mem-pin sebuah `Box` yang menunjuk ke tipe future yang mereferensikan dirinya sendiri</figcaption>

</figure>

Bahkan, pointer `Box` masih dapat bergerak dengan bebas. Ingat: kita peduli untuk memastikan data yang pada akhirnya dirujuk tetap berada di tempatnya. Jika sebuah pointer bergerak, _tetapi data yang ditunjuknya_ berada di tempat yang sama, seperti pada Gambar 17-7, tidak ada masalah potensial. (Sebagai latihan mandiri, lihat dokumentasi untuk tipe-tipe tersebut serta modul `std::pin` dan coba pikirkan bagaimana kamu akan melakukan ini dengan `Pin` yang membungkus `Box`.) Kuncinya adalah tipe yang mereferensikan dirinya sendiri tidak dapat dipindahkan, karena ia masih di-pin.

<figure>

<img alt="Four boxes laid out in three rough columns, identical to the previous diagram with a change to the second column. Now there are two boxes in the second column, labeled “b1” and “b2”, “b1” is grayed out, and the arrow from “Pin” goes through “b2” instead of “b1”, indicating that the pointer has moved from “b1” to “b2”, but the data in “pinned” has not moved." src="img/trpl17-07.svg" class="center" />

<figcaption>Gambar 17-7: Memindahkan `Box` yang menunjuk ke tipe future yang mereferensikan dirinya sendiri</figcaption>

</figure>

Namun, sebagian besar tipe sepenuhnya aman untuk dipindahkan, bahkan jika mereka kebetulan berada di balik pointer `Pin`. Kita hanya perlu memikirkan pinning ketika item memiliki reference internal. Nilai-nilai primitif seperti angka dan Boolean aman karena mereka jelas tidak memiliki reference internal apa pun. Begitu juga sebagian besar tipe yang biasanya kamu gunakan di Rust. Kamu dapat memindahkan `Vec`, misalnya, tanpa khawatir. Mengingat apa yang telah kita lihat sejauh ini, jika kamu memiliki `Pin<Vec<String>>`, kamu harus melakukan semuanya melalui API aman tetapi restriktif yang disediakan oleh `Pin`, meskipun `Vec<String>` selalu aman untuk dipindahkan jika tidak ada reference lain ke sana. Kita memerlukan cara untuk memberi tahu compiler bahwa tidak masalah memindahkan item dalam kasus seperti ini—dan di situlah `Unpin` berperan.

`Unpin` adalah marker trait, mirip dengan trait `Send` dan `Sync` yang kita lihat di Bab 16, dan karenanya tidak memiliki fungsionalitas sendiri. Marker trait hanya ada untuk memberi tahu compiler bahwa aman menggunakan tipe yang mengimplementasikan trait tertentu dalam konteks tertentu. `Unpin` memberi tahu compiler bahwa tipe tertentu _tidak_ perlu memenuhi jaminan apa pun tentang apakah nilai yang dimaksud dapat dipindahkan dengan aman.

<!--
  The inline `<code>` in the next block is to allow the inline `<em>` inside it,
  matching what NoStarch does style-wise, and emphasizing within the text here
  that it is something distinct from a normal type.
-->

Sama seperti `Send` dan `Sync`, compiler mengimplementasikan `Unpin` secara otomatis untuk semua tipe di mana ia dapat membuktikan bahwa itu aman. Kasus khusus, sekali lagi mirip dengan `Send` dan `Sync`, adalah ketika `Unpin` _tidak_ diimplementasikan untuk suatu tipe. Notasi untuk ini adalah <code>impl !Unpin for <em>SomeType</em></code>, di mana <code><em>SomeType</em></code> adalah nama tipe yang _memang_ perlu memenuhi jaminan tersebut agar aman setiap kali pointer ke tipe tersebut digunakan dalam sebuah `Pin`.

Dengan kata lain, ada dua hal yang perlu diingat tentang hubungan antara `Pin` dan `Unpin`. Pertama, `Unpin` adalah kasus "normal", dan `!Unpin` adalah kasus khusus. Kedua, apakah suatu tipe mengimplementasikan `Unpin` atau `!Unpin` _hanya_ penting ketika kamu menggunakan pointer yang di-pin ke tipe tersebut seperti <code>Pin<&mut <em>SomeType</em>></code>.

Untuk membuatnya konkret, pikirkan tentang `String`: ia memiliki panjang dan karakter Unicode yang menyusunnya. Kita dapat membungkus `String` dalam `Pin`, seperti yang terlihat pada Gambar 17-8. Namun, `String` secara otomatis mengimplementasikan `Unpin`, seperti halnya sebagian besar tipe lain di Rust.

<figure>

<img alt="A box labeled “Pin” on the left with an arrow going from it to a box labeled “String” on the right. The “String” box contains the data 5usize, representing the length of the string, and the letters “h”, “e”, “l”, “l”, and “o” representing the characters of the string “hello” stored in this String instance. A dotted rectangle surrounds the “String” box and its label, but not the “Pin” box." src="img/trpl17-08.svg" class="center" />

<figcaption>Gambar 17-8: Mem-pin sebuah `String`; garis putus-putus menunjukkan bahwa `String` mengimplementasikan trait `Unpin` dan karenanya tidak di-pin</figcaption>

</figure>

Akibatnya, kita dapat melakukan hal-hal yang akan ilegal jika `String` mengimplementasikan `!Unpin`, seperti mengganti satu string dengan string lain di lokasi memori yang persis sama seperti pada Gambar 17-9. Ini tidak melanggar kontrak `Pin`, karena `String` tidak memiliki reference internal yang membuatnya tidak aman untuk dipindahkan. Itulah tepatnya mengapa ia mengimplementasikan `Unpin` alih-alih `!Unpin`.

<figure>

<img alt="The same “hello” string data from the previous example, now labeled “s1” and grayed out. The “Pin” box from the previous example now points to a different String instance, one that is labeled “s2”, is valid, has a length of 7usize, and contains the characters of the string “goodbye”. s2 is surrounded by a dotted rectangle because it, too, implements the Unpin trait." src="img/trpl17-09.svg" class="center" />

<figcaption>Gambar 17-9: Mengganti `String` dengan `String` yang sama sekali berbeda di memori</figcaption>

</figure>

Sekarang kita tahu cukup banyak untuk memahami error yang dilaporkan untuk panggilan `join_all` dari Listing 17-23 tadi. Kita awalnya mencoba memindahkan future yang dihasilkan oleh blok async ke dalam `Vec<Box<dyn Future<Output = ()>>>`, tetapi seperti yang telah kita lihat, future tersebut mungkin memiliki reference internal, jadi mereka tidak secara otomatis mengimplementasikan `Unpin`. Setelah kita mem-pin mereka, kita dapat meneruskan tipe `Pin` yang dihasilkan ke dalam `Vec`, yakin bahwa data yang mendasari dalam future _tidak_ akan dipindahkan. Listing 17-24 menunjukkan cara memperbaiki kode dengan memanggil macro `pin!` di tempat masing-masing dari tiga future didefinisikan dan menyesuaikan tipe trait object-nya.

<Listing number="17-24" caption="Pinning the futures to enable moving them into the vector">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-24/src/main.rs:here}}
```

</Listing>

Contoh ini sekarang dikompilasi dan berjalan, dan kita dapat menambah atau menghapus future dari vector saat runtime dan menggabungkan semuanya.

`Pin` dan `Unpin` sebagian besar penting untuk membangun library tingkat rendah, atau ketika kamu membangun runtime itu sendiri, bukan untuk kode Rust sehari-hari. Namun, ketika kamu melihat trait-trait ini dalam pesan error, sekarang kamu akan memiliki gambaran yang lebih baik tentang cara memperbaiki kodemu!

> Catatan: Kombinasi `Pin` dan `Unpin` ini memungkinkan untuk mengimplementasikan seluruh kelas tipe kompleks di Rust dengan aman yang jika tidak akan menjadi tantangan karena mereka mereferensikan dirinya sendiri. Tipe-tipe yang memerlukan `Pin` paling sering muncul di async Rust saat ini, tetapi sesekali, kamu mungkin juga melihatnya dalam konteks lain.
>
> Spesifik bagaimana `Pin` dan `Unpin` bekerja, dan aturan-aturan yang wajib mereka penuhi, dibahas secara ekstensif dalam dokumentasi API untuk `std::pin`, jadi jika kamu tertarik untuk mempelajari lebih lanjut, itu adalah tempat yang bagus untuk memulai.
>
> Jika kamu ingin memahami bagaimana segala sesuatunya bekerja di balik layar dengan lebih detail lagi, lihat Bab [2][under-the-hood]<!-- ignore --> dan [4][pinning]<!-- ignore --> dari [_Asynchronous Programming in Rust_][async-book].

### Trait `Stream`

Sekarang setelah kamu memiliki pemahaman yang lebih mendalam tentang trait `Future`, `Pin`, dan `Unpin`, kita dapat mengalihkan perhatian kita ke trait `Stream`. Seperti yang kamu pelajari sebelumnya di bab ini, stream mirip dengan iterator asinkron. Namun, tidak seperti `Iterator` dan `Future`, `Stream` tidak memiliki definisi di standard library pada saat penulisan ini, tetapi _ada_ definisi yang sangat umum dari crate `futures` yang digunakan di seluruh ekosistem.

Mari kita tinjau definisi trait `Iterator` dan `Future` sebelum melihat bagaimana trait `Stream` mungkin menggabungkan keduanya. Dari `Iterator`, kita memiliki gagasan tentang sebuah urutan: method `next`-nya menyediakan `Option<Self::Item>`. Dari `Future`, kita memiliki gagasan tentang kesiapan seiring waktu: method `poll`-nya menyediakan `Poll<Self::Output>`. Untuk merepresentasikan urutan item yang menjadi ready seiring waktu, kita mendefinisikan trait `Stream` yang menggabungkan fitur-fitur tersebut:

```rust
use std::pin::Pin;
use std::task::{Context, Poll};

trait Stream {
    type Item;

    fn poll_next(
        self: Pin<&mut Self>,
        cx: &mut Context<'_>
    ) -> Poll<Option<Self::Item>>;
}
```

Trait `Stream` mendefinisikan associated type bernama `Item` untuk tipe item yang dihasilkan oleh stream. Ini mirip dengan `Iterator`, di mana mungkin ada nol hingga banyak item, dan tidak seperti `Future`, di mana selalu ada satu `Output`, bahkan jika itu adalah unit type `()`.

`Stream` juga mendefinisikan method untuk mendapatkan item-item tersebut. Kita menyebutnya `poll_next`, untuk memperjelas bahwa ia mem-poll dengan cara yang sama seperti `Future::poll` dan menghasilkan urutan item dengan cara yang sama seperti `Iterator::next`. Tipe kembaliannya menggabungkan `Poll` dengan `Option`. Tipe luarnya adalah `Poll`, karena ia harus diperiksa kesiapannya, sama seperti future. Tipe dalamnya adalah `Option`, karena ia perlu memberi sinyal apakah ada lebih banyak pesan, sama seperti iterator.

Sesuatu yang sangat mirip dengan definisi ini kemungkinan akan menjadi bagian dari standard library Rust. Sementara itu, ia adalah bagian dari toolkit sebagian besar runtime, jadi kamu dapat mengandalkannya, dan semua yang kita bahas selanjutnya umumnya akan berlaku!

Namun, dalam contoh-contoh yang kita lihat di bagian [“Streams: Futures in Sequence”][streams]<!-- ignore -->, kita tidak menggunakan `poll_next` _atau_ `Stream`, melainkan menggunakan `next` dan `StreamExt`. Kita _bisa_ bekerja langsung dengan API `poll_next` dengan menulis sendiri state machine `Stream` kita, tentu saja, sama seperti kita _bisa_ bekerja dengan future secara langsung melalui method `poll`-nya. Namun, menggunakan `await` jauh lebih menyenangkan, dan trait `StreamExt` menyediakan method `next` sehingga kita dapat melakukan hal itu:

```rust
{{#rustdoc_include ../listings/ch17-async-await/no-listing-stream-ext/src/lib.rs:here}}
```

<!--
TODO: update this if/when tokio/etc. update their MSRV and switch to using async functions
in traits, since the lack thereof is the reason they do not yet have this.
-->

> Catatan: Definisi sebenarnya yang kita gunakan sebelumnya di bab ini terlihat sedikit berbeda dari ini, karena ia mendukung versi Rust yang belum mendukung penggunaan async function dalam trait. Akibatnya, ia terlihat seperti ini:
>
> ```rust,ignore
> fn next(&mut self) -> Next<'_, Self> where Self: Unpin;
> ```
>
> Tipe `Next` itu adalah `struct` yang mengimplementasikan `Future` dan memungkinkan kita menamai lifetime dari reference ke `self` dengan `Next<'_, Self>`, sehingga `await` dapat bekerja dengan method ini.

Trait `StreamExt` juga merupakan rumah bagi semua method menarik yang tersedia untuk digunakan dengan stream. `StreamExt` secara otomatis diimplementasikan untuk setiap tipe yang mengimplementasikan `Stream`, tetapi trait-trait ini didefinisikan secara terpisah untuk memungkinkan komunitas melakukan iterasi pada API kenyamanan tanpa memengaruhi trait fundamentalnya.

Dalam versi `StreamExt` yang digunakan di crate `trpl`, trait tersebut tidak hanya mendefinisikan method `next` tetapi juga menyediakan implementasi default dari `next` yang menangani detail pemanggilan `Stream::poll_next` dengan benar. Ini berarti bahwa bahkan ketika kamu perlu menulis tipe data streaming-mu sendiri, kamu _hanya_ perlu mengimplementasikan `Stream`, dan kemudian siapa pun yang menggunakan tipe datamu dapat menggunakan `StreamExt` dan method-methodnya secara otomatis.

Itulah semua yang akan kita bahas untuk detail tingkat rendah tentang trait-trait ini. Sebagai penutup, mari kita pertimbangkan bagaimana future (termasuk stream), task, dan thread semuanya saling terhubung!

[message-passing]: ch17-02-concurrency-with-async.md#sending-data-between-two-tasks-using-message-passing
[ch-18]: ch18-00-oop.html
[async-book]: https://rust-lang.github.io/async-book/
[under-the-hood]: https://rust-lang.github.io/async-book/02_execution/01_chapter.html
[pinning]: https://rust-lang.github.io/async-book/04_pinning/01_chapter.html
[first-async]: ch17-01-futures-and-syntax.html#our-first-async-program
[any-number-futures]: ch17-03-more-futures.html#working-with-any-number-of-futures
[streams]: ch17-04-streams.html
