## Mengimplementasikan Design Pattern Berorientasi Objek

_State pattern_ adalah sebuah design pattern berorientasi objek. Inti dari pattern ini adalah kita mendefinisikan sekumpulan state yang bisa dimiliki sebuah nilai secara internal. State-state tersebut direpresentasikan oleh sekumpulan _state object_, dan perilaku nilai tersebut berubah berdasarkan state-nya. Kita akan membahas sebuah contoh struct blog post yang memiliki field untuk menyimpan state-nya, yang akan berupa state object dari himpunan "draft," "review," atau "published."

State object berbagi fungsionalitas: Di Rust, tentu saja, kita menggunakan struct dan trait alih-alih objek dan inheritance. Setiap state object bertanggung jawab atas perilakunya sendiri dan mengatur kapan ia harus berubah ke state lain. Nilai yang menyimpan state object tidak tahu apa-apa tentang perbedaan perilaku antar state atau kapan harus bertransisi antar state.

Keuntungan menggunakan state pattern adalah, ketika kebutuhan bisnis program berubah, kita tidak perlu mengubah kode dari nilai yang menyimpan state atau kode yang menggunakan nilai tersebut. Kita hanya perlu memperbarui kode di dalam salah satu state object untuk mengubah aturannya atau mungkin menambahkan lebih banyak state object.

Pertama, kita akan mengimplementasikan state pattern dengan cara berorientasi objek yang lebih tradisional. Kemudian, kita akan menggunakan pendekatan yang sedikit lebih natural di Rust. Mari kita mulai mengimplementasikan alur kerja blog post secara bertahap menggunakan state pattern.

Fungsionalitas akhirnya akan terlihat seperti ini:

1. Sebuah blog post dimulai sebagai draft kosong.
1. Ketika draft selesai, sebuah review atas post tersebut diminta.
1. Ketika post disetujui, post tersebut dipublikasikan.
1. Hanya blog post yang sudah dipublikasikan yang mengembalikan konten untuk dicetak sehingga post yang belum disetujui tidak bisa secara tidak sengaja dipublikasikan.

Perubahan lain apa pun yang dicoba pada sebuah post seharusnya tidak memiliki efek. Misalnya, jika kita mencoba menyetujui sebuah draft blog post sebelum kita meminta review, post tersebut harus tetap menjadi draft yang belum dipublikasikan.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-traditional-object-oriented-attempt"></a>

### Mencoba Gaya Berorientasi Objek Tradisional

Ada tak terhingga cara untuk menyusun kode guna menyelesaikan masalah yang sama, masing-masing dengan trade-off yang berbeda. Implementasi di bagian ini lebih merupakan gaya berorientasi objek tradisional, yang memang bisa ditulis di Rust, tetapi tidak memanfaatkan beberapa kekuatan Rust. Nanti, kita akan mendemonstrasikan solusi berbeda yang tetap menggunakan design pattern berorientasi objek tetapi disusun dengan cara yang mungkin terasa kurang familiar bagi programmer yang berpengalaman dengan berorientasi objek. Kita akan membandingkan kedua solusi tersebut untuk merasakan trade-off dari mendesain kode Rust secara berbeda dari kode di bahasa lain.

Listing 18-11 menunjukkan alur kerja ini dalam bentuk kode: Ini adalah contoh penggunaan API yang akan kita implementasikan dalam sebuah library crate bernama `blog`. Ini belum akan compile karena kita belum mengimplementasikan crate `blog`.

<Listing number="18-11" file-name="src/main.rs" caption="Kode yang mendemonstrasikan perilaku yang diinginkan yang kita harapkan dimiliki oleh crate `blog` kita">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:all}}
```

</Listing>

Kita ingin mengizinkan pengguna membuat draft blog post baru dengan `Post::new`. Kita ingin mengizinkan teks ditambahkan ke blog post. Jika kita mencoba mendapatkan konten post segera, sebelum persetujuan, kita seharusnya tidak mendapatkan teks apa pun karena post tersebut masih berupa draft. Kita telah menambahkan `assert_eq!` di kode untuk tujuan demonstrasi. Unit test yang sangat baik untuk ini adalah dengan memastikan bahwa draft blog post mengembalikan string kosong dari method `content`, tetapi kita tidak akan menulis test untuk contoh ini.

Selanjutnya, kita ingin mengaktifkan permintaan review atas post tersebut, dan kita ingin `content` mengembalikan string kosong selama menunggu review. Ketika post menerima persetujuan, post tersebut harus dipublikasikan, yang berarti teks dari post tersebut akan dikembalikan ketika `content` dipanggil.

Perhatikan bahwa satu-satunya tipe yang kita interaksikan dari crate tersebut adalah tipe `Post`. Tipe ini akan menggunakan state pattern dan akan menyimpan sebuah nilai yang akan menjadi salah satu dari tiga state object yang merepresentasikan berbagai state yang bisa dimiliki sebuah post—draft, review, atau published. Perubahan dari satu state ke state lain akan dikelola secara internal di dalam tipe `Post`. State berubah sebagai respons terhadap method yang dipanggil oleh pengguna library kita pada instance `Post`, tetapi mereka tidak harus mengelola perubahan state secara langsung. Selain itu, pengguna tidak bisa membuat kesalahan dengan state, seperti mempublikasikan post sebelum di-review.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-post-and-creating-a-new-instance-in-the-draft-state"></a>

#### Mendefinisikan `Post` dan Membuat Instance Baru

Mari kita mulai implementasi library-nya! Kita tahu kita memerlukan sebuah struct `Post` publik yang menyimpan beberapa konten, jadi kita akan mulai dengan definisi struct tersebut dan sebuah function `new` publik yang terkait untuk membuat instance `Post`, seperti yang ditunjukkan pada Listing 18-12. Kita juga akan membuat sebuah trait `State` privat yang akan mendefinisikan perilaku yang harus dimiliki oleh semua state object untuk sebuah `Post`.

Kemudian, `Post` akan menyimpan sebuah trait object `Box<dyn State>` di dalam sebuah `Option<T>` pada field privat bernama `state` untuk menyimpan state object. Kamu akan melihat mengapa `Option<T>` diperlukan sebentar lagi.

<Listing number="18-12" file-name="src/lib.rs" caption="Definisi struct `Post` dan function `new` yang membuat instance `Post` baru, sebuah trait `State`, dan sebuah struct `Draft`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-12/src/lib.rs}}
```

</Listing>

Trait `State` mendefinisikan perilaku yang dibagi oleh berbagai state post. State object-nya adalah `Draft`, `PendingReview`, dan `Published`, dan semuanya akan mengimplementasikan trait `State`. Untuk saat ini, trait tersebut tidak memiliki method apa pun, dan kita akan mulai dengan mendefinisikan hanya state `Draft` karena itulah state tempat kita ingin sebuah post dimulai.

Ketika kita membuat `Post` baru, kita mengatur field `state`-nya ke nilai `Some` yang menyimpan sebuah `Box`. `Box` ini menunjuk ke instance baru dari struct `Draft`. Ini memastikan bahwa setiap kali kita membuat instance baru dari `Post`, ia akan dimulai sebagai draft. Karena field `state` dari `Post` bersifat privat, tidak ada cara untuk membuat `Post` dalam state lain! Dalam function `Post::new`, kita mengatur field `content` ke `String` baru yang kosong.

#### Menyimpan Teks dari Konten Post

Kita melihat di Listing 18-11 bahwa kita ingin bisa memanggil method bernama `add_text` dan memberinya `&str` yang kemudian ditambahkan sebagai konten teks dari blog post. Kita mengimplementasikan ini sebagai method, alih-alih mengekspos field `content` sebagai `pub`, sehingga nantinya kita bisa mengimplementasikan method yang akan mengontrol bagaimana data field `content` dibaca. Method `add_text` cukup lugas, jadi mari kita tambahkan implementasinya di Listing 18-13 ke blok `impl Post`.

<Listing number="18-13" file-name="src/lib.rs" caption="Mengimplementasikan method `add_text` untuk menambahkan teks ke `content` sebuah post">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-13/src/lib.rs:here}}
```

</Listing>

Method `add_text` mengambil mutable reference ke `self` karena kita mengubah instance `Post` tempat kita memanggil `add_text`. Kita kemudian memanggil `push_str` pada `String` di `content` dan meneruskan argumen `text` untuk ditambahkan ke `content` yang tersimpan. Perilaku ini tidak bergantung pada state post tersebut, jadi ini bukan bagian dari state pattern. Method `add_text` sama sekali tidak berinteraksi dengan field `state`, tetapi ini adalah bagian dari perilaku yang ingin kita dukung.

<!-- Old headings. Do not remove or links may break. -->

<a id="ensuring-the-content-of-a-draft-post-is-empty"></a>

#### Memastikan Bahwa Konten Draft Post Kosong

Bahkan setelah kita memanggil `add_text` dan menambahkan beberapa konten ke post kita, kita tetap ingin method `content` mengembalikan empty string slice karena post tersebut masih dalam state draft, seperti yang ditunjukkan oleh `assert_eq!` pertama di Listing 18-11. Untuk saat ini, mari kita implementasikan method `content` dengan hal paling sederhana yang akan memenuhi persyaratan ini: selalu mengembalikan empty string slice. Kita akan mengubahnya nanti setelah kita mengimplementasikan kemampuan untuk mengubah state sebuah post sehingga bisa dipublikasikan. Sejauh ini, post hanya bisa berada dalam state draft, jadi konten post harus selalu kosong. Listing 18-14 menunjukkan implementasi placeholder ini.

<Listing number="18-14" file-name="src/lib.rs" caption="Menambahkan implementasi placeholder untuk method `content` pada `Post` yang selalu mengembalikan empty string slice">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-14/src/lib.rs:here}}
```

</Listing>

Dengan method `content` yang ditambahkan ini, semua yang ada di Listing 18-11 hingga `assert_eq!` pertama bekerja sesuai harapan.

<!-- Old headings. Do not remove or links may break. -->

<a id="requesting-a-review-of-the-post-changes-its-state"></a>
<a id="requesting-a-review-changes-the-posts-state"></a>

#### Meminta Review, yang Mengubah State Post

Selanjutnya, kita perlu menambahkan fungsionalitas untuk meminta review atas sebuah post, yang seharusnya mengubah state-nya dari `Draft` ke `PendingReview`. Listing 18-15 menunjukkan kode ini.

<Listing number="18-15" file-name="src/lib.rs" caption="Mengimplementasikan method `request_review` pada `Post` dan trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-15/src/lib.rs:here}}
```

</Listing>

Kita memberikan `Post` sebuah method publik bernama `request_review` yang akan mengambil mutable reference ke `self`. Kemudian, kita memanggil method `request_review` internal pada state `Post` saat ini, dan method `request_review` kedua ini mengonsumsi state saat ini dan mengembalikan state baru.

Kita menambahkan method `request_review` ke trait `State`; semua tipe yang mengimplementasikan trait tersebut sekarang perlu mengimplementasikan method `request_review`. Perhatikan bahwa alih-alih memiliki `self`, `&self`, atau `&mut self` sebagai parameter pertama dari method, kita memiliki `self: Box<Self>`. Sintaks ini berarti method tersebut hanya valid ketika dipanggil pada sebuah `Box` yang menyimpan tipe tersebut. Sintaks ini mengambil ownership dari `Box<Self>`, membuat state lama menjadi tidak valid sehingga nilai state dari `Post` bisa bertransformasi menjadi state baru.

Untuk mengonsumsi state lama, method `request_review` perlu mengambil ownership dari nilai state. Di sinilah `Option` pada field `state` dari `Post` berperan: Kita memanggil method `take` untuk mengambil nilai `Some` keluar dari field `state` dan meninggalkan `None` di tempatnya karena Rust tidak mengizinkan kita memiliki field yang tidak terisi di dalam struct. Ini memungkinkan kita memindahkan nilai `state` keluar dari `Post` alih-alih meminjamnya. Kemudian, kita akan mengatur nilai `state` post ke hasil dari operasi ini.

Kita perlu mengatur `state` ke `None` untuk sementara alih-alih mengaturnya secara langsung dengan kode seperti `self.state = self.state.request_review();` untuk mendapatkan ownership dari nilai `state`. Ini memastikan bahwa `Post` tidak bisa menggunakan nilai `state` lama setelah kita mentransformasinya menjadi state baru.

Method `request_review` pada `Draft` mengembalikan instance baru yang di-box dari struct `PendingReview` baru, yang merepresentasikan state ketika sebuah post sedang menunggu review. Struct `PendingReview` juga mengimplementasikan method `request_review` tetapi tidak melakukan transformasi apa pun. Sebaliknya, ia mengembalikan dirinya sendiri karena ketika kita meminta review pada post yang sudah berada dalam state `PendingReview`, post tersebut harus tetap berada dalam state `PendingReview`.

Sekarang kita bisa mulai melihat keuntungan dari state pattern: Method `request_review` pada `Post` sama tidak peduli apa nilai `state`-nya. Setiap state bertanggung jawab atas aturannya sendiri.

Kita akan membiarkan method `content` pada `Post` apa adanya, mengembalikan empty string slice. Kita sekarang bisa memiliki `Post` dalam state `PendingReview` serta dalam state `Draft`, tetapi kita menginginkan perilaku yang sama dalam state `PendingReview`. Listing 18-11 sekarang bekerja hingga pemanggilan `assert_eq!` kedua!

<!-- Old headings. Do not remove or links may break. -->

<a id="adding-the-approve-method-that-changes-the-behavior-of-content"></a>
<a id="adding-approve-to-change-the-behavior-of-content"></a>

#### Menambahkan `approve` untuk Mengubah Perilaku `content`

Method `approve` akan mirip dengan method `request_review`: Ia akan mengatur `state` ke nilai yang menurut state saat ini seharusnya dimiliki ketika state tersebut disetujui, seperti yang ditunjukkan pada Listing 18-16.

<Listing number="18-16" file-name="src/lib.rs" caption="Mengimplementasikan method `approve` pada `Post` dan trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-16/src/lib.rs:here}}
```

</Listing>

Kita menambahkan method `approve` ke trait `State` dan menambahkan struct baru yang mengimplementasikan `State`, yaitu state `Published`.

Mirip dengan cara kerja `request_review` pada `PendingReview`, jika kita memanggil method `approve` pada sebuah `Draft`, ia tidak akan memiliki efek karena `approve` akan mengembalikan `self`. Ketika kita memanggil `approve` pada `PendingReview`, ia mengembalikan instance baru yang di-box dari struct `Published`. Struct `Published` mengimplementasikan trait `State`, dan untuk kedua method `request_review` dan `approve`, ia mengembalikan dirinya sendiri karena post harus tetap berada dalam state `Published` dalam kasus-kasus tersebut.

Sekarang kita perlu memperbarui method `content` pada `Post`. Kita ingin nilai yang dikembalikan dari `content` bergantung pada state `Post` saat ini, jadi kita akan membuat `Post` mendelegasikan ke method `content` yang didefinisikan pada `state`-nya, seperti yang ditunjukkan pada Listing 18-17.

<Listing number="18-17" file-name="src/lib.rs" caption="Memperbarui method `content` pada `Post` untuk mendelegasikan ke method `content` pada `State`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-17/src/lib.rs:here}}
```

</Listing>

Karena tujuannya adalah menjaga semua aturan ini di dalam struct yang mengimplementasikan `State`, kita memanggil method `content` pada nilai di `state` dan meneruskan instance post (yaitu, `self`) sebagai argumen. Kemudian, kita mengembalikan nilai yang dikembalikan dari penggunaan method `content` pada nilai `state`.

Kita memanggil method `as_ref` pada `Option` karena kita ingin reference ke nilai di dalam `Option` alih-alih ownership dari nilai tersebut. Karena `state` adalah `Option<Box<dyn State>>`, ketika kita memanggil `as_ref`, sebuah `Option<&Box<dyn State>>` dikembalikan. Jika kita tidak memanggil `as_ref`, kita akan mendapatkan error karena kita tidak bisa memindahkan `state` keluar dari `&self` yang dipinjam dari parameter function.

Kita kemudian memanggil method `unwrap`, yang kita tahu tidak akan pernah panic karena kita tahu method pada `Post` memastikan bahwa `state` akan selalu berisi nilai `Some` ketika method-method tersebut selesai. Ini adalah salah satu kasus yang kita bicarakan di bagian [“When You Have More Information Than the Compiler”][more-info-than-rustc]<!-- ignore --> di Bab 9 ketika kita tahu bahwa nilai `None` tidak mungkin terjadi, meskipun compiler tidak mampu memahami hal itu.

Pada titik ini, ketika kita memanggil `content` pada `&Box<dyn State>`, deref coercion akan berlaku pada `&` dan `Box` sehingga method `content` pada akhirnya akan dipanggil pada tipe yang mengimplementasikan trait `State`. Itu berarti kita perlu menambahkan `content` ke definisi trait `State`, dan di situlah kita akan meletakkan logika tentang konten apa yang harus dikembalikan tergantung pada state yang kita miliki, seperti yang ditunjukkan pada Listing 18-18.

<Listing number="18-18" file-name="src/lib.rs" caption="Menambahkan method `content` ke trait `State`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-18/src/lib.rs:here}}
```

</Listing>

Kita menambahkan implementasi default untuk method `content` yang mengembalikan empty string slice. Itu berarti kita tidak perlu mengimplementasikan `content` pada struct `Draft` dan `PendingReview`. Struct `Published` akan menimpa method `content` dan mengembalikan nilai di `post.content`. Meskipun praktis, memiliki method `content` pada `State` yang menentukan konten dari `Post` mengaburkan batas antara tanggung jawab `State` dan tanggung jawab `Post`.

Perhatikan bahwa kita memerlukan anotasi lifetime pada method ini, seperti yang kita bahas di Bab 10. Kita mengambil reference ke sebuah `post` sebagai argumen dan mengembalikan reference ke bagian dari `post` tersebut, jadi lifetime dari reference yang dikembalikan terkait dengan lifetime dari argumen `post`.

Dan selesai—semua yang ada di Listing 18-11 sekarang bekerja! Kita telah mengimplementasikan state pattern dengan aturan alur kerja blog post. Logika yang terkait dengan aturan tersebut berada di dalam state object alih-alih tersebar di seluruh `Post`.

> ### Kenapa Tidak Enum?
>
> Kamu mungkin bertanya-tanya mengapa kita tidak menggunakan enum dengan berbagai kemungkinan state post sebagai variant. Itu tentu saja solusi yang mungkin; cobalah dan bandingkan hasil akhirnya untuk melihat mana yang lebih kamu sukai! Salah satu kelemahan menggunakan enum adalah bahwa setiap tempat yang memeriksa nilai enum tersebut akan memerlukan ekspresi `match` atau sejenisnya untuk menangani setiap variant yang mungkin. Ini bisa menjadi lebih repetitif daripada solusi trait object ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="trade-offs-of-the-state-pattern"></a>

#### Mengevaluasi State Pattern

Kita telah menunjukkan bahwa Rust mampu mengimplementasikan state pattern berorientasi objek untuk mengenkapsulasi berbagai jenis perilaku yang seharusnya dimiliki sebuah post di setiap state. Method pada `Post` tidak tahu apa-apa tentang berbagai perilaku tersebut. Karena cara kita mengorganisasi kode, kita hanya perlu melihat di satu tempat untuk mengetahui berbagai cara sebuah post yang sudah dipublikasikan bisa berperilaku: implementasi trait `State` pada struct `Published`.

Jika kita membuat implementasi alternatif yang tidak menggunakan state pattern, kita mungkin malah menggunakan ekspresi `match` di method pada `Post` atau bahkan di kode `main` yang memeriksa state post dan mengubah perilaku di tempat-tempat tersebut. Itu berarti kita harus melihat di beberapa tempat untuk memahami semua implikasi dari sebuah post yang berada dalam state published.

Dengan state pattern, method `Post` dan tempat kita menggunakan `Post` tidak memerlukan ekspresi `match`, dan untuk menambahkan state baru, kita hanya perlu menambahkan struct baru dan mengimplementasikan method trait pada satu struct tersebut di satu lokasi.

Implementasi yang menggunakan state pattern mudah diperluas untuk menambahkan lebih banyak fungsionalitas. Untuk melihat kesederhanaan dalam memelihara kode yang menggunakan state pattern, cobalah beberapa saran berikut:

- Tambahkan method `reject` yang mengubah state post dari `PendingReview` kembali ke `Draft`.
- Persyaratkan dua pemanggilan `approve` sebelum state bisa diubah ke `Published`.
- Izinkan pengguna menambahkan konten teks hanya ketika post berada dalam state `Draft`. Petunjuk: buat state object bertanggung jawab atas apa yang mungkin berubah pada konten tetapi tidak bertanggung jawab untuk memodifikasi `Post`.

Salah satu kelemahan dari state pattern adalah, karena state mengimplementasikan transisi antar state, beberapa state saling terikat satu sama lain. Jika kita menambahkan state lain di antara `PendingReview` dan `Published`, seperti `Scheduled`, kita harus mengubah kode di `PendingReview` untuk bertransisi ke `Scheduled` sebagai gantinya. Akan lebih sedikit pekerjaan jika `PendingReview` tidak perlu berubah dengan penambahan state baru, tetapi itu berarti beralih ke design pattern lain.

Kelemahan lainnya adalah kita telah menduplikasi beberapa logika. Untuk menghilangkan sebagian duplikasi tersebut, kita mungkin mencoba membuat implementasi default untuk method `request_review` dan `approve` pada trait `State` yang mengembalikan `self`. Namun, ini tidak akan berhasil: Ketika menggunakan `State` sebagai trait object, trait tersebut tidak tahu apa `self` konkretnya secara persis, jadi tipe kembaliannya tidak diketahui pada waktu compile. (Ini adalah salah satu aturan dyn compatibility yang disebutkan sebelumnya.)

Duplikasi lainnya mencakup implementasi serupa dari method `request_review` dan `approve` pada `Post`. Kedua method menggunakan `Option::take` dengan field `state` dari `Post`, dan jika `state` adalah `Some`, mereka mendelegasikan ke implementasi method yang sama pada nilai yang dibungkus dan mengatur nilai baru dari field `state` ke hasilnya. Jika kita memiliki banyak method pada `Post` yang mengikuti pola ini, kita mungkin mempertimbangkan mendefinisikan sebuah macro untuk menghilangkan pengulangan tersebut (lihat bagian [“Macros”][macros]<!-- ignore --> di Bab 20).

Dengan mengimplementasikan state pattern persis seperti yang didefinisikan untuk bahasa berorientasi objek, kita tidak memanfaatkan kekuatan Rust sepenuhnya seperti yang seharusnya bisa kita lakukan. Mari kita lihat beberapa perubahan yang bisa kita lakukan pada crate `blog` yang bisa mengubah state dan transisi yang tidak valid menjadi error pada waktu compile.

### Mengenkode State dan Perilaku sebagai Tipe

Kita akan menunjukkan kepadamu bagaimana memikirkan ulang state pattern untuk mendapatkan serangkaian trade-off yang berbeda. Alih-alih mengenkapsulasi state dan transisi sepenuhnya sehingga kode luar tidak mengetahuinya, kita akan mengenkode state ke dalam tipe yang berbeda. Akibatnya, sistem type-checking Rust akan mencegah upaya menggunakan draft post di tempat yang hanya mengizinkan post yang sudah dipublikasikan dengan mengeluarkan error compiler.

Mari kita pertimbangkan bagian pertama dari `main` di Listing 18-11:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-11/src/main.rs:here}}
```

</Listing>

Kita tetap mengaktifkan pembuatan post baru dalam state draft menggunakan `Post::new` dan kemampuan untuk menambahkan teks ke konten post. Tetapi alih-alih memiliki method `content` pada draft post yang mengembalikan string kosong, kita akan membuatnya sehingga draft post sama sekali tidak memiliki method `content`. Dengan begitu, jika kita mencoba mendapatkan konten dari draft post, kita akan mendapatkan error compiler yang memberi tahu kita bahwa method tersebut tidak ada. Akibatnya, mustahil bagi kita untuk secara tidak sengaja menampilkan konten draft post di production karena kode tersebut bahkan tidak akan compile. Listing 18-19 menunjukkan definisi struct `Post` dan struct `DraftPost`, serta method pada masing-masingnya.

<Listing number="18-19" file-name="src/lib.rs" caption="Sebuah `Post` dengan method `content` dan sebuah `DraftPost` tanpa method `content`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-19/src/lib.rs}}
```

</Listing>

Baik struct `Post` maupun `DraftPost` memiliki field `content` privat yang menyimpan teks blog post. Struct-struct tersebut tidak lagi memiliki field `state` karena kita memindahkan encoding state ke tipe dari struct-struct tersebut. Struct `Post` akan merepresentasikan post yang sudah dipublikasikan, dan ia memiliki method `content` yang mengembalikan `content`.

Kita masih memiliki function `Post::new`, tetapi alih-alih mengembalikan instance `Post`, ia mengembalikan instance `DraftPost`. Karena `content` bersifat privat dan tidak ada function yang mengembalikan `Post`, tidak mungkin membuat instance `Post` saat ini.

Struct `DraftPost` memiliki method `add_text`, jadi kita bisa menambahkan teks ke `content` seperti sebelumnya, tetapi perhatikan bahwa `DraftPost` tidak memiliki method `content` yang didefinisikan! Jadi sekarang program memastikan bahwa semua post dimulai sebagai draft post, dan draft post tidak memiliki konten yang tersedia untuk ditampilkan. Setiap upaya untuk mengakali batasan ini akan menghasilkan error compiler.

<!-- Old headings. Do not remove or links may break. -->

<a id="implementing-transitions-as-transformations-into-different-types"></a>

Jadi, bagaimana kita mendapatkan post yang sudah dipublikasikan? Kita ingin menegakkan aturan bahwa draft post harus di-review dan disetujui sebelum bisa dipublikasikan. Post dalam state pending review seharusnya tetap tidak menampilkan konten apa pun. Mari kita implementasikan batasan-batasan ini dengan menambahkan struct lain, `PendingReviewPost`, mendefinisikan method `request_review` pada `DraftPost` untuk mengembalikan `PendingReviewPost` dan mendefinisikan method `approve` pada `PendingReviewPost` untuk mengembalikan `Post`, seperti yang ditunjukkan pada Listing 18-20.

<Listing number="18-20" file-name="src/lib.rs" caption="Sebuah `PendingReviewPost` yang dibuat dengan memanggil `request_review` pada `DraftPost` dan sebuah method `approve` yang mengubah `PendingReviewPost` menjadi `Post` yang sudah dipublikasikan">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-20/src/lib.rs:here}}
```

</Listing>

Method `request_review` dan `approve` mengambil ownership dari `self`, sehingga mengonsumsi instance `DraftPost` dan `PendingReviewPost` dan mentransformasinya menjadi `PendingReviewPost` dan `Post` yang sudah dipublikasikan, masing-masing. Dengan cara ini, kita tidak akan memiliki instance `DraftPost` yang tersisa setelah kita memanggil `request_review` padanya, dan seterusnya. Struct `PendingReviewPost` tidak memiliki method `content` yang didefinisikan padanya, jadi mencoba membaca kontennya menghasilkan error compiler, seperti pada `DraftPost`. Karena satu-satunya cara untuk mendapatkan instance `Post` yang sudah dipublikasikan yang memiliki method `content` yang didefinisikan adalah dengan memanggil method `approve` pada `PendingReviewPost`, dan satu-satunya cara untuk mendapatkan `PendingReviewPost` adalah dengan memanggil method `request_review` pada `DraftPost`, kita sekarang telah mengenkode alur kerja blog post ke dalam sistem tipe.

Tetapi kita juga harus membuat beberapa perubahan kecil pada `main`. Method `request_review` dan `approve` mengembalikan instance baru alih-alih memodifikasi struct tempat mereka dipanggil, jadi kita perlu menambahkan lebih banyak assignment shadowing `let post =` untuk menyimpan instance yang dikembalikan. Kita juga tidak bisa memiliki assertion tentang konten draft dan pending review post menjadi string kosong, dan kita juga tidak membutuhkannya: Kita tidak bisa meng-compile kode yang mencoba menggunakan konten post dalam state tersebut lagi. Kode yang diperbarui di `main` ditunjukkan pada Listing 18-21.

<Listing number="18-21" file-name="src/main.rs" caption="Modifikasi pada `main` untuk menggunakan implementasi baru dari alur kerja blog post">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-21/src/main.rs}}
```

</Listing>

Perubahan yang perlu kita buat pada `main` untuk menetapkan ulang `post` berarti implementasi ini tidak lagi sepenuhnya mengikuti state pattern berorientasi objek: Transformasi antar state tidak lagi sepenuhnya dienkapsulasi di dalam implementasi `Post`. Namun, keuntungan kita adalah state yang tidak valid sekarang menjadi mustahil karena sistem tipe dan type checking yang terjadi pada waktu compile! Ini memastikan bahwa bug tertentu, seperti menampilkan konten dari post yang belum dipublikasikan, akan ditemukan sebelum sampai ke production.

Cobalah tugas-tugas yang disarankan di awal bagian ini pada crate `blog` sebagaimana adanya setelah Listing 18-21 untuk melihat pendapatmu tentang desain versi kode ini. Perhatikan bahwa beberapa tugas mungkin sudah selesai dalam desain ini.

Kita telah melihat bahwa meskipun Rust mampu mengimplementasikan design pattern berorientasi objek, pattern lain, seperti mengenkode state ke dalam sistem tipe, juga tersedia di Rust. Pattern-pattern ini memiliki trade-off yang berbeda. Meskipun kamu mungkin sangat familiar dengan pattern berorientasi objek, memikirkan ulang masalahnya untuk memanfaatkan fitur-fitur Rust bisa memberikan keuntungan, seperti mencegah beberapa bug pada waktu compile. Pattern berorientasi objek tidak akan selalu menjadi solusi terbaik di Rust karena fitur-fitur tertentu, seperti ownership, yang tidak dimiliki oleh bahasa berorientasi objek.

## Ringkasan

Terlepas dari apakah kamu menganggap Rust sebagai bahasa berorientasi objek setelah membaca bab ini, sekarang kamu tahu bahwa kamu bisa menggunakan trait object untuk mendapatkan beberapa fitur berorientasi objek di Rust. Dynamic dispatch bisa memberi kode kamu sedikit fleksibilitas dengan menukar sedikit performa runtime. Kamu bisa menggunakan fleksibilitas ini untuk mengimplementasikan pola berorientasi objek yang bisa membantu maintainability kode kamu. Rust juga punya fitur lain, seperti ownership, yang tidak dimiliki bahasa berorientasi objek. Pola berorientasi objek tidak selalu menjadi cara terbaik untuk memanfaatkan kekuatan Rust, tapi itu adalah opsi yang tersedia.

Selanjutnya, kita akan melihat pattern, yang merupakan fitur Rust lain yang memungkinkan banyak fleksibilitas. Kita sudah melihatnya sekilas di sepanjang buku ini tapi belum melihat kemampuan penuhnya. Ayo kita mulai!

[more-info-than-rustc]: ch09-03-to-panic-or-not-to-panic.html#cases-in-which-you-have-more-information-than-the-compiler
[macros]: ch20-05-macros.html#macros
