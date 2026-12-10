<!-- Old headings. Do not remove or links may break. -->

<a id="closures-anonymous-functions-that-can-capture-their-environment"></a>
<a id="closures-anonymous-functions-that-capture-their-environment"></a>

## Closures

Closure di Rust adalah function anonim yang bisa kamu simpan di dalam variable atau kamu oper sebagai argumen ke function lain. Kamu bisa membuat closure di satu tempat lalu memanggil closure itu di tempat lain untuk mengevaluasinya dalam konteks yang berbeda. Berbeda dengan function, closure bisa menangkap nilai dari scope tempat closure itu didefinisikan. Kita akan menunjukkan bagaimana fitur-fitur closure ini memungkinkan penggunaan ulang kode dan kustomisasi perilaku.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-an-abstraction-of-behavior-with-closures"></a>
<a id="refactoring-using-functions"></a>
<a id="refactoring-with-closures-to-store-code"></a>
<a id="capturing-the-environment-with-closures"></a>

### Menangkap Environment

Kita akan mulai dengan memeriksa bagaimana kita bisa menggunakan closure untuk menangkap nilai dari environment tempat closure itu didefinisikan untuk digunakan nanti. Berikut skenarionya: Sesekali, perusahaan kaos kita memberikan kaos edisi terbatas eksklusif kepada seseorang di mailing list kita sebagai promosi. Orang-orang di mailing list bisa secara opsional menambahkan warna favorit mereka ke profil mereka. Kalau orang yang terpilih untuk mendapat kaos gratis sudah mengatur warna favoritnya, mereka mendapat kaos dengan warna itu. Kalau orang tersebut belum menentukan warna favorit, mereka mendapat warna apa pun yang saat ini paling banyak dimiliki perusahaan.

Ada banyak cara untuk mengimplementasikan ini. Untuk contoh ini, kita akan menggunakan enum bernama `ShirtColor` yang memiliki varian `Red` dan `Blue` (membatasi jumlah warna yang tersedia demi kesederhanaan). Kita merepresentasikan inventaris perusahaan dengan struct `Inventory` yang memiliki field bernama `shirts` yang berisi `Vec<ShirtColor>` yang merepresentasikan warna kaos yang saat ini ada di stok. Method `giveaway` yang didefinisikan pada `Inventory` mengambil preferensi warna kaos opsional dari pemenang kaos gratis, dan mengembalikan warna kaos yang akan didapat orang tersebut. Pengaturan ini ditunjukkan di Listing 13-1.

<Listing number="13-1" file-name="src/main.rs" caption="Situasi giveaway perusahaan kaos">

```rust,noplayground
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-01/src/main.rs}}
```

</Listing>

`store` yang didefinisikan di `main` memiliki dua kaos biru dan satu kaos merah yang tersisa untuk dibagikan dalam promosi edisi terbatas ini. Kita memanggil method `giveaway` untuk pengguna yang menyukai kaos merah dan pengguna tanpa preferensi apa pun.

Sekali lagi, kode ini bisa diimplementasikan dengan banyak cara, dan di sini, untuk fokus pada closure, kita tetap menggunakan konsep-konsep yang sudah kamu pelajari, kecuali isi method `giveaway` yang menggunakan closure. Di method `giveaway`, kita mendapatkan preferensi pengguna sebagai parameter bertipe `Option<ShirtColor>` dan memanggil method `unwrap_or_else` pada `user_preference`. [`unwrap_or_else` method pada `Option<T>`][unwrap-or-else]<!-- ignore --> didefinisikan oleh standard library. Method ini mengambil satu argumen: sebuah closure tanpa argumen yang mengembalikan nilai `T` (tipe yang sama yang disimpan di varian `Some` dari `Option<T>`, dalam kasus ini `ShirtColor`). Kalau `Option<T>` adalah varian `Some`, `unwrap_or_else` mengembalikan nilai dari dalam `Some`. Kalau `Option<T>` adalah varian `None`, `unwrap_or_else` memanggil closure dan mengembalikan nilai yang dikembalikan oleh closure.

Kita menentukan ekspresi closure `|| self.most_stocked()` sebagai argumen untuk `unwrap_or_else`. Ini adalah closure yang tidak mengambil parameter apa pun (kalau closure memiliki parameter, parameternya akan muncul di antara dua tanda pipa vertikal). Isi closure memanggil `self.most_stocked()`. Kita mendefinisikan closure di sini, dan implementasi `unwrap_or_else` akan mengevaluasi closure nanti kalau hasilnya dibutuhkan.

Menjalankan kode ini mencetak yang berikut:

```console
{{#include ../listings/ch13-functional-features/listing-13-01/output.txt}}
```

Satu aspek menarik di sini adalah kita telah mengoper closure yang memanggil `self.most_stocked()` pada instance `Inventory` saat ini. Standard library tidak perlu tahu apa pun tentang tipe `Inventory` atau `ShirtColor` yang kita definisikan, atau logika yang ingin kita gunakan dalam skenario ini. Closure menangkap reference immutable ke instance `self` `Inventory` dan mengopernya bersama kode yang kita tentukan ke method `unwrap_or_else`. Function, di sisi lain, tidak bisa menangkap environment mereka dengan cara ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="closure-type-inference-and-annotation"></a>

### Menginferensi dan Menganotasi Tipe Closure

Ada lebih banyak perbedaan antara function dan closure. Closure biasanya tidak mengharuskan kamu menganotasi tipe parameter atau return value seperti yang dilakukan function `fn`. Anotasi tipe diwajibkan pada function karena tipe adalah bagian dari interface eksplisit yang diekspos ke pengguna kamu. Mendefinisikan interface ini secara kaku penting untuk memastikan bahwa semua orang setuju tentang tipe nilai apa yang digunakan dan dikembalikan sebuah function. Closure, di sisi lain, tidak digunakan dalam interface yang diekspos seperti ini: Closure disimpan di dalam variable, dan digunakan tanpa memberi nama dan mengeksposnya ke pengguna library kita.

Closure biasanya singkat dan hanya relevan dalam konteks yang sempit alih-alih dalam skenario sembarang. Dalam konteks terbatas ini, compiler bisa menginferensi tipe parameter dan return type, mirip dengan bagaimana compiler bisa menginferensi tipe sebagian besar variable (ada kasus langka di mana compiler juga membutuhkan anotasi tipe closure).

Seperti halnya variable, kita bisa menambahkan anotasi tipe kalau kita ingin meningkatkan eksplisititas dan kejelasan dengan mengorbankan menjadi lebih verbose daripada yang sebenarnya diperlukan. Menganotasi tipe untuk closure akan terlihat seperti definisi yang ditunjukkan di Listing 13-2. Dalam contoh ini, kita mendefinisikan closure dan menyimpannya di dalam variable alih-alih mendefinisikan closure di tempat kita mengopernya sebagai argumen, seperti yang kita lakukan di Listing 13-1.

<Listing number="13-2" file-name="src/main.rs" caption="Menambahkan anotasi tipe opsional untuk tipe parameter dan return value di dalam closure">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-02/src/main.rs:here}}
```

</Listing>

Dengan anotasi tipe ditambahkan, sintaks closure terlihat lebih mirip dengan sintaks function. Di sini, kita mendefinisikan function yang menambahkan 1 ke parameternya dan closure yang memiliki perilaku sama, untuk perbandingan. Kita telah menambahkan beberapa spasi untuk menyelaraskan bagian-bagian yang relevan. Ini mengilustrasikan bagaimana sintaks closure mirip dengan sintaks function kecuali penggunaan pipa dan jumlah sintaks yang opsional:

```rust,ignore
fn  add_one_v1   (x: u32) -> u32 { x + 1 }
let add_one_v2 = |x: u32| -> u32 { x + 1 };
let add_one_v3 = |x|             { x + 1 };
let add_one_v4 = |x|               x + 1  ;
```

Baris pertama menunjukkan definisi function dan baris kedua menunjukkan definisi closure yang dianotasi sepenuhnya. Di baris ketiga, kita menghapus anotasi tipe dari definisi closure. Di baris keempat, kita menghapus kurung kurawal, yang opsional karena isi closure hanya memiliki satu ekspresi. Ini semua adalah definisi valid yang akan menghasilkan perilaku sama ketika dipanggil. Baris `add_one_v3` dan `add_one_v4` mengharuskan closure dievaluasi agar bisa di-compile karena tipenya akan diinferensi dari penggunaannya. Ini mirip dengan `let v = Vec::new();` yang membutuhkan anotasi tipe atau nilai dari suatu tipe untuk dimasukkan ke dalam `Vec` agar Rust bisa menginferensi tipenya.

Untuk definisi closure, compiler akan menginferensi satu tipe konkret untuk setiap parameternya dan untuk return value-nya. Sebagai contoh, Listing 13-3 menunjukkan definisi closure singkat yang hanya mengembalikan nilai yang diterimanya sebagai parameter. Closure ini tidak terlalu berguna kecuali untuk keperluan contoh ini. Perhatikan bahwa kita belum menambahkan anotasi tipe apa pun ke definisinya. Karena tidak ada anotasi tipe, kita bisa memanggil closure dengan tipe apa pun, yang kita lakukan di sini dengan `String` untuk pertama kalinya. Kalau kita kemudian mencoba memanggil `example_closure` dengan integer, kita akan mendapat error.

<Listing number="13-3" file-name="src/main.rs" caption="Mencoba memanggil closure yang tipenya diinferensi dengan dua tipe berbeda">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-03/src/main.rs:here}}
```

</Listing>

Compiler memberi kita error ini:

```console
{{#include ../listings/ch13-functional-features/listing-13-03/output.txt}}
```

Pertama kali kita memanggil `example_closure` dengan nilai `String`, compiler menginferensi tipe `x` dan return type closure menjadi `String`. Tipe-tipe itu kemudian terkunci di dalam closure di `example_closure`, dan kita mendapat error tipe ketika kita selanjutnya mencoba menggunakan tipe berbeda dengan closure yang sama.

### Menangkap Reference atau Memindahkan Ownership

Closure bisa menangkap nilai dari environment mereka dengan tiga cara, yang secara langsung memetakan ke tiga cara sebuah function bisa mengambil parameter: borrowing secara immutable, borrowing secara mutable, dan mengambil ownership. Closure akan memutuskan mana yang digunakan berdasarkan apa yang dilakukan isi function terhadap nilai yang ditangkap.

Di Listing 13-4, kita mendefinisikan closure yang menangkap reference immutable ke vector bernama `list` karena closure hanya membutuhkan reference immutable untuk mencetak nilainya.

<Listing number="13-4" file-name="src/main.rs" caption="Mendefinisikan dan memanggil closure yang menangkap reference immutable">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-04/src/main.rs}}
```

</Listing>

Contoh ini juga mengilustrasikan bahwa sebuah variable bisa diikat ke definisi closure, dan kita nanti bisa memanggil closure dengan menggunakan nama variable dan tanda kurung seolah-olah nama variable itu adalah nama function.

Karena kita bisa memiliki beberapa reference immutable ke `list` pada saat yang sama, `list` masih bisa diakses dari kode sebelum definisi closure, setelah definisi closure tetapi sebelum closure dipanggil, dan setelah closure dipanggil. Kode ini berhasil di-compile, berjalan, dan mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-04/output.txt}}
```

Selanjutnya, di Listing 13-5, kita mengubah isi closure sehingga menambahkan elemen ke vector `list`. Closure sekarang menangkap reference mutable.

<Listing number="13-5" file-name="src/main.rs" caption="Mendefinisikan dan memanggil closure yang menangkap reference mutable">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-05/src/main.rs}}
```

</Listing>

Kode ini berhasil di-compile, berjalan, dan mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-05/output.txt}}
```

Perhatikan bahwa tidak ada lagi `println!` di antara definisi dan pemanggilan closure `borrows_mutably`: Ketika `borrows_mutably` didefinisikan, closure menangkap reference mutable ke `list`. Kita tidak menggunakan closure lagi setelah closure dipanggil, jadi mutable borrow berakhir. Di antara definisi closure dan pemanggilan closure, reference immutable untuk mencetak tidak diperbolehkan, karena tidak ada borrow lain yang diperbolehkan ketika ada mutable borrow. Coba tambahkan `println!` di sana untuk melihat pesan error apa yang kamu dapat!

Kalau kamu ingin memaksa closure untuk mengambil ownership dari nilai yang digunakannya di environment meskipun isi closure tidak benar-benar membutuhkan ownership, kamu bisa menggunakan keyword `move` sebelum daftar parameter.

Teknik ini kebanyakan berguna ketika mengoper closure ke thread baru untuk memindahkan data sehingga dimiliki oleh thread baru. Kita akan membahas thread dan mengapa kamu ingin menggunakannya secara detail di Bab 16 ketika kita membahas concurrency, tetapi untuk sekarang, mari kita jelajahi secara singkat membuat thread baru menggunakan closure yang membutuhkan keyword `move`. Listing 13-6 menunjukkan Listing 13-4 yang dimodifikasi untuk mencetak vector di thread baru alih-alih di main thread.

<Listing number="13-6" file-name="src/main.rs" caption="Menggunakan `move` untuk memaksa closure untuk thread mengambil ownership dari `list`">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-06/src/main.rs}}
```

</Listing>

Kita membuat thread baru, memberikan thread tersebut closure untuk dijalankan sebagai argumen. Isi closure mencetak list. Di Listing 13-4, closure hanya menangkap `list` menggunakan reference immutable karena itu adalah akses paling sedikit ke `list` yang dibutuhkan untuk mencetaknya. Dalam contoh ini, meskipun isi closure masih hanya membutuhkan reference immutable, kita perlu menentukan bahwa `list` harus dipindahkan ke dalam closure dengan menempatkan keyword `move` di awal definisi closure. Kalau main thread melakukan lebih banyak operasi sebelum memanggil `join` pada thread baru, thread baru mungkin selesai sebelum sisa main thread selesai, atau main thread mungkin selesai lebih dulu. Kalau main thread mempertahankan ownership dari `list` tetapi berakhir sebelum thread baru dan men-drop `list`, reference immutable di thread akan menjadi tidak valid. Oleh karena itu, compiler mengharuskan `list` dipindahkan ke dalam closure yang diberikan ke thread baru agar reference tetap valid. Coba hapus keyword `move` atau gunakan `list` di main thread setelah closure didefinisikan untuk melihat error compiler apa yang kamu dapat!

<!-- Old headings. Do not remove or links may break. -->

<a id="storing-closures-using-generic-parameters-and-the-fn-traits"></a>
<a id="limitations-of-the-cacher-implementation"></a>
<a id="moving-captured-values-out-of-the-closure-and-the-fn-traits"></a>
<a id="moving-captured-values-out-of-closures-and-the-fn-traits"></a>

### Memindahkan Nilai yang Ditangkap Keluar dari Closure

Setelah closure menangkap reference atau menangkap ownership dari sebuah nilai dari environment tempat closure didefinisikan (sehingga memengaruhi apa, kalau ada, yang dipindahkan _ke dalam_ closure), kode di dalam isi closure menentukan apa yang terjadi pada reference atau nilai tersebut ketika closure dievaluasi nanti (sehingga memengaruhi apa, kalau ada, yang dipindahkan _keluar dari_ closure).

Isi closure bisa melakukan salah satu dari berikut: Memindahkan nilai yang ditangkap keluar dari closure, memutasi nilai yang ditangkap, tidak memindahkan maupun memutasi nilai, atau tidak menangkap apa pun dari environment sejak awal.

Cara closure menangkap dan menangani nilai dari environment memengaruhi trait mana yang diimplementasikan closure, dan trait adalah cara function dan struct bisa menentukan jenis closure apa yang bisa mereka gunakan. Closure akan secara otomatis mengimplementasikan satu, dua, atau ketiga trait `Fn` ini, secara aditif, tergantung pada bagaimana isi closure menangani nilai-nilai tersebut:

* `FnOnce` berlaku untuk closure yang bisa dipanggil sekali. Semua closure mengimplementasikan setidaknya trait ini karena semua closure bisa dipanggil. Closure yang memindahkan nilai yang ditangkap keluar dari isinya hanya akan mengimplementasikan `FnOnce` dan tidak mengimplementasikan trait `Fn` lainnya karena hanya bisa dipanggil sekali.
* `FnMut` berlaku untuk closure yang tidak memindahkan nilai yang ditangkap keluar dari isinya tetapi mungkin memutasi nilai yang ditangkap. Closure ini bisa dipanggil lebih dari sekali.
* `Fn` berlaku untuk closure yang tidak memindahkan nilai yang ditangkap keluar dari isinya dan tidak memutasi nilai yang ditangkap, serta closure yang tidak menangkap apa pun dari environment mereka. Closure ini bisa dipanggil lebih dari sekali tanpa memutasi environment mereka, yang penting dalam kasus seperti memanggil closure beberapa kali secara bersamaan.

Mari kita lihat definisi method `unwrap_or_else` pada `Option<T>` yang kita gunakan di Listing 13-1:

```rust,ignore
impl<T> Option<T> {
    pub fn unwrap_or_else<F>(self, f: F) -> T
    where
        F: FnOnce() -> T
    {
        match self {
            Some(x) => x,
            None => f(),
        }
    }
}
```

Ingat bahwa `T` adalah generic type yang merepresentasikan tipe nilai di varian `Some` dari sebuah `Option`. Tipe `T` itu juga merupakan return type dari function `unwrap_or_else`: Kode yang memanggil `unwrap_or_else` pada `Option<String>`, misalnya, akan mendapatkan `String`.

Selanjutnya, perhatikan bahwa function `unwrap_or_else` memiliki parameter generic tambahan `F`. Tipe `F` adalah tipe dari parameter bernama `f`, yaitu closure yang kita berikan ketika memanggil `unwrap_or_else`.

Trait bound yang ditentukan pada generic type `F` adalah `FnOnce() -> T`, yang berarti `F` harus bisa dipanggil sekali, tidak mengambil argumen, dan mengembalikan `T`. Menggunakan `FnOnce` dalam trait bound mengekspresikan batasan bahwa `unwrap_or_else` tidak akan memanggil `f` lebih dari sekali. Di dalam isi `unwrap_or_else`, kita bisa melihat bahwa kalau `Option` adalah `Some`, `f` tidak akan dipanggil. Kalau `Option` adalah `None`, `f` akan dipanggil sekali. Karena semua closure mengimplementasikan `FnOnce`, `unwrap_or_else` menerima ketiga jenis closure dan sefleksibel mungkin.

> Catatan: Kalau yang ingin kita lakukan tidak membutuhkan penangkapan nilai dari environment, kita bisa menggunakan nama function alih-alih closure di tempat kita membutuhkan sesuatu yang mengimplementasikan salah satu trait `Fn`. Sebagai contoh, pada nilai `Option<Vec<T>>`, kita bisa memanggil `unwrap_or_else(Vec::new)` untuk mendapatkan vector baru yang kosong kalau nilainya adalah `None`. Compiler secara otomatis mengimplementasikan trait `Fn` mana pun yang berlaku untuk definisi function.

Sekarang mari kita lihat method standard library `sort_by_key`, yang didefinisikan pada slice, untuk melihat bagaimana itu berbeda dari `unwrap_or_else` dan mengapa `sort_by_key` menggunakan `FnMut` alih-alih `FnOnce` untuk trait bound-nya. Closure mendapatkan satu argumen berupa reference ke item saat ini di slice yang sedang dipertimbangkan, dan mengembalikan nilai bertipe `K` yang bisa diurutkan. Function ini berguna ketika kamu ingin mengurutkan slice berdasarkan atribut tertentu dari setiap item. Di Listing 13-7, kita memiliki daftar instance `Rectangle`, dan kita menggunakan `sort_by_key` untuk mengurutkannya berdasarkan atribut `width` dari rendah ke tinggi.

<Listing number="13-7" file-name="src/main.rs" caption="Menggunakan `sort_by_key` untuk mengurutkan rectangle berdasarkan width">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-07/src/main.rs}}
```

</Listing>

Kode ini mencetak:

```console
{{#include ../listings/ch13-functional-features/listing-13-07/output.txt}}
```

Alasan `sort_by_key` didefinisikan untuk mengambil closure `FnMut` adalah karena method ini memanggil closure beberapa kali: sekali untuk setiap item di slice. Closure `|r| r.width` tidak menangkap, memutasi, atau memindahkan apa pun keluar dari environment-nya, sehingga memenuhi persyaratan trait bound.

Sebaliknya, Listing 13-8 menunjukkan contoh closure yang hanya mengimplementasikan trait `FnOnce`, karena memindahkan nilai keluar dari environment. Compiler tidak akan membiarkan kita menggunakan closure ini dengan `sort_by_key`.

<Listing number="13-8" file-name="src/main.rs" caption="Mencoba menggunakan closure `FnOnce` dengan `sort_by_key`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-08/src/main.rs}}
```

</Listing>

Ini adalah cara yang dibuat-buat dan berbelit (yang tidak berhasil) untuk mencoba menghitung berapa kali `sort_by_key` memanggil closure ketika mengurutkan `list`. Kode ini mencoba melakukan penghitungan dengan mendorong `value`—sebuah `String` dari environment closure—ke dalam vector `sort_operations`. Closure menangkap `value` lalu memindahkan `value` keluar dari closure dengan mentransfer ownership `value` ke vector `sort_operations`. Closure ini bisa dipanggil sekali; mencoba memanggilnya untuk kedua kalinya tidak akan berhasil, karena `value` tidak lagi berada di environment untuk didorong ke `sort_operations` lagi! Oleh karena itu, closure ini hanya mengimplementasikan `FnOnce`. Ketika kita mencoba meng-compile kode ini, kita mendapat error bahwa `value` tidak bisa dipindahkan keluar dari closure karena closure harus mengimplementasikan `FnMut`:

```console
{{#include ../listings/ch13-functional-features/listing-13-08/output.txt}}
```

Error menunjuk ke baris di isi closure yang memindahkan `value` keluar dari environment. Untuk memperbaikinya, kita perlu mengubah isi closure sehingga tidak memindahkan nilai keluar dari environment. Menyimpan counter di environment dan menaikkan nilainya di isi closure adalah cara yang lebih lugas untuk menghitung berapa kali closure dipanggil. Closure di Listing 13-9 berfungsi dengan `sort_by_key` karena hanya menangkap reference mutable ke counter `num_sort_operations` dan karenanya bisa dipanggil lebih dari sekali.

<Listing number="13-9" file-name="src/main.rs" caption="Menggunakan closure `FnMut` dengan `sort_by_key` diperbolehkan.">

```rust
{{#rustdoc_include ../listings/ch13-functional-features/listing-13-09/src/main.rs}}
```

</Listing>

Trait `Fn` penting ketika mendefinisikan atau menggunakan function atau tipe yang memanfaatkan closure. Di bagian selanjutnya, kita akan membahas iterator. Banyak method iterator mengambil argumen closure, jadi ingatlah detail-detail closure ini saat kita melanjutkan!

[unwrap-or-else]: ../std/option/enum.Option.html#method.unwrap_or_else
