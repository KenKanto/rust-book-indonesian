## Reference Cycle Bisa Membocorkan Memori

Jaminan keamanan memori Rust membuatnya sulit, tapi bukan tidak mungkin, untuk
secara tidak sengaja membuat memori yang tidak pernah dibersihkan (dikenal sebagai _memory leak_).
Mencegah kebocoran memori sepenuhnya bukanlah salah satu jaminan Rust, artinya
kebocoran memori tetap aman secara memori di Rust. Kita bisa melihat bahwa Rust mengizinkan kebocoran memori
dengan menggunakan `Rc<T>` dan `RefCell<T>`: Kita bisa membuat reference di mana
item-item saling merujuk dalam sebuah siklus. Ini menciptakan kebocoran memori karena
reference count dari setiap item dalam siklus tidak akan pernah mencapai 0, dan nilai-nilainya
tidak akan pernah di-drop.

### Membuat Reference Cycle

Mari kita lihat bagaimana sebuah reference cycle bisa terjadi dan bagaimana mencegahnya,
dimulai dengan definisi enum `List` dan method `tail` di Listing
15-25.

<Listing number="15-25" file-name="src/main.rs" caption="Definisi cons list yang menyimpan `RefCell<T>` sehingga kita bisa memodifikasi apa yang dirujuk oleh varian `Cons`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-25/src/main.rs:here}}
```

</Listing>

Kita menggunakan variasi lain dari definisi `List` dari Listing 15-5. Elemen
kedua dalam varian `Cons` sekarang adalah `RefCell<Rc<List>>`, artinya alih-alih
memiliki kemampuan untuk memodifikasi nilai `i32` seperti yang kita lakukan di Listing
15-24, kita ingin memodifikasi nilai `List` yang ditunjuk oleh varian `Cons`.
Kita juga menambahkan method `tail` agar memudahkan kita mengakses
item kedua jika kita memiliki varian `Cons`.

Di Listing 15-26, kita menambahkan function `main` yang menggunakan definisi di
Listing 15-25. Kode ini membuat sebuah list di `a` dan sebuah list di `b` yang menunjuk ke
list di `a`. Kemudian, kode ini memodifikasi list di `a` agar menunjuk ke `b`, menciptakan
reference cycle. Ada statement `println!` di sepanjang jalan untuk menunjukkan berapa
reference count-nya di berbagai titik dalam proses ini.

<Listing number="15-26" file-name="src/main.rs" caption="Membuat reference cycle dari dua nilai `List` yang saling menunjuk">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-26/src/main.rs:here}}
```

</Listing>

Kita membuat instance `Rc<List>` yang menyimpan nilai `List` di variabel `a`
dengan list awal `5, Nil`. Kita kemudian membuat instance `Rc<List>` yang menyimpan
nilai `List` lain di variabel `b` yang berisi nilai `10` dan
menunjuk ke list di `a`.

Kita memodifikasi `a` sehingga menunjuk ke `b` alih-alih `Nil`, menciptakan sebuah siklus. Kita
melakukannya dengan menggunakan method `tail` untuk mendapatkan reference ke
`RefCell<Rc<List>>` di `a`, yang kita simpan di variabel `link`. Kemudian, kita menggunakan
method `borrow_mut` pada `RefCell<Rc<List>>` untuk mengubah nilai di dalamnya
dari `Rc<List>` yang menyimpan nilai `Nil` menjadi `Rc<List>` di `b`.

Ketika kita menjalankan kode ini, dengan `println!` terakhir tetap dikomentari untuk
sementara, kita akan mendapatkan output ini:

```console
{{#include ../listings/ch15-smart-pointers/listing-15-26/output.txt}}
```

Reference count dari instance `Rc<List>` di `a` dan `b` adalah 2 setelah
kita mengubah list di `a` agar menunjuk ke `b`. Di akhir `main`, Rust me-drop
variabel `b`, yang menurunkan reference count dari instance `Rc<List>`
`b` dari 2 menjadi 1. Memori yang dimiliki `Rc<List>` di heap tidak akan
di-drop pada titik ini karena reference count-nya adalah 1, bukan 0. Kemudian, Rust me-drop
`a`, yang menurunkan reference count dari instance `Rc<List>` `a` dari 2
menjadi 1 juga. Memori instance ini juga tidak bisa di-drop, karena instance
`Rc<List>` lainnya masih merujuknya. Memori yang dialokasikan untuk list akan
tetap tidak terkumpul selamanya. Untuk memvisualisasikan reference cycle ini, kita telah membuat
diagram di Figure 15-4.

<img alt="A rectangle labeled 'a' that points to a rectangle containing the integer 5. A rectangle labeled 'b' that points to a rectangle containing the integer 10. The rectangle containing 5 points to the rectangle containing 10, and the rectangle containing 10 points back to the rectangle containing 5, creating a cycle." src="img/trpl15-04.svg" class="center" />

<span class="caption">Figure 15-4: Reference cycle dari list `a` dan `b`
yang saling menunjuk</span>

Jika kamu menghapus komentar pada `println!` terakhir dan menjalankan program, Rust akan mencoba
mencetak siklus ini dengan `a` menunjuk ke `b` menunjuk ke `a` dan seterusnya sampai
stack overflow.

Dibandingkan dengan program di dunia nyata, konsekuensi dari membuat reference
cycle dalam contoh ini tidak terlalu parah: Tepat setelah kita membuat reference
cycle, program berakhir. Namun, jika program yang lebih kompleks mengalokasikan banyak
memori dalam sebuah siklus dan menyimpannya untuk waktu yang lama, program tersebut akan menggunakan lebih banyak
memori daripada yang dibutuhkan dan mungkin membebani sistem, menyebabkannya kehabisan
memori yang tersedia.

Membuat reference cycle tidak mudah dilakukan, tapi juga bukan tidak mungkin.
Jika kamu memiliki nilai `RefCell<T>` yang berisi nilai `Rc<T>` atau kombinasi bersarang serupa
dari tipe-tipe dengan interior mutability dan reference counting, kamu harus
memastikan bahwa kamu tidak membuat siklus; kamu tidak bisa mengandalkan Rust untuk menangkapnya.
Membuat reference cycle akan menjadi bug logika dalam programmu yang sebaiknya kamu
minimalkan dengan menggunakan test otomatis, code review, dan praktik pengembangan software lainnya.

Solusi lain untuk menghindari reference cycle adalah menata ulang struktur
data kamu sehingga beberapa reference menyatakan ownership dan beberapa reference tidak.
Hasilnya, kamu bisa memiliki siklus yang terdiri dari beberapa hubungan ownership dan
beberapa hubungan non-ownership, dan hanya hubungan ownership yang mempengaruhi
apakah sebuah nilai bisa di-drop atau tidak. Di Listing 15-25, kita selalu ingin varian `Cons`
memiliki list-nya, jadi menata ulang struktur data tidak memungkinkan.
Mari kita lihat contoh menggunakan graph yang terdiri dari parent node dan child node
untuk melihat kapan hubungan non-ownership adalah cara yang tepat untuk mencegah
reference cycle.

<!-- Old headings. Do not remove or links may break. -->

<a id="preventing-reference-cycles-turning-an-rct-into-a-weakt"></a>

### Mencegah Reference Cycle Menggunakan `Weak<T>`

Sejauh ini, kita telah menunjukkan bahwa memanggil `Rc::clone` menaikkan
`strong_count` dari instance `Rc<T>`, dan instance `Rc<T>` hanya dibersihkan
jika `strong_count`-nya adalah 0. Kamu juga bisa membuat weak reference ke
nilai di dalam instance `Rc<T>` dengan memanggil `Rc::downgrade` dan memberikan
reference ke `Rc<T>`. *Strong reference* adalah cara kamu bisa berbagi ownership
dari instance `Rc<T>`. *Weak reference* tidak menyatakan hubungan
ownership, dan count-nya tidak mempengaruhi kapan sebuah instance `Rc<T>`
dibersihkan. Weak reference tidak akan menyebabkan reference cycle, karena siklus apa pun yang melibatkan
beberapa weak reference akan terputus begitu strong reference count dari nilai-nilai
yang terlibat adalah 0.

Ketika kamu memanggil `Rc::downgrade`, kamu mendapatkan smart pointer bertipe `Weak<T>`.
Alih-alih menaikkan `strong_count` di instance `Rc<T>` sebesar 1, memanggil
`Rc::downgrade` menaikkan `weak_count` sebesar 1. Tipe `Rc<T>` menggunakan
`weak_count` untuk melacak berapa banyak reference `Weak<T>` yang ada, mirip dengan
`strong_count`. Bedanya, `weak_count` tidak perlu 0 agar
instance `Rc<T>` dibersihkan.

Karena nilai yang dirujuk `Weak<T>` mungkin sudah di-drop, untuk melakukan
apa pun dengan nilai yang ditunjuk `Weak<T>` kamu harus memastikan nilai tersebut
masih ada. Lakukan ini dengan memanggil method `upgrade` pada instance `Weak<T>`,
yang akan mengembalikan `Option<Rc<T>>`. Kamu akan mendapatkan hasil `Some`
jika nilai `Rc<T>` belum di-drop dan hasil `None` jika
nilai `Rc<T>` sudah di-drop. Karena `upgrade` mengembalikan `Option<Rc<T>>`,
Rust akan memastikan bahwa kasus `Some` dan kasus `None` ditangani, dan
tidak akan ada pointer yang tidak valid.

Sebagai contoh, alih-alih menggunakan list yang item-itemnya hanya mengetahui
item berikutnya, kita akan membuat tree yang item-itemnya mengetahui child item _dan_
parent item-nya.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-a-tree-data-structure-a-node-with-child-nodes"></a>

#### Membuat Struktur Data Tree

Sebagai permulaan, kita akan membangun tree dengan node yang mengetahui child node-nya.
Kita akan membuat struct bernama `Node` yang menyimpan nilai `i32`-nya sendiri serta
reference ke nilai `Node` anaknya:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:here}}
```

Kita ingin sebuah `Node` memiliki anak-anaknya, dan kita ingin berbagi ownership itu dengan
variabel agar kita bisa mengakses setiap `Node` di tree secara langsung. Untuk melakukan ini,
kita mendefinisikan item `Vec<T>` sebagai nilai bertipe `Rc<Node>`. Kita juga ingin
memodifikasi node mana yang menjadi anak dari node lain, jadi kita memiliki `RefCell<T>` di
`children` yang membungkus `Vec<Rc<Node>>`.

Selanjutnya, kita akan menggunakan definisi struct kita dan membuat satu instance `Node` bernama
`leaf` dengan nilai `3` dan tanpa anak, dan instance lain bernama `branch`
dengan nilai `5` dan `leaf` sebagai salah satu anaknya, seperti yang ditunjukkan di Listing 15-27.

<Listing number="15-27" file-name="src/main.rs" caption="Membuat node `leaf` tanpa anak dan node `branch` dengan `leaf` sebagai salah satu anaknya">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-27/src/main.rs:there}}
```

</Listing>

Kita meng-clone `Rc<Node>` di `leaf` dan menyimpannya di `branch`, artinya
`Node` di `leaf` sekarang memiliki dua owner: `leaf` dan `branch`. Kita bisa pergi dari
`branch` ke `leaf` melalui `branch.children`, tapi tidak ada cara untuk pergi dari
`leaf` ke `branch`. Alasannya adalah `leaf` tidak memiliki reference ke `branch` dan
tidak tahu mereka berhubungan. Kita ingin `leaf` mengetahui bahwa `branch` adalah
parent-nya. Kita akan melakukannya selanjutnya.

#### Menambahkan Reference dari Child ke Parent-nya

Untuk membuat child node mengetahui parent-nya, kita perlu menambahkan field `parent` ke
definisi struct `Node` kita. Masalahnya adalah memutuskan apa tipe dari
`parent`. Kita tahu itu tidak bisa berisi `Rc<T>`, karena itu akan
membuat reference cycle dengan `leaf.parent` menunjuk ke `branch` dan
`branch.children` menunjuk ke `leaf`, yang akan menyebabkan nilai `strong_count` mereka
tidak pernah 0.

Memikirkan hubungannya dengan cara lain, parent node seharusnya memiliki
anak-anaknya: Jika parent node di-drop, child node-nya juga harus di-drop.
Namun, child tidak boleh memiliki parent-nya: Jika kita me-drop child node,
parent harus tetap ada. Ini adalah kasus untuk weak reference!

Jadi, alih-alih `Rc<T>`, kita akan membuat tipe `parent` menggunakan `Weak<T>`,
khususnya `RefCell<Weak<Node>>`. Sekarang definisi struct `Node` kita terlihat
seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:here}}
```

Sebuah node akan bisa merujuk ke parent node-nya tapi tidak memiliki parent-nya. Di
Listing 15-28, kita memperbarui `main` untuk menggunakan definisi baru ini sehingga node `leaf`
akan memiliki cara untuk merujuk ke parent-nya, `branch`.

<Listing number="15-28" file-name="src/main.rs" caption="Node `leaf` dengan weak reference ke parent node-nya, `branch`">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-28/src/main.rs:there}}
```

</Listing>

Membuat node `leaf` terlihat mirip dengan Listing 15-27 kecuali
field `parent`: `leaf` dimulai tanpa parent, jadi kita membuat instance
reference `Weak<Node>` baru yang kosong.

Pada titik ini, ketika kita mencoba mendapatkan reference ke parent dari `leaf` dengan menggunakan
method `upgrade`, kita mendapatkan nilai `None`. Kita melihat ini di output dari
statement `println!` pertama:

```text
leaf parent = None
```

Ketika kita membuat node `branch`, ia juga akan memiliki reference `Weak<Node>`
baru di field `parent` karena `branch` tidak memiliki parent node. Kita
masih memiliki `leaf` sebagai salah satu anak dari `branch`. Setelah kita memiliki instance `Node`
di `branch`, kita bisa memodifikasi `leaf` untuk memberinya reference `Weak<Node>`
ke parent-nya. Kita menggunakan method `borrow_mut` pada `RefCell<Weak<Node>>` di
field `parent` dari `leaf`, dan kemudian kita menggunakan function `Rc::downgrade` untuk
membuat reference `Weak<Node>` ke `branch` dari `Rc<Node>` di `branch`.

Ketika kita mencetak parent dari `leaf` lagi, kali ini kita akan mendapatkan varian `Some`
yang menyimpan `branch`: Sekarang `leaf` bisa mengakses parent-nya! Ketika kita mencetak `leaf`, kita
juga menghindari siklus yang akhirnya berujung pada stack overflow seperti yang kita alami di
Listing 15-26; reference `Weak<Node>` dicetak sebagai `(Weak)`:

```text
leaf parent = Some(Node { value: 5, parent: RefCell { value: (Weak) },
children: RefCell { value: [Node { value: 3, parent: RefCell { value: (Weak) },
children: RefCell { value: [] } }] } })
```

Tidak adanya output tak terbatas menunjukkan bahwa kode ini tidak membuat reference
cycle. Kita juga bisa mengetahuinya dengan melihat nilai yang kita dapatkan dari memanggil
`Rc::strong_count` dan `Rc::weak_count`.

#### Memvisualisasikan Perubahan pada `strong_count` dan `weak_count`

Mari kita lihat bagaimana nilai `strong_count` dan `weak_count` dari instance `Rc<Node>`
berubah dengan membuat scope dalam yang baru dan memindahkan pembuatan
`branch` ke dalam scope tersebut. Dengan begitu, kita bisa melihat apa yang terjadi ketika `branch`
dibuat dan kemudian di-drop saat keluar dari scope. Modifikasinya ditunjukkan
di Listing 15-29.

<Listing number="15-29" file-name="src/main.rs" caption="Membuat `branch` di scope dalam dan memeriksa strong dan weak reference count">

```rust
{{#rustdoc_include ../listings/ch15-smart-pointers/listing-15-29/src/main.rs:here}}
```

</Listing>

Setelah `leaf` dibuat, `Rc<Node>`-nya memiliki strong count 1 dan weak
count 0. Di scope dalam, kita membuat `branch` dan mengaitkannya dengan
`leaf`, pada titik mana ketika kita mencetak count-nya, `Rc<Node>` di `branch`
akan memiliki strong count 1 dan weak count 1 (untuk `leaf.parent` yang menunjuk
ke `branch` dengan `Weak<Node>`). Ketika kita mencetak count di `leaf`, kita akan melihat
ia memiliki strong count 2 karena `branch` sekarang memiliki clone dari
`Rc<Node>` milik `leaf` yang disimpan di `branch.children` tapi masih akan memiliki weak
count 0.

Ketika scope dalam berakhir, `branch` keluar dari scope dan strong count dari
`Rc<Node>` menurun menjadi 0, jadi `Node`-nya di-drop. Weak count 1
dari `leaf.parent` tidak berpengaruh pada apakah `Node` di-drop atau tidak, jadi kita
tidak mendapatkan kebocoran memori!

Jika kita mencoba mengakses parent dari `leaf` setelah akhir scope, kita akan mendapatkan
`None` lagi. Di akhir program, `Rc<Node>` di `leaf` memiliki strong
count 1 dan weak count 0 karena variabel `leaf` sekarang menjadi satu-satunya
reference ke `Rc<Node>` lagi.

Semua logika yang mengelola count dan dropping nilai dibangun ke dalam
`Rc<T>` dan `Weak<T>` serta implementasi trait `Drop` mereka. Dengan
menentukan bahwa hubungan dari child ke parent-nya harus berupa
reference `Weak<T>` dalam definisi `Node`, kamu bisa membuat parent
node menunjuk ke child node dan sebaliknya tanpa membuat reference cycle
dan kebocoran memori.

## Ringkasan

Bab ini membahas cara menggunakan smart pointer untuk membuat jaminan dan trade-off yang berbeda dari yang dibuat Rust secara default dengan reference biasa. Tipe `Box<T>` memiliki ukuran yang diketahui dan menunjuk ke data yang dialokasikan di heap. Tipe `Rc<T>` melacak jumlah reference ke data di heap sehingga data tersebut bisa punya banyak owner. Tipe `RefCell<T>` dengan interior mutability memberi kita tipe yang bisa dipakai saat kita butuh tipe immutable tapi perlu mengubah nilai di dalamnya; tipe ini juga menegakkan aturan borrowing saat runtime, bukan saat compile time.

Kita juga membahas trait `Deref` dan `Drop`, yang memungkinkan banyak fungsionalitas smart pointer. Kita menjelajahi reference cycle yang bisa menyebabkan memory leak dan cara mencegahnya menggunakan `Weak<T>`.

Kalau bab ini membuatmu tertarik dan kamu ingin mengimplementasikan smart pointer sendiri, cek [“The Rustonomicon”][nomicon] untuk informasi yang lebih berguna.

Selanjutnya, kita akan membahas concurrency di Rust. Kamu bahkan akan mempelajari beberapa smart pointer baru.

[nomicon]: ../nomicon/index.html
