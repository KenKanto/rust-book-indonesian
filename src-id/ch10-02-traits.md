<!-- Old headings. Do not remove or links may break. -->

<a id="traits-defining-shared-behavior"></a>

## Mendefinisikan Perilaku Bersama dengan Trait

Sebuah _trait_ mendefinisikan fungsionalitas yang dimiliki suatu tipe tertentu dan bisa dibagikan ke tipe lain. Kita bisa menggunakan trait untuk mendefinisikan perilaku bersama secara abstrak. Kita juga bisa menggunakan _trait bound_ untuk menyatakan bahwa sebuah generic type bisa berupa tipe apa saja yang memiliki perilaku tertentu.

> Catatan: Trait mirip dengan fitur yang sering disebut _interface_ di bahasa lain, meskipun ada beberapa perbedaan.

### Mendefinisikan Trait

Perilaku sebuah tipe terdiri dari method-method yang bisa kita panggil pada tipe tersebut. Tipe-tipe yang berbeda berbagi perilaku yang sama jika kita bisa memanggil method yang sama pada semua tipe itu. Definisi trait adalah cara untuk mengelompokkan signature method bersama-sama untuk mendefinisikan sekumpulan perilaku yang diperlukan untuk mencapai suatu tujuan.

Sebagai contoh, misalkan kita punya beberapa struct yang menyimpan berbagai jenis dan jumlah teks: sebuah struct `NewsArticle` yang menyimpan berita yang dilaporkan dari lokasi tertentu dan sebuah `SocialPost` yang bisa berisi paling banyak 280 karakter beserta metadata yang menunjukkan apakah itu post baru, repost, atau balasan ke post lain.

Kita ingin membuat sebuah library crate agregator media bernama `aggregator` yang bisa menampilkan ringkasan data yang mungkin tersimpan dalam instance `NewsArticle` atau `SocialPost`. Untuk melakukannya, kita butuh ringkasan dari tiap tipe, dan kita akan meminta ringkasan itu dengan memanggil method `summarize` pada sebuah instance. Listing 10-12 menunjukkan definisi trait `Summary` yang publik yang mengekspresikan perilaku ini.

<Listing number="10-12" file-name="src/lib.rs" caption="Sebuah trait `Summary` yang terdiri dari perilaku yang disediakan oleh method `summarize`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-12/src/lib.rs}}
```

</Listing>

Di sini, kita mendeklarasikan sebuah trait menggunakan keyword `trait` lalu nama trait-nya, yaitu `Summary` dalam kasus ini. Kita juga mendeklarasikan trait sebagai `pub` supaya crate yang bergantung pada crate ini juga bisa memanfaatkan trait ini, seperti yang akan kita lihat di beberapa contoh. Di dalam kurung kurawal, kita mendeklarasikan signature method yang mendeskripsikan perilaku tipe-tipe yang mengimplementasikan trait ini, yang dalam kasus ini adalah `fn summarize(&self) -> String`.

Setelah signature method, alih-alih memberikan implementasi di dalam kurung kurawal, kita menggunakan titik koma. Setiap tipe yang mengimplementasikan trait ini harus menyediakan perilaku kustomnya sendiri untuk body method tersebut. Compiler akan menegakkan bahwa tipe apa pun yang memiliki trait `Summary` akan memiliki method `summarize` yang didefinisikan dengan signature yang persis seperti ini.

Sebuah trait bisa memiliki beberapa method di body-nya: Signature method didaftarkan satu per baris, dan setiap baris diakhiri dengan titik koma.

### Mengimplementasikan Trait pada Sebuah Tipe

Sekarang setelah kita mendefinisikan signature yang diinginkan dari method-method trait `Summary`, kita bisa mengimplementasikannya pada tipe-tipe di agregator media kita. Listing 10-13 menunjukkan implementasi trait `Summary` pada struct `NewsArticle` yang menggunakan headline, penulis, dan lokasi untuk membuat return value dari `summarize`. Untuk struct `SocialPost`, kita mendefinisikan `summarize` sebagai username diikuti seluruh teks post, dengan asumsi konten post sudah dibatasi sampai 280 karakter.

<Listing number="10-13" file-name="src/lib.rs" caption="Mengimplementasikan trait `Summary` pada tipe `NewsArticle` dan `SocialPost`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-13/src/lib.rs:here}}
```

</Listing>

Mengimplementasikan trait pada sebuah tipe mirip dengan mengimplementasikan method biasa. Bedanya, setelah `impl`, kita menaruh nama trait yang ingin kita implementasikan, lalu menggunakan keyword `for`, lalu menentukan nama tipe yang ingin kita implementasikan trait-nya. Di dalam blok `impl`, kita menaruh signature method yang telah didefinisikan oleh definisi trait. Alih-alih menambahkan titik koma setelah setiap signature, kita menggunakan kurung kurawal dan mengisi body method dengan perilaku spesifik yang kita inginkan untuk method-method trait tersebut pada tipe tertentu.

Sekarang setelah library mengimplementasikan trait `Summary` pada `NewsArticle` dan `SocialPost`, pengguna crate bisa memanggil method-method trait pada instance `NewsArticle` dan `SocialPost` dengan cara yang sama seperti kita memanggil method biasa. Bedanya hanya pengguna harus membawa trait ke scope sekaligus tipe-tipenya. Berikut contoh bagaimana sebuah binary crate bisa menggunakan library crate `aggregator` kita:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-01-calling-trait-method/src/main.rs}}
```

Kode ini mencetak `1 new post: horse_ebooks: of course, as you probably already know, people`.

Crate lain yang bergantung pada crate `aggregator` juga bisa membawa trait `Summary` ke scope untuk mengimplementasikan `Summary` pada tipe mereka sendiri. Satu batasan yang perlu dicatat adalah kita hanya bisa mengimplementasikan sebuah trait pada sebuah tipe jika salah satu dari trait atau tipe tersebut, atau keduanya, bersifat lokal untuk crate kita. Sebagai contoh, kita bisa mengimplementasikan trait standard library seperti `Display` pada tipe kustom seperti `SocialPost` sebagai bagian dari fungsionalitas crate `aggregator` kita karena tipe `SocialPost` bersifat lokal untuk crate `aggregator` kita. Kita juga bisa mengimplementasikan `Summary` pada `Vec<T>` di crate `aggregator` kita karena trait `Summary` bersifat lokal untuk crate `aggregator` kita.

Tapi kita tidak bisa mengimplementasikan trait eksternal pada tipe eksternal. Sebagai contoh, kita tidak bisa mengimplementasikan trait `Display` pada `Vec<T>` di dalam crate `aggregator` kita, karena `Display` dan `Vec<T>` keduanya didefinisikan di standard library dan bukan lokal untuk crate `aggregator` kita. Batasan ini adalah bagian dari properti yang disebut _coherence_, dan lebih spesifiknya _orphan rule_, dinamai demikian karena tipe induknya tidak ada. Aturan ini memastikan kode orang lain tidak bisa merusak kode kita dan sebaliknya. Tanpa aturan ini, dua crate bisa mengimplementasikan trait yang sama untuk tipe yang sama, dan Rust tidak akan tahu implementasi mana yang harus digunakan.

<!-- Old headings. Do not remove or links may break. -->

<a id="default-implementations"></a>

### Menggunakan Implementasi Default

Kadang berguna untuk memiliki perilaku default untuk sebagian atau semua method dalam sebuah trait alih-alih mewajibkan implementasi untuk semua method pada setiap tipe. Lalu, saat kita mengimplementasikan trait pada tipe tertentu, kita bisa mempertahankan atau menimpa perilaku default setiap method.

Di Listing 10-14, kita menentukan string default untuk method `summarize` dari trait `Summary` alih-alih hanya mendefinisikan signature method-nya, seperti yang kita lakukan di Listing 10-12.

<Listing number="10-14" file-name="src/lib.rs" caption="Mendefinisikan trait `Summary` dengan implementasi default dari method `summarize`">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-14/src/lib.rs:here}}
```

</Listing>

Untuk menggunakan implementasi default guna merangkum instance `NewsArticle`, kita menentukan blok `impl` kosong dengan `impl Summary for NewsArticle {}`.

Meskipun kita tidak lagi mendefinisikan method `summarize` pada `NewsArticle` secara langsung, kita telah menyediakan implementasi default dan menyatakan bahwa `NewsArticle` mengimplementasikan trait `Summary`. Hasilnya, kita masih bisa memanggil method `summarize` pada instance `NewsArticle`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-02-calling-default-impl/src/main.rs:here}}
```

Kode ini mencetak `New article available! (Read more...)`.

Membuat implementasi default tidak mengharuskan kita mengubah apa pun pada implementasi `Summary` di `SocialPost` di Listing 10-13. Alasannya adalah sintaks untuk menimpa implementasi default sama dengan sintaks untuk mengimplementasikan method trait yang tidak memiliki implementasi default.

Implementasi default bisa memanggil method lain di trait yang sama, bahkan jika method lain itu tidak memiliki implementasi default. Dengan cara ini, sebuah trait bisa menyediakan banyak fungsionalitas berguna dan hanya mewajibkan implementor untuk menentukan sebagian kecilnya. Sebagai contoh, kita bisa mendefinisikan trait `Summary` agar memiliki method `summarize_author` yang implementasinya wajib, lalu mendefinisikan method `summarize` yang memiliki implementasi default yang memanggil method `summarize_author`:

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:here}}
```

Untuk menggunakan versi `Summary` ini, kita hanya perlu mendefinisikan `summarize_author` saat kita mengimplementasikan trait pada sebuah tipe:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/lib.rs:impl}}
```

Setelah kita mendefinisikan `summarize_author`, kita bisa memanggil `summarize` pada instance struct `SocialPost`, dan implementasi default dari `summarize` akan memanggil definisi `summarize_author` yang telah kita sediakan. Karena kita telah mengimplementasikan `summarize_author`, trait `Summary` telah memberi kita perilaku method `summarize` tanpa mengharuskan kita menulis kode tambahan. Berikut tampilannya:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-03-default-impl-calls-other-methods/src/main.rs:here}}
```

Kode ini mencetak `1 new post: (Read more from @horse_ebooks...)`.

Perhatikan bahwa tidak mungkin memanggil implementasi default dari implementasi yang menimpa method yang sama.

<!-- Old headings. Do not remove or links may break. -->

<a id="traits-as-parameters"></a>

### Menggunakan Trait sebagai Parameter

Sekarang setelah kamu tahu cara mendefinisikan dan mengimplementasikan trait, kita bisa mengeksplorasi cara menggunakan trait untuk mendefinisikan function yang menerima banyak tipe berbeda. Kita akan menggunakan trait `Summary` yang kita implementasikan pada tipe `NewsArticle` dan `SocialPost` di Listing 10-13 untuk mendefinisikan function `notify` yang memanggil method `summarize` pada parameter `item`-nya, yang bertipe tertentu yang mengimplementasikan trait `Summary`. Untuk melakukannya, kita menggunakan sintaks `impl Trait`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-04-traits-as-parameters/src/lib.rs:here}}
```

Alih-alih tipe konkret untuk parameter `item`, kita menentukan keyword `impl` dan nama trait. Parameter ini menerima tipe apa pun yang mengimplementasikan trait yang ditentukan. Di body `notify`, kita bisa memanggil method apa pun pada `item` yang berasal dari trait `Summary`, seperti `summarize`. Kita bisa memanggil `notify` dan memberikan instance `NewsArticle` atau `SocialPost` apa pun. Kode yang memanggil function dengan tipe lain, seperti `String` atau `i32`, tidak akan compile, karena tipe-tipe itu tidak mengimplementasikan `Summary`.

<!-- Old headings. Do not remove or links may break. -->

<a id="fixing-the-largest-function-with-trait-bounds"></a>

#### Sintaks Trait Bound

Sintaks `impl Trait` bekerja untuk kasus-kasus yang lugas tapi sebenarnya adalah syntax sugar untuk bentuk yang lebih panjang yang dikenal sebagai _trait bound_; tampilannya seperti ini:

```rust,ignore
pub fn notify<T: Summary>(item: &T) {
    println!("Breaking news! {}", item.summarize());
}
```

Bentuk yang lebih panjang ini setara dengan contoh di bagian sebelumnya tapi lebih verbose. Kita menaruh trait bound bersama deklarasi parameter generic type setelah titik dua dan di dalam kurung sudut.

Sintaks `impl Trait` nyaman dan membuat kode lebih ringkas dalam kasus-kasus sederhana, sementara sintaks trait bound yang lebih lengkap bisa mengekspresikan lebih banyak kompleksitas dalam kasus lain. Sebagai contoh, kita bisa memiliki dua parameter yang mengimplementasikan `Summary`. Melakukannya dengan sintaks `impl Trait` tampilannya seperti ini:

```rust,ignore
pub fn notify(item1: &impl Summary, item2: &impl Summary) {
```

Menggunakan `impl Trait` cocok jika kita ingin function ini mengizinkan `item1` dan `item2` memiliki tipe berbeda (selama kedua tipe mengimplementasikan `Summary`). Namun, jika kita ingin memaksa kedua parameter memiliki tipe yang sama, kita harus menggunakan trait bound, seperti ini:

```rust,ignore
pub fn notify<T: Summary>(item1: &T, item2: &T) {
```

Generic type `T` yang ditentukan sebagai tipe parameter `item1` dan `item2` membatasi function sedemikian rupa sehingga tipe konkret dari nilai yang diberikan sebagai argumen untuk `item1` dan `item2` harus sama.

<!-- Old headings. Do not remove or links may break. -->

<a id="specifying-multiple-trait-bounds-with-the--syntax"></a>

#### Beberapa Trait Bound dengan Sintaks `+`

Kita juga bisa menentukan lebih dari satu trait bound. Misalkan kita ingin `notify` menggunakan display formatting sekaligus `summarize` pada `item`: Kita tentukan dalam definisi `notify` bahwa `item` harus mengimplementasikan `Display` dan `Summary`. Kita bisa melakukannya menggunakan sintaks `+`:

```rust,ignore
pub fn notify(item: &(impl Summary + Display)) {
```

Sintaks `+` juga valid dengan trait bound pada generic type:

```rust,ignore
pub fn notify<T: Summary + Display>(item: &T) {
```

Dengan dua trait bound yang ditentukan, body `notify` bisa memanggil `summarize` dan menggunakan `{}` untuk memformat `item`.

#### Trait Bound yang Lebih Jelas dengan Klausa `where`

Menggunakan terlalu banyak trait bound ada kekurangannya. Setiap generic punya trait bound-nya sendiri, jadi function dengan beberapa parameter generic type bisa berisi banyak informasi trait bound di antara nama function dan daftar parameternya, membuat signature function sulit dibaca. Karena alasan ini, Rust punya sintaks alternatif untuk menentukan trait bound di dalam klausa `where` setelah signature function. Jadi, alih-alih menulis ini:

```rust,ignore
fn some_function<T: Display + Clone, U: Clone + Debug>(t: &T, u: &U) -> i32 {
```

kita bisa menggunakan klausa `where`, seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-07-where-clause/src/lib.rs:here}}
```

Signature function ini lebih tidak berantakan: Nama function, daftar parameter, dan return type berdekatan, mirip dengan function tanpa banyak trait bound.

### Mengembalikan Tipe yang Mengimplementasikan Trait

Kita juga bisa menggunakan sintaks `impl Trait` di posisi return untuk mengembalikan nilai dari suatu tipe yang mengimplementasikan sebuah trait, seperti yang ditunjukkan di sini:

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-05-returning-impl-trait/src/lib.rs:here}}
```

Dengan menggunakan `impl Summary` untuk return type, kita menentukan bahwa function `returns_summarizable` mengembalikan suatu tipe yang mengimplementasikan trait `Summary` tanpa menyebutkan tipe konkretnya. Dalam kasus ini, `returns_summarizable` mengembalikan `SocialPost`, tapi kode yang memanggil function ini tidak perlu mengetahuinya.

Kemampuan untuk menentukan return type hanya berdasarkan trait yang diimplementasikannya sangat berguna dalam konteks closure dan iterator, yang kita bahas di Bab 13. Closure dan iterator membuat tipe yang hanya diketahui compiler atau tipe yang sangat panjang untuk ditentukan. Sintaks `impl Trait` memungkinkanmu menentukan secara ringkas bahwa sebuah function mengembalikan suatu tipe yang mengimplementasikan trait `Iterator` tanpa perlu menuliskan tipe yang sangat panjang.

Namun, kamu hanya bisa menggunakan `impl Trait` jika kamu mengembalikan satu tipe. Sebagai contoh, kode ini yang mengembalikan `NewsArticle` atau `SocialPost` dengan return type yang ditentukan sebagai `impl Summary` tidak akan bekerja:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-06-impl-trait-returns-one-type/src/lib.rs:here}}
```

Mengembalikan `NewsArticle` atau `SocialPost` tidak diizinkan karena batasan seputar bagaimana sintaks `impl Trait` diimplementasikan di compiler. Kita akan membahas cara menulis function dengan perilaku ini di bagian [“Using Trait Objects to Abstract over Shared Behavior”][trait-objects]<!-- ignore --> di Bab 18.

### Menggunakan Trait Bound untuk Mengimplementasikan Method Secara Kondisional

Dengan menggunakan trait bound pada blok `impl` yang menggunakan parameter generic type, kita bisa mengimplementasikan method secara kondisional untuk tipe-tipe yang mengimplementasikan trait yang ditentukan. Sebagai contoh, tipe `Pair<T>` di Listing 10-15 selalu mengimplementasikan function `new` untuk mengembalikan instance baru dari `Pair<T>` (ingat dari bagian [“Method Syntax”][methods]<!-- ignore --> di Bab 5 bahwa `Self` adalah type alias untuk tipe dari blok `impl`, yang dalam kasus ini adalah `Pair<T>`). Tapi di blok `impl` berikutnya, `Pair<T>` hanya mengimplementasikan method `cmp_display` jika tipe dalamnya `T` mengimplementasikan trait `PartialOrd` yang memungkinkan perbandingan _dan_ trait `Display` yang memungkinkan pencetakan.

<Listing number="10-15" file-name="src/lib.rs" caption="Mengimplementasikan method secara kondisional pada generic type tergantung pada trait bound">

```rust,noplayground
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-15/src/lib.rs}}
```

</Listing>

Kita juga bisa mengimplementasikan sebuah trait secara kondisional untuk tipe apa pun yang mengimplementasikan trait lain. Implementasi sebuah trait pada tipe apa pun yang memenuhi trait bound disebut _blanket implementations_ dan digunakan secara luas di Rust standard library. Sebagai contoh, standard library mengimplementasikan trait `ToString` pada tipe apa pun yang mengimplementasikan trait `Display`. Blok `impl` di standard library tampilannya mirip dengan kode ini:

```rust,ignore
impl<T: Display> ToString for T {
    // --snip--
}
```

Karena standard library memiliki blanket implementation ini, kita bisa memanggil method `to_string` yang didefinisikan oleh trait `ToString` pada tipe apa pun yang mengimplementasikan trait `Display`. Sebagai contoh, kita bisa mengubah integer menjadi nilai `String` yang sesuai seperti ini karena integer mengimplementasikan `Display`:

```rust
let s = 3.to_string();
```

Blanket implementation muncul di dokumentasi trait di bagian “Implementors”.

Trait dan trait bound memungkinkan kita menulis kode yang menggunakan parameter generic type untuk mengurangi duplikasi tapi juga memberi tahu compiler bahwa kita ingin generic type memiliki perilaku tertentu. Compiler kemudian bisa menggunakan informasi trait bound untuk memeriksa bahwa semua tipe konkret yang digunakan dengan kode kita menyediakan perilaku yang benar. Di bahasa yang bertipe dinamis, kita akan mendapat error saat runtime jika kita memanggil method pada tipe yang tidak mendefinisikan method tersebut. Tapi Rust memindahkan error-error ini ke compile time sehingga kita dipaksa memperbaiki masalahnya bahkan sebelum kode kita bisa berjalan. Selain itu, kita tidak perlu menulis kode yang memeriksa perilaku saat runtime, karena kita sudah memeriksanya saat compile time. Melakukan hal ini meningkatkan performa tanpa harus mengorbankan fleksibilitas generic.

[trait-objects]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[methods]: ch05-03-method-syntax.html#method-syntax
