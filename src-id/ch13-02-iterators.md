## Memproses Rangkaian Item dengan Iterator

Pola iterator memungkinkan kamu melakukan suatu tugas pada rangkaian item satu per satu. Sebuah iterator bertanggung jawab atas logika untuk mengiterasi setiap item dan menentukan kapan rangkaian tersebut selesai. Saat kamu menggunakan iterator, kamu tidak perlu mengimplementasikan ulang logika tersebut sendiri.

Di Rust, iterator bersifat _lazy_, artinya mereka tidak melakukan apa-apa sampai kamu memanggil method yang mengonsumsi iterator untuk menghabiskannya. Sebagai contoh, kode di Listing 13-10 membuat sebuah iterator atas item-item di dalam vector `v1` dengan memanggil method `iter` yang didefinisikan pada `Vec<T>`. Kode ini dengan sendirinya tidak melakukan hal yang berguna.

<Listing number="13-10" file-name="src/main.rs" caption="Membuat sebuah iterator">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-10/src/main.rs:here}}
```

</Listing>

Iterator disimpan di dalam variabel `v1_iter`. Setelah kita membuat sebuah iterator, kita bisa menggunakannya dengan berbagai cara. Di Listing 3-5, kita mengiterasi sebuah array menggunakan `for` loop untuk mengeksekusi beberapa kode pada setiap itemnya. Di balik layar, ini secara implisit membuat lalu mengonsumsi sebuah iterator, tapi kita melewatkan bagaimana tepatnya hal itu bekerja sampai sekarang.

Pada contoh di Listing 13-11, kita memisahkan pembuatan iterator dari penggunaan iterator di dalam `for` loop. Ketika `for` loop dipanggil menggunakan iterator di `v1_iter`, setiap elemen di dalam iterator digunakan dalam satu iterasi loop, yang mencetak setiap nilai.

<Listing number="13-11" file-name="src/main.rs" caption="Menggunakan sebuah iterator di dalam `for` loop">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-11/src/main.rs:here}}
```

</Listing>

Di bahasa-bahasa yang tidak menyediakan iterator dari standard library-nya, kamu kemungkinan akan menulis fungsionalitas yang sama dengan memulai sebuah variabel pada indeks 0, menggunakan variabel itu untuk mengindeks ke dalam vector untuk mendapatkan sebuah nilai, dan menaikkan nilai variabel di dalam loop sampai mencapai jumlah total item di dalam vector.

Iterator menangani semua logika itu untukmu, mengurangi kode berulang yang berpotensi kamu salah tulis. Iterator memberimu lebih banyak fleksibilitas untuk menggunakan logika yang sama dengan banyak jenis rangkaian yang berbeda, bukan hanya struktur data yang bisa kamu indeks, seperti vector. Mari kita periksa bagaimana iterator melakukan itu.

### Trait `Iterator` dan Method `next`

Semua iterator mengimplementasikan sebuah trait bernama `Iterator` yang didefinisikan di standard library. Definisi trait tersebut terlihat seperti ini:

```rust
pub trait Iterator {
    type Item;

    fn next(&mut self) -> Option<Self::Item>;

    // methods with default implementations elided
}
```

Perhatikan bahwa definisi ini menggunakan beberapa sintaks baru: `type Item` dan `Self::Item`, yang mendefinisikan sebuah associated type dengan trait ini. Kita akan membahas associated type secara mendalam di Bab 20. Untuk sekarang, yang perlu kamu tahu adalah kode ini menyatakan bahwa mengimplementasikan trait `Iterator` mengharuskan kamu juga mendefinisikan sebuah tipe `Item`, dan tipe `Item` ini digunakan pada return type dari method `next`. Dengan kata lain, tipe `Item` akan menjadi tipe yang dikembalikan dari iterator.

Trait `Iterator` hanya mengharuskan implementor untuk mendefinisikan satu method: method `next`, yang mengembalikan satu item dari iterator setiap kali dipanggil, dibungkus dalam `Some`, dan, ketika iterasi selesai, mengembalikan `None`.

Kita bisa memanggil method `next` pada iterator secara langsung; Listing 13-12 mendemonstrasikan nilai-nilai apa yang dikembalikan dari pemanggilan `next` berulang kali pada iterator yang dibuat dari vector.

<Listing number="13-12" file-name="src/lib.rs" caption="Memanggil method `next` pada sebuah iterator">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-12/src/lib.rs:here}}
```

</Listing>

Perhatikan bahwa kita perlu membuat `v1_iter` mutable: Memanggil method `next` pada sebuah iterator mengubah state internal yang digunakan iterator untuk melacak posisinya di dalam rangkaian. Dengan kata lain, kode ini _mengonsumsi_, atau menghabiskan, iterator. Setiap pemanggilan `next` memakan satu item dari iterator. Kita tidak perlu membuat `v1_iter` mutable ketika kita menggunakan `for` loop, karena loop tersebut mengambil ownership dari `v1_iter` dan membuatnya mutable di balik layar.

Perhatikan juga bahwa nilai-nilai yang kita dapatkan dari pemanggilan `next` adalah reference immutable ke nilai-nilai di dalam vector. Method `iter` menghasilkan sebuah iterator atas reference immutable. Jika kita ingin membuat sebuah iterator yang mengambil ownership dari `v1` dan mengembalikan nilai-nilai yang dimiliki, kita bisa memanggil `into_iter` alih-alih `iter`. Serupa dengan itu, jika kita ingin mengiterasi atas reference mutable, kita bisa memanggil `iter_mut` alih-alih `iter`.

### Method yang Mengonsumsi Iterator

Trait `Iterator` memiliki sejumlah method berbeda dengan implementasi default yang disediakan oleh standard library; kamu bisa mengetahui tentang method-method ini dengan melihat dokumentasi API standard library untuk trait `Iterator`. Beberapa method ini memanggil method `next` di dalam definisinya, itulah sebabnya kamu diharuskan mengimplementasikan method `next` ketika mengimplementasikan trait `Iterator`.

Method yang memanggil `next` disebut _consuming adapter_ karena memanggilnya menghabiskan iterator. Salah satu contohnya adalah method `sum`, yang mengambil ownership dari iterator dan mengiterasi item-itemnya dengan memanggil `next` berulang kali, sehingga mengonsumsi iterator. Saat mengiterasi, ia menambahkan setiap item ke total berjalan dan mengembalikan total tersebut ketika iterasi selesai. Listing 13-13 memiliki sebuah test yang mengilustrasikan penggunaan method `sum`.

<Listing number="13-13" file-name="src/lib.rs" caption="Memanggil method `sum` untuk mendapatkan total semua item di dalam iterator">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-13/src/lib.rs:here}}
```

</Listing>

Kita tidak diizinkan menggunakan `v1_iter` setelah pemanggilan `sum`, karena `sum` mengambil ownership dari iterator yang kita panggil method-nya.

### Method yang Menghasilkan Iterator Lain

_Iterator adapter_ adalah method yang didefinisikan pada trait `Iterator` yang tidak mengonsumsi iterator. Sebaliknya, mereka menghasilkan iterator yang berbeda dengan mengubah beberapa aspek dari iterator asli.

Listing 13-14 menunjukkan contoh pemanggilan method iterator adapter `map`, yang mengambil sebuah closure untuk dipanggil pada setiap item saat item-item tersebut diiterasi. Method `map` mengembalikan sebuah iterator baru yang menghasilkan item-item yang telah dimodifikasi. Closure di sini membuat sebuah iterator baru di mana setiap item dari vector akan dinaikkan sebesar 1.

<Listing number="13-14" file-name="src/main.rs" caption="Memanggil iterator adapter `map` untuk membuat sebuah iterator baru">

```rust,not_desired_behavior
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-14/src/main.rs:here}}
```

</Listing>

Namun, kode ini menghasilkan sebuah peringatan:

```console
{{#include ../listings/ch13-functional-features/listing-13-14/output.txt}}
```

Kode di Listing 13-14 tidak melakukan apa-apa; closure yang kita tentukan tidak pernah dipanggil. Peringatan tersebut mengingatkan kita alasannya: Iterator adapter bersifat lazy, dan kita perlu mengonsumsi iterator di sini.

Untuk memperbaiki peringatan ini dan mengonsumsi iterator, kita akan menggunakan method `collect`, yang kita gunakan dengan `env::args` di Listing 12-1. Method ini mengonsumsi iterator dan mengumpulkan nilai-nilai hasilnya ke dalam sebuah tipe data collection.

Di Listing 13-15, kita mengumpulkan hasil iterasi atas iterator yang dikembalikan dari pemanggilan `map` ke dalam sebuah vector. Vector ini pada akhirnya akan berisi setiap item dari vector asli, dinaikkan sebesar 1.

<Listing number="13-15" file-name="src/main.rs" caption="Memanggil method `map` untuk membuat sebuah iterator baru, lalu memanggil method `collect` untuk mengonsumsi iterator baru tersebut dan membuat sebuah vector">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-15/src/main.rs:here}}
```

</Listing>

Karena `map` mengambil sebuah closure, kita bisa menentukan operasi apa pun yang ingin kita lakukan pada setiap item. Ini adalah contoh yang bagus tentang bagaimana closure memungkinkanmu menyesuaikan beberapa perilaku sambil menggunakan kembali perilaku iterasi yang disediakan oleh trait `Iterator`.

Kamu bisa merangkai beberapa pemanggilan ke iterator adapter untuk melakukan aksi kompleks dengan cara yang mudah dibaca. Tapi karena semua iterator bersifat lazy, kamu harus memanggil salah satu method consuming adapter untuk mendapatkan hasil dari pemanggilan iterator adapter.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-closures-that-capture-their-environment"></a>

### Closure yang Menangkap Environment-nya

Banyak iterator adapter mengambil closure sebagai argumen, dan biasanya closure yang akan kita tentukan sebagai argumen untuk iterator adapter adalah closure yang menangkap environment-nya.

Untuk contoh ini, kita akan menggunakan method `filter` yang mengambil sebuah closure. Closure tersebut mendapatkan sebuah item dari iterator dan mengembalikan sebuah `bool`. Jika closure mengembalikan `true`, nilai tersebut akan disertakan di dalam iterator yang dihasilkan oleh `filter`. Jika closure mengembalikan `false`, nilai tersebut tidak akan disertakan.

Di Listing 13-16, kita menggunakan `filter` dengan sebuah closure yang menangkap variabel `shoe_size` dari environment-nya untuk mengiterasi atas sebuah collection berisi instance struct `Shoe`. Ia akan mengembalikan hanya sepatu yang berukuran sesuai yang ditentukan.

<Listing number="13-16" file-name="src/lib.rs" caption="Menggunakan method `filter` dengan sebuah closure yang menangkap `shoe_size`">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-16/src/lib.rs}}
```

</Listing>

Fungsi `shoes_in_size` mengambil ownership dari sebuah vector berisi sepatu dan sebuah ukuran sepatu sebagai parameter. Ia mengembalikan sebuah vector yang hanya berisi sepatu dengan ukuran yang ditentukan.

Di dalam body `shoes_in_size`, kita memanggil `into_iter` untuk membuat sebuah iterator yang mengambil ownership dari vector. Lalu, kita memanggil `filter` untuk mengadaptasi iterator tersebut menjadi iterator baru yang hanya berisi elemen-elemen yang closure-nya mengembalikan `true`.

Closure tersebut menangkap parameter `shoe_size` dari environment dan membandingkan nilainya dengan ukuran setiap sepatu, hanya menyimpan sepatu dengan ukuran yang ditentukan. Akhirnya, memanggil `collect` mengumpulkan nilai-nilai yang dikembalikan oleh iterator yang telah diadaptasi ke dalam sebuah vector yang dikembalikan oleh fungsi tersebut.

Test tersebut menunjukkan bahwa ketika kita memanggil `shoes_in_size`, kita hanya mendapatkan kembali sepatu yang memiliki ukuran yang sama dengan nilai yang kita tentukan.
