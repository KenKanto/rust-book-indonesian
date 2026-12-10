<!-- Old headings. Do not remove or links may break. -->

<a id="using-trait-objects-that-allow-for-values-of-different-types"></a>

## Menggunakan Trait Object untuk Mengabstraksi Perilaku yang Sama

Di Bab 8, kita sempat menyinggung bahwa salah satu keterbatasan vector adalah ia hanya bisa menyimpan elemen dari satu tipe saja. Kita membuat solusi sementara di Listing 8-9 dengan mendefinisikan enum `SpreadsheetCell` yang punya varian untuk menampung integer, float, dan teks. Artinya, kita bisa menyimpan berbagai tipe data di setiap sel dan tetap punya vector yang merepresentasikan satu baris sel. Ini solusi yang sangat bagus ketika item-item yang bisa saling ditukar merupakan kumpulan tipe tetap yang sudah kita ketahui saat kode kita di-compile.

Namun, kadang kita ingin pengguna library kita bisa memperluas kumpulan tipe yang valid dalam situasi tertentu. Untuk menunjukkan bagaimana kita bisa mencapai ini, kita akan membuat contoh alat graphical user interface (GUI) yang mengiterasi sebuah daftar item, memanggil method `draw` pada masing-masing item untuk menggambarnya ke layar—teknik yang umum untuk alat GUI. Kita akan membuat library crate bernama `gui` yang berisi struktur sebuah library GUI. Crate ini mungkin menyertakan beberapa tipe untuk digunakan orang, seperti `Button` atau `TextField`. Selain itu, pengguna `gui` akan ingin membuat tipe mereka sendiri yang bisa digambar: Misalnya, seorang programmer mungkin menambahkan `Image`, dan yang lain mungkin menambahkan `SelectBox`.

Saat menulis library tersebut, kita tidak bisa mengetahui dan mendefinisikan semua tipe yang mungkin ingin dibuat programmer lain. Tapi kita tahu bahwa `gui` perlu melacak banyak nilai dari berbagai tipe, dan ia perlu memanggil method `draw` pada setiap nilai yang bertipe berbeda-beda itu. Ia tidak perlu tahu persis apa yang akan terjadi saat kita memanggil method `draw`, cukup bahwa nilai tersebut akan memiliki method itu yang tersedia untuk kita panggil.

Untuk melakukan ini dalam bahasa yang punya inheritance, kita mungkin mendefinisikan class bernama `Component` yang memiliki method bernama `draw`. Class lain, seperti `Button`, `Image`, dan `SelectBox`, akan mewarisi dari `Component` dan dengan demikian mewarisi method `draw`. Masing-masing bisa meng-override method `draw` untuk mendefinisikan perilaku kustomnya, tetapi framework bisa memperlakukan semua tipe itu seolah-olah mereka adalah instance `Component` dan memanggil `draw` pada mereka. Tapi karena Rust tidak punya inheritance, kita butuh cara lain untuk menyusun library `gui` agar pengguna bisa membuat tipe baru yang kompatibel dengan library tersebut.

### Mendefinisikan Trait untuk Perilaku yang Sama

Untuk mengimplementasikan perilaku yang kita inginkan pada `gui`, kita akan mendefinisikan trait bernama `Draw` yang memiliki satu method bernama `draw`. Lalu, kita bisa mendefinisikan vector yang menampung trait object. Sebuah _trait object_ menunjuk ke instance dari tipe yang mengimplementasikan trait yang kita tentukan sekaligus ke tabel yang digunakan untuk mencari method trait pada tipe tersebut saat runtime. Kita membuat trait object dengan menentukan semacam pointer, seperti reference atau smart pointer `Box<T>`, lalu keyword `dyn`, lalu menentukan trait yang relevan. (Kita akan membahas alasan trait object harus menggunakan pointer di [“Dynamically Sized Types and the `Sized` Trait”][dynamically-sized]<!-- ignore --> di Bab 20.) Kita bisa menggunakan trait object sebagai pengganti tipe generic atau tipe konkret. Di mana pun kita menggunakan trait object, sistem tipe Rust akan memastikan saat compile time bahwa nilai apa pun yang digunakan dalam konteks itu akan mengimplementasikan trait dari trait object tersebut. Akibatnya, kita tidak perlu mengetahui semua tipe yang mungkin saat compile time.

Kita sudah menyinggung bahwa di Rust, kita menghindari menyebut struct dan enum sebagai “object” untuk membedakannya dari object di bahasa lain. Dalam struct atau enum, data di field struct dan perilaku di blok `impl` terpisah, sedangkan di bahasa lain, data dan perilaku yang digabung menjadi satu konsep sering disebut object. Trait object berbeda dari object di bahasa lain karena kita tidak bisa menambahkan data ke trait object. Trait object tidak seumum itu kegunaannya dibanding object di bahasa lain: Tujuan spesifiknya adalah memungkinkan abstraksi atas perilaku yang sama.

Listing 18-3 menunjukkan cara mendefinisikan trait bernama `Draw` dengan satu method bernama `draw`.

<Listing number="18-3" file-name="src/lib.rs" caption="Definisi trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-03/src/lib.rs}}
```

</Listing>

Sintaks ini seharusnya sudah familiar dari pembahasan kita tentang cara mendefinisikan trait di Bab 10. Berikutnya ada sintaks baru: Listing 18-4 mendefinisikan struct bernama `Screen` yang menampung vector bernama `components`. Vector ini bertipe `Box<dyn Draw>`, yang merupakan trait object; ia adalah pengganti untuk tipe apa pun di dalam `Box` yang mengimplementasikan trait `Draw`.

<Listing number="18-4" file-name="src/lib.rs" caption="Definisi struct `Screen` dengan field `components` yang menampung vector trait object yang mengimplementasikan trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-04/src/lib.rs:here}}
```

</Listing>

Pada struct `Screen`, kita akan mendefinisikan method bernama `run` yang akan memanggil method `draw` pada setiap `components`-nya, seperti yang ditunjukkan di Listing 18-5.

<Listing number="18-5" file-name="src/lib.rs" caption="Method `run` pada `Screen` yang memanggil method `draw` pada setiap component">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-05/src/lib.rs:here}}
```

</Listing>

Ini bekerja berbeda dari mendefinisikan struct yang menggunakan parameter tipe generic dengan trait bound. Parameter tipe generic hanya bisa digantikan dengan satu tipe konkret pada satu waktu, sedangkan trait object memungkinkan beberapa tipe konkret untuk mengisi trait object tersebut saat runtime. Sebagai contoh, kita bisa mendefinisikan struct `Screen` menggunakan tipe generic dan trait bound, seperti di Listing 18-6.

<Listing number="18-6" file-name="src/lib.rs" caption="Implementasi alternatif struct `Screen` dan method `run`-nya menggunakan generic dan trait bound">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-06/src/lib.rs:here}}
```

</Listing>

Ini membatasi kita pada instance `Screen` yang memiliki daftar component yang semuanya bertipe `Button` atau semuanya bertipe `TextField`. Jika kamu hanya akan memiliki koleksi yang homogen, menggunakan generic dan trait bound lebih disukai karena definisinya akan di-monomorphize saat compile time untuk menggunakan tipe konkretnya.

Di sisi lain, dengan method yang menggunakan trait object, satu instance `Screen` bisa menampung `Vec<T>` yang berisi `Box<Button>` sekaligus `Box<TextField>`. Mari kita lihat bagaimana ini bekerja, lalu kita akan membahas implikasi performa saat runtime-nya.

### Mengimplementasikan Trait

Sekarang kita akan menambahkan beberapa tipe yang mengimplementasikan trait `Draw`. Kita akan menyediakan tipe `Button`. Sekali lagi, mengimplementasikan library GUI sungguhan di luar cakupan buku ini, jadi method `draw` tidak akan punya implementasi yang berguna di body-nya. Untuk membayangkan seperti apa implementasinya, struct `Button` mungkin punya field untuk `width`, `height`, dan `label`, seperti yang ditunjukkan di Listing 18-7.

<Listing number="18-7" file-name="src/lib.rs" caption="Struct `Button` yang mengimplementasikan trait `Draw`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-07/src/lib.rs:here}}
```

</Listing>

Field `width`, `height`, dan `label` pada `Button` akan berbeda dari field pada component lain; misalnya, tipe `TextField` mungkin punya field yang sama ditambah field `placeholder`. Setiap tipe yang ingin kita gambar ke layar akan mengimplementasikan trait `Draw` tetapi akan menggunakan kode berbeda di method `draw` untuk mendefinisikan cara menggambar tipe tertentu itu, seperti yang dilakukan `Button` di sini (tanpa kode GUI sungguhan, seperti yang sudah disebutkan). Tipe `Button`, misalnya, mungkin punya blok `impl` tambahan yang berisi method terkait apa yang terjadi saat pengguna mengklik tombol. Method semacam ini tidak akan berlaku untuk tipe seperti `TextField`.

Jika seseorang yang menggunakan library kita memutuskan untuk mengimplementasikan struct `SelectBox` yang punya field `width`, `height`, dan `options`, mereka juga akan mengimplementasikan trait `Draw` pada tipe `SelectBox`, seperti yang ditunjukkan di Listing 18-8.

<Listing number="18-8" file-name="src/main.rs" caption="Crate lain yang menggunakan `gui` dan mengimplementasikan trait `Draw` pada struct `SelectBox`">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-08/src/main.rs:here}}
```

</Listing>

Pengguna library kita sekarang bisa menulis fungsi `main` mereka untuk membuat instance `Screen`. Ke instance `Screen` tersebut, mereka bisa menambahkan `SelectBox` dan `Button` dengan menaruh masing-masing di dalam `Box<T>` agar menjadi trait object. Mereka kemudian bisa memanggil method `run` pada instance `Screen`, yang akan memanggil `draw` pada setiap component-nya. Listing 18-9 menunjukkan implementasi ini.

<Listing number="18-9" file-name="src/main.rs" caption="Menggunakan trait object untuk menyimpan nilai dari berbagai tipe yang mengimplementasikan trait yang sama">

```rust,ignore
{{#rustdoc_include ../listings/ch18-oop/listing-18-09/src/main.rs:here}}
```

</Listing>

Saat kita menulis library tersebut, kita tidak tahu bahwa seseorang mungkin menambahkan tipe `SelectBox`, tetapi implementasi `Screen` kita bisa beroperasi pada tipe baru itu dan menggambarnya karena `SelectBox` mengimplementasikan trait `Draw`, yang berarti ia mengimplementasikan method `draw`.

Konsep ini—hanya peduli pada pesan yang direspons sebuah nilai alih-alih tipe konkret nilai tersebut—mirip dengan konsep _duck typing_ di bahasa yang bertipe dinamis: Jika ia berjalan seperti bebek dan bersuara seperti bebek, maka ia pasti bebek! Dalam implementasi `run` pada `Screen` di Listing 18-5, `run` tidak perlu tahu apa tipe konkret setiap component. Ia tidak memeriksa apakah sebuah component adalah instance `Button` atau `SelectBox`, ia hanya memanggil method `draw` pada component tersebut. Dengan menentukan `Box<dyn Draw>` sebagai tipe nilai-nilai di vector `components`, kita telah mendefinisikan `Screen` agar membutuhkan nilai-nilai yang bisa kita panggil method `draw`-nya.

Keuntungan menggunakan trait object dan sistem tipe Rust untuk menulis kode yang mirip dengan kode yang menggunakan duck typing adalah kita tidak pernah harus memeriksa apakah sebuah nilai mengimplementasikan method tertentu saat runtime atau khawatir mendapat error jika sebuah nilai tidak mengimplementasikan method tetapi kita tetap memanggilnya. Rust tidak akan meng-compile kode kita jika nilai-nilainya tidak mengimplementasikan trait yang dibutuhkan trait object.

Sebagai contoh, Listing 18-10 menunjukkan apa yang terjadi jika kita mencoba membuat `Screen` dengan `String` sebagai component.

<Listing number="18-10" file-name="src/main.rs" caption="Mencoba menggunakan tipe yang tidak mengimplementasikan trait dari trait object">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch18-oop/listing-18-10/src/main.rs}}
```

</Listing>

Kita akan mendapat error ini karena `String` tidak mengimplementasikan trait `Draw`:

```console
{{#include ../listings/ch18-oop/listing-18-10/output.txt}}
```

Error ini memberi tahu kita bahwa entah kita memberikan sesuatu ke `Screen` yang tidak kita maksudkan untuk diberikan sehingga seharusnya memberikan tipe lain, atau kita harus mengimplementasikan `Draw` pada `String` agar `Screen` bisa memanggil `draw` padanya.

<!-- Old headings. Do not remove or links may break. -->

<a id="trait-objects-perform-dynamic-dispatch"></a>

### Melakukan Dynamic Dispatch

Ingat di [“Performance of Code Using
Generics”][performance-of-code-using-generics]<!-- ignore --> di Bab 10 pembahasan kita tentang proses monomorphization yang dilakukan compiler pada generic: Compiler menghasilkan implementasi non-generic dari fungsi dan method untuk setiap tipe konkret yang kita gunakan sebagai pengganti parameter tipe generic. Kode yang dihasilkan dari monomorphization melakukan _static dispatch_, yaitu ketika compiler mengetahui method apa yang kamu panggil saat compile time. Ini berlawanan dengan _dynamic dispatch_, yaitu ketika compiler tidak bisa tahu saat compile time method apa yang kamu panggil. Dalam kasus dynamic dispatch, compiler menghasilkan kode yang saat runtime akan mengetahui method mana yang harus dipanggil.

Saat kita menggunakan trait object, Rust harus menggunakan dynamic dispatch. Compiler tidak mengetahui semua tipe yang mungkin digunakan dengan kode yang menggunakan trait object, jadi ia tidak tahu method mana yang diimplementasikan pada tipe mana yang harus dipanggil. Sebaliknya, saat runtime, Rust menggunakan pointer di dalam trait object untuk mengetahui method mana yang harus dipanggil. Pencarian ini menimbulkan biaya runtime yang tidak terjadi pada static dispatch. Dynamic dispatch juga mencegah compiler memilih untuk meng-inline kode sebuah method, yang pada gilirannya mencegah beberapa optimisasi, dan Rust punya beberapa aturan tentang di mana kamu bisa dan tidak bisa menggunakan dynamic dispatch, yang disebut _dyn compatibility_. Aturan-aturan itu di luar cakupan pembahasan ini, tetapi kamu bisa membaca lebih lanjut tentangnya [di reference][dyn-compatibility]<!-- ignore -->. Namun, kita memang mendapat fleksibilitas ekstra dalam kode yang kita tulis di Listing 18-5 dan bisa didukung di Listing 18-9, jadi ini adalah trade-off yang perlu dipertimbangkan.

[performance-of-code-using-generics]: ch10-01-syntax.html#performance-of-code-using-generics
[dynamically-sized]: ch20-03-advanced-types.html#dynamically-sized-types-and-the-sized-trait
[dyn-compatibility]: https://doc.rust-lang.org/reference/items/traits.html#dyn-compatibility
