## `RefCell<T>` dan Pola Interior Mutability

_Interior mutability_ adalah sebuah design pattern di Rust yang memungkinkan kamu untuk mengubah data walaupun ada reference immutable ke data tersebut; biasanya, tindakan ini dilarang oleh aturan borrowing. Untuk mengubah data, pattern ini menggunakan kode `unsafe` di dalam sebuah struktur data untuk menekuk aturan biasa Rust yang mengatur mutasi dan borrowing. Kode unsafe memberi tahu compiler bahwa kita memeriksa aturannya secara manual alih-alih mengandalkan compiler untuk memeriksanya untuk kita; kita akan membahas kode unsafe lebih lanjut di Bab 20.

Kita bisa menggunakan tipe yang memakai pola interior mutability hanya ketika kita bisa memastikan bahwa aturan borrowing akan diikuti saat runtime, walaupun compiler tidak bisa menjaminnya. Kode `unsafe` yang terlibat kemudian dibungkus dalam API yang aman, dan tipe luarnya tetap immutable.

Mari kita jelajahi konsep ini dengan melihat tipe `RefCell<T>` yang mengikuti pola interior mutability.

<!-- Old headings. Do not remove or links may break. -->

<a id="enforcing-borrowing-rules-at-runtime-with-refcellt"></a>

### Menegakkan Aturan Borrowing saat Runtime

Berbeda dengan `Rc<T>`, tipe `RefCell<T>` merepresentasikan single ownership atas data yang dipegangnya. Jadi, apa yang membuat `RefCell<T>` berbeda dari tipe seperti `Box<T>`? Ingat kembali aturan borrowing yang kamu pelajari di Bab 4:

- Pada waktu tertentu, kamu bisa memiliki _salah satu_ dari satu mutable reference atau berapa pun immutable reference (tapi tidak keduanya).
- Reference harus selalu valid.

Dengan reference dan `Box<T>`, invariant aturan borrowing ditegakkan saat compile time. Dengan `RefCell<T>`, invariant ini ditegakkan _saat runtime_. Dengan reference, jika kamu melanggar aturan ini, kamu akan mendapat compiler error. Dengan `RefCell<T>`, jika kamu melanggar aturan ini, programmu akan panic dan keluar.

Keuntungan memeriksa aturan borrowing saat compile time adalah error akan tertangkap lebih awal dalam proses pengembangan, dan tidak ada dampak pada performa runtime karena semua analisis diselesaikan sebelumnya. Karena alasan tersebut, memeriksa aturan borrowing saat compile time adalah pilihan terbaik dalam mayoritas kasus, itulah sebabnya ini menjadi default Rust.

Keuntungan memeriksa aturan borrowing saat runtime adalah skenario memory-safe tertentu menjadi diizinkan, padahal sebelumnya akan dilarang oleh pemeriksaan compile-time. Analisis statis, seperti compiler Rust, secara inheren bersifat konservatif. Beberapa properti kode tidak mungkin dideteksi dengan menganalisis kode: contoh paling terkenal adalah Halting Problem, yang di luar cakupan buku ini tetapi merupakan topik yang menarik untuk diteliti.

Karena beberapa analisis tidak mungkin dilakukan, jika compiler Rust tidak bisa yakin bahwa kode mematuhi aturan ownership, ia mungkin menolak program yang benar; dengan cara ini, ia bersifat konservatif. Jika Rust menerima program yang salah, pengguna tidak akan bisa mempercayai jaminan yang diberikan Rust. Namun, jika Rust menolak program yang benar, programmer akan merasa tidak nyaman, tetapi tidak ada hal katastrofik yang bisa terjadi. Tipe `RefCell<T>` berguna ketika kamu yakin kodemu mengikuti aturan borrowing tetapi compiler tidak mampu memahami dan menjaminnya.

Mirip dengan `Rc<T>`, `RefCell<T>` hanya untuk digunakan dalam skenario single-threaded dan akan memberimu compile-time error jika kamu mencoba menggunakannya dalam konteks multithreaded. Kita akan membahas cara mendapatkan fungsionalitas `RefCell<T>` dalam program multithreaded di Bab 16.

Berikut adalah ringkasan alasan memilih `Box<T>`, `Rc<T>`, atau `RefCell<T>`:

- `Rc<T>` memungkinkan multiple owner atas data yang sama; `Box<T>` dan `RefCell<T>` memiliki single owner.
- `Box<T>` memungkinkan borrow immutable atau mutable yang diperiksa saat compile time; `Rc<T>` hanya memungkinkan borrow immutable yang diperiksa saat compile time; `RefCell<T>` memungkinkan borrow immutable atau mutable yang diperiksa saat runtime.
- Karena `RefCell<T>` memungkinkan borrow mutable yang diperiksa saat runtime, kamu bisa mengubah nilai di dalam `RefCell<T>` bahkan ketika `RefCell<T>` itu sendiri immutable.

Mengubah nilai di dalam nilai yang immutable adalah pola interior mutability. Mari kita lihat situasi di mana interior mutability berguna dan periksa bagaimana hal itu mungkin dilakukan.

<!-- Old headings. Do not remove or links may break. -->

<a id="interior-mutability-a-mutable-borrow-to-an-immutable-value"></a>

### Menggunakan Interior Mutability

Konsekuensi dari aturan borrowing adalah ketika kamu memiliki nilai immutable, kamu tidak bisa meminjamnya secara mutable. Sebagai contoh, kode ini tidak akan compile:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/src/main.rs}}
```

Jika kamu mencoba mengompilasi kode ini, kamu akan mendapat error berikut:

```console
{{#include ../listings/ch15-smart-pointers/no-listing-01-cant-borrow-immutable-as-mutable/output.txt}}
```

Namun, ada situasi di mana akan berguna bagi sebuah nilai untuk mengubah dirinya sendiri dalam method-methodnya tetapi tampak immutable bagi kode lain. Kode di luar method-method nilai tersebut tidak akan bisa mengubah nilai itu. Menggunakan `RefCell<T>` adalah salah satu cara untuk mendapatkan kemampuan interior mutability, tetapi `RefCell<T>` tidak sepenuhnya menghindari aturan borrowing: borrow checker di compiler mengizinkan interior mutability ini, dan aturan borrowing diperiksa saat runtime sebagai gantinya. Jika kamu melanggar aturannya, kamu akan mendapat `panic!` alih-alih compiler error.

Mari kita kerjakan contoh praktis di mana kita bisa menggunakan `RefCell<T>` untuk mengubah nilai immutable dan melihat mengapa itu berguna.

<!-- Old headings. Do not remove or links may break. -->

<a id="a-use-case-for-interior-mutability-mock-objects"></a>

#### Testing dengan Mock Object

Terkadang saat testing, seorang programmer akan menggunakan sebuah tipe sebagai pengganti tipe lain, untuk mengamati perilaku tertentu dan memastikan bahwa perilaku itu diimplementasikan dengan benar. Tipe placeholder ini disebut _test double_. Pikirkan dalam arti stunt double dalam pembuatan film, di mana seseorang masuk dan menggantikan aktor untuk melakukan adegan yang sangat sulit. Test double menggantikan tipe lain ketika kita menjalankan test. _Mock object_ adalah tipe khusus dari test double yang merekam apa yang terjadi selama test sehingga kamu bisa memastikan bahwa aksi yang benar telah terjadi.

Rust tidak memiliki object dalam pengertian yang sama seperti bahasa lain memiliki object, dan Rust tidak memiliki fungsionalitas mock object yang terpasang di standard library seperti yang dimiliki beberapa bahasa lain. Namun, kamu pasti bisa membuat struct yang akan melayani tujuan yang sama seperti mock object.

Berikut adalah skenario yang akan kita test: Kita akan membuat library yang melacak sebuah nilai terhadap nilai maksimum dan mengirim pesan berdasarkan seberapa dekat nilai saat ini dengan nilai maksimum. Library ini bisa digunakan untuk melacak kuota pengguna untuk jumlah panggilan API yang diizinkan mereka lakukan, misalnya.

Library kita hanya akan menyediakan fungsionalitas untuk melacak seberapa dekat sebuah nilai dengan maksimum dan apa pesan yang seharusnya pada waktu tertentu. Aplikasi yang menggunakan library kita diharapkan menyediakan mekanisme untuk mengirim pesan: Aplikasi bisa menampilkan pesan ke pengguna secara langsung, mengirim email, mengirim pesan teks, atau melakukan sesuatu yang lain. Library tidak perlu tahu detail itu. Yang dibutuhkannya hanyalah sesuatu yang mengimplementasikan trait yang akan kita sediakan, bernama `Messenger`. Listing 15-20 menunjukkan kode library tersebut.

<Listing number="15-20" file-name="src/lib.rs" caption="Sebuah library untuk melacak seberapa dekat sebuah nilai dengan nilai maksimum dan memberi peringatan ketika nilai berada pada level tertentu">

```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-20/src/lib.rs}}
```

</Listing>

Salah satu bagian penting dari kode ini adalah trait `Messenger` memiliki satu method bernama `send` yang menerima immutable reference ke `self` dan teks pesan. Trait ini adalah interface yang perlu diimplementasikan oleh mock object kita agar mock bisa digunakan dengan cara yang sama seperti object sungguhan. Bagian penting lainnya adalah kita ingin menguji perilaku method `set_value` pada `LimitTracker`. Kita bisa mengubah apa yang kita berikan untuk parameter `value`, tetapi `set_value` tidak mengembalikan apa pun bagi kita untuk membuat assertion. Kita ingin bisa mengatakan bahwa jika kita membuat `LimitTracker` dengan sesuatu yang mengimplementasikan trait `Messenger` dan nilai tertentu untuk `max`, messenger diberi tahu untuk mengirim pesan yang sesuai ketika kita memberikan angka yang berbeda untuk `value`.

Kita membutuhkan mock object yang, alih-alih mengirim email atau pesan teks ketika kita memanggil `send`, hanya akan melacak pesan yang diperintahkan untuk dikirim. Kita bisa membuat instance baru dari mock object, membuat `LimitTracker` yang menggunakan mock object tersebut, memanggil method `set_value` pada `LimitTracker`, lalu memeriksa bahwa mock object memiliki pesan yang kita harapkan. Listing 15-21 menunjukkan upaya untuk mengimplementasikan mock object untuk melakukan hal itu, tetapi borrow checker tidak akan mengizinkannya.

<Listing number="15-21" file-name="src/lib.rs" caption="Upaya untuk mengimplementasikan `MockMessenger` yang tidak diizinkan oleh borrow checker">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-21/src/lib.rs:here}}
```

</Listing>

Kode test ini mendefinisikan struct `MockMessenger` yang memiliki field `sent_messages` dengan `Vec` berisi nilai `String` untuk melacak pesan yang diperintahkan untuk dikirim. Kita juga mendefinisikan associated function `new` untuk memudahkan pembuatan nilai `MockMessenger` baru yang dimulai dengan daftar pesan kosong. Kita kemudian mengimplementasikan trait `Messenger` untuk `MockMessenger` sehingga kita bisa memberikan `MockMessenger` ke `LimitTracker`. Dalam definisi method `send`, kita mengambil pesan yang diberikan sebagai parameter dan menyimpannya di daftar `sent_messages` milik `MockMessenger`.

Dalam test, kita menguji apa yang terjadi ketika `LimitTracker` diperintahkan untuk menetapkan `value` ke sesuatu yang lebih dari 75 persen nilai `max`. Pertama, kita membuat `MockMessenger` baru, yang akan dimulai dengan daftar pesan kosong. Kemudian, kita membuat `LimitTracker` baru dan memberinya reference ke `MockMessenger` baru dan nilai `max` sebesar `100`. Kita memanggil method `set_value` pada `LimitTracker` dengan nilai `80`, yang lebih dari 75 persen dari 100. Kemudian, kita memastikan bahwa daftar pesan yang dilacak oleh `MockMessenger` sekarang seharusnya memiliki satu pesan di dalamnya.

Namun, ada satu masalah dengan test ini, seperti yang ditunjukkan di sini:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-21/output.txt}}
```

Kita tidak bisa memodifikasi `MockMessenger` untuk melacak pesan, karena method `send` menerima immutable reference ke `self`. Kita juga tidak bisa mengambil saran dari teks error untuk menggunakan `&mut self` baik di method `impl` maupun di definisi trait. Kita tidak ingin mengubah trait `Messenger` semata-mata demi testing. Sebagai gantinya, kita perlu menemukan cara agar kode test kita bekerja dengan benar dengan desain yang sudah ada.

Ini adalah situasi di mana interior mutability bisa membantu! Kita akan menyimpan `sent_messages` di dalam `RefCell<T>`, dan kemudian method `send` akan bisa memodifikasi `sent_messages` untuk menyimpan pesan yang telah kita lihat. Listing 15-22 menunjukkan seperti apa bentuknya.

<Listing number="15-22" file-name="src/lib.rs" caption="Menggunakan `RefCell<T>` untuk mengubah nilai di dalam sementara nilai luarnya dianggap immutable">

```rust,noplayground
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-22/src/lib.rs:here}}
```

</Listing>

Field `sent_messages` sekarang bertipe `RefCell<Vec<String>>` alih-alih `Vec<String>`. Dalam fungsi `new`, kita membuat instance `RefCell<Vec<String>>` baru di sekitar vector kosong.

Untuk implementasi method `send`, parameter pertama masih berupa immutable borrow dari `self`, yang cocok dengan definisi trait. Kita memanggil `borrow_mut` pada `RefCell<Vec<String>>` di `self.sent_messages` untuk mendapatkan mutable reference ke nilai di dalam `RefCell<Vec<String>>`, yaitu vector tersebut. Kemudian, kita bisa memanggil `push` pada mutable reference ke vector tersebut untuk melacak pesan yang dikirim selama test.

Perubahan terakhir yang harus kita lakukan adalah pada assertion: Untuk melihat berapa banyak item di dalam vector, kita memanggil `borrow` pada `RefCell<Vec<String>>` untuk mendapatkan immutable reference ke vector tersebut.

Sekarang setelah kamu melihat cara menggunakan `RefCell<T>`, mari kita gali bagaimana ia bekerja!

<!-- Old headings. Do not remove or links may break. -->

<a id="keeping-track-of-borrows-at-runtime-with-refcellt"></a>

#### Melacak Borrow saat Runtime

Saat membuat immutable dan mutable reference, kita menggunakan sintaks `&` dan `&mut`, masing-masing. Dengan `RefCell<T>`, kita menggunakan method `borrow` dan `borrow_mut`, yang merupakan bagian dari API aman milik `RefCell<T>`. Method `borrow` mengembalikan tipe smart pointer `Ref<T>`, dan `borrow_mut` mengembalikan tipe smart pointer `RefMut<T>`. Kedua tipe mengimplementasikan `Deref`, jadi kita bisa memperlakukannya seperti reference biasa.

`RefCell<T>` melacak berapa banyak smart pointer `Ref<T>` dan `RefMut<T>` yang sedang aktif. Setiap kali kita memanggil `borrow`, `RefCell<T>` menambah hitungan berapa banyak immutable borrow yang aktif. Ketika sebuah nilai `Ref<T>` keluar dari scope, hitungan immutable borrow berkurang 1. Sama seperti aturan borrowing saat compile time, `RefCell<T>` memungkinkan kita memiliki banyak immutable borrow atau satu mutable borrow pada waktu tertentu.

Jika kita mencoba melanggar aturan ini, alih-alih mendapat compiler error seperti yang akan kita dapatkan dengan reference, implementasi `RefCell<T>` akan panic saat runtime. Listing 15-23 menunjukkan modifikasi implementasi `send` di Listing 15-22. Kita sengaja mencoba membuat dua mutable borrow aktif untuk scope yang sama untuk mengilustrasikan bahwa `RefCell<T>` mencegah kita melakukan ini saat runtime.

<Listing number="15-23" file-name="src/lib.rs" caption="Membuat dua mutable reference dalam scope yang sama untuk melihat bahwa `RefCell<T>` akan panic">

```rust,ignore,panics
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-23/src/lib.rs:here}}
```

</Listing>

Kita membuat variabel `one_borrow` untuk smart pointer `RefMut<T>` yang dikembalikan dari `borrow_mut`. Kemudian, kita membuat mutable borrow lain dengan cara yang sama di variabel `two_borrow`. Ini membuat dua mutable reference dalam scope yang sama, yang tidak diizinkan. Ketika kita menjalankan test untuk library kita, kode di Listing 15-23 akan compile tanpa error apa pun, tetapi test akan gagal:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-23/output.txt}}
```

Perhatikan bahwa kode panic dengan pesan `already borrowed: BorrowMutError`. Inilah cara `RefCell<T>` menangani pelanggaran aturan borrowing saat runtime.

Memilih untuk menangkap error borrowing saat runtime alih-alih saat compile time, seperti yang kita lakukan di sini, berarti kamu berpotensi menemukan kesalahan dalam kodemu nanti dalam proses pengembangan: mungkin tidak sampai kodemu di-deploy ke production. Selain itu, kodemu akan mengalami sedikit penalti performa runtime akibat melacak borrow saat runtime alih-alih saat compile time. Namun, menggunakan `RefCell<T>` memungkinkan penulisan mock object yang bisa memodifikasi dirinya sendiri untuk melacak pesan yang telah dilihatnya saat kamu menggunakannya dalam konteks di mana hanya nilai immutable yang diizinkan. Kamu bisa menggunakan `RefCell<T>` meskipun ada trade-off-nya untuk mendapatkan lebih banyak fungsionalitas daripada yang disediakan reference biasa.

<!-- Old headings. Do not remove or links may break. -->

<a id="having-multiple-owners-of-mutable-data-by-combining-rc-t-and-ref-cell-t"></a>
<a id="allowing-multiple-owners-of-mutable-data-with-rct-and-refcellt"></a>

### Memungkinkan Multiple Owner atas Data Mutable

Cara umum untuk menggunakan `RefCell<T>` adalah dalam kombinasi dengan `Rc<T>`. Ingat kembali bahwa `Rc<T>` memungkinkan kamu memiliki multiple owner atas suatu data, tetapi ia hanya memberikan akses immutable ke data tersebut. Jika kamu memiliki `Rc<T>` yang memegang `RefCell<T>`, kamu bisa mendapatkan nilai yang bisa memiliki multiple owner _dan_ yang bisa kamu ubah!

Sebagai contoh, ingat kembali contoh cons list di Listing 15-18 di mana kita menggunakan `Rc<T>` untuk memungkinkan beberapa list berbagi ownership atas list lain. Karena `Rc<T>` hanya memegang nilai immutable, kita tidak bisa mengubah nilai apa pun dalam list setelah kita membuatnya. Mari kita tambahkan `RefCell<T>` untuk kemampuannya mengubah nilai dalam list. Listing 15-24 menunjukkan bahwa dengan menggunakan `RefCell<T>` dalam definisi `Cons`, kita bisa memodifikasi nilai yang tersimpan di semua list.

<Listing number="15-24" file-name="src/main.rs" caption="Menggunakan `Rc<RefCell<i32>>` untuk membuat `List` yang bisa kita ubah">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-24/src/main.rs}}
```

</Listing>

Kita membuat nilai yang merupakan instance dari `Rc<RefCell<i32>>` dan menyimpannya dalam variabel bernama `value` sehingga kita bisa mengaksesnya secara langsung nanti. Kemudian, kita membuat `List` di `a` dengan varian `Cons` yang memegang `value`. Kita perlu meng-clone `value` agar baik `a` maupun `value` memiliki ownership atas nilai `5` di dalamnya, alih-alih memindahkan ownership dari `value` ke `a` atau membuat `a` meminjam dari `value`.

Kita membungkus list `a` dalam `Rc<T>` sehingga ketika kita membuat list `b` dan `c`, keduanya bisa merujuk ke `a`, yang merupakan apa yang kita lakukan di Listing 15-18.

Setelah kita membuat list di `a`, `b`, dan `c`, kita ingin menambahkan 10 ke nilai di `value`. Kita melakukan ini dengan memanggil `borrow_mut` pada `value`, yang menggunakan fitur automatic dereferencing yang kita bahas di [“Where’s the `->` Operator?”][wheres-the---operator]<!-- ignore --> di Bab 5 untuk melakukan dereference `Rc<T>` ke nilai `RefCell<T>` di dalamnya. Method `borrow_mut` mengembalikan smart pointer `RefMut<T>`, dan kita menggunakan operator dereference padanya dan mengubah nilai di dalamnya.

Ketika kita mencetak `a`, `b`, dan `c`, kita bisa melihat bahwa semuanya memiliki nilai yang telah dimodifikasi menjadi `15` alih-alih `5`:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-24/output.txt}}
```

Teknik ini cukup rapi! Dengan menggunakan `RefCell<T>`, kita memiliki nilai `List` yang secara lahiriah immutable. Tetapi kita bisa menggunakan method-method pada `RefCell<T>` yang menyediakan akses ke interior mutability-nya sehingga kita bisa memodifikasi data kita ketika kita perlu. Pemeriksaan aturan borrowing saat runtime melindungi kita dari data race, dan terkadang layak menukar sedikit kecepatan untuk fleksibilitas ini dalam struktur data kita. Perhatikan bahwa `RefCell<T>` tidak bekerja untuk kode multithreaded! `Mutex<T>` adalah versi thread-safe dari `RefCell<T>`, dan kita akan membahas `Mutex<T>` di Bab 16.

[wheres-the---operator]: ch05-03-method-syntax.html#wheres-the---operator
