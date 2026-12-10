## Method

Method mirip dengan function: Kita mendeklarasikannya dengan keyword `fn` dan sebuah nama, mereka bisa punya parameter dan return value, dan mereka berisi kode yang dijalankan saat method tersebut dipanggil dari tempat lain. Berbeda dengan function, method didefinisikan dalam konteks sebuah struct (atau enum atau trait object, yang kita bahas di [Bab 6][enums]<!-- ignore --> dan [Bab 18][trait-objects]<!-- ignore -->), dan parameter pertamanya selalu `self`, yang merepresentasikan instance struct tempat method tersebut dipanggil.

<!-- Old headings. Do not remove or links may break. -->

<a id="defining-methods"></a>

### Sintaks Method

Mari kita ubah function `area` yang punya parameter berupa instance `Rectangle` menjadi method `area` yang didefinisikan pada struct `Rectangle`, seperti yang ditunjukkan di Listing 5-13.

<Listing number="5-13" file-name="src/main.rs" caption="Mendefinisikan method `area` pada struct `Rectangle`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-13/src/main.rs}}
```

</Listing>

Untuk mendefinisikan function dalam konteks `Rectangle`, kita mulai sebuah blok `impl` (implementation) untuk `Rectangle`. Semua yang ada di dalam blok `impl` ini akan diasosiasikan dengan tipe `Rectangle`. Lalu, kita pindahkan function `area` ke dalam kurung kurawal `impl` dan ubah parameter pertama (dan dalam kasus ini, satu-satunya) menjadi `self` di signature dan di seluruh body. Di `main`, tempat kita memanggil function `area` dan mengoper `rect1` sebagai argumen, kita bisa menggunakan _method syntax_ untuk memanggil method `area` pada instance `Rectangle` kita. Method syntax ditulis setelah instance: Kita tambahkan titik diikuti nama method, tanda kurung, dan argumen apa pun.

Di signature untuk `area`, kita menggunakan `&self` alih-alih `rectangle: &Rectangle`. `&self` sebenarnya singkatan dari `self: &Self`. Di dalam blok `impl`, tipe `Self` adalah alias untuk tipe yang menjadi tujuan blok `impl` tersebut. Method harus punya parameter bernama `self` dengan tipe `Self` sebagai parameter pertamanya, jadi Rust membolehkan kamu menyingkatnya dengan hanya menulis nama `self` di posisi parameter pertama. Perhatikan bahwa kita tetap perlu menggunakan `&` di depan singkatan `self` untuk menandakan bahwa method ini meminjam (borrow) instance `Self`, sama seperti yang kita lakukan di `rectangle: &Rectangle`. Method bisa mengambil ownership `self`, meminjam `self` secara immutable seperti yang kita lakukan di sini, atau meminjam `self` secara mutable, sama seperti parameter lainnya.

Kita memilih `&self` di sini dengan alasan yang sama seperti kita menggunakan `&Rectangle` di versi function: Kita tidak ingin mengambil ownership, dan kita hanya ingin membaca data di struct, bukan menulisnya. Kalau kita ingin mengubah instance tempat method dipanggil sebagai bagian dari apa yang dilakukan method tersebut, kita akan menggunakan `&mut self` sebagai parameter pertama. Method yang mengambil ownership instance dengan hanya menggunakan `self` sebagai parameter pertama jarang dipakai; teknik ini biasanya digunakan ketika method mengubah `self` menjadi sesuatu yang lain dan kamu ingin mencegah pemanggil menggunakan instance asli setelah transformasi.

Alasan utama menggunakan method alih-alih function, selain menyediakan method syntax dan tidak perlu mengulang tipe `self` di setiap signature method, adalah untuk organisasi. Kita menaruh semua hal yang bisa kita lakukan dengan instance sebuah tipe dalam satu blok `impl` alih-alih membuat pengguna kode kita nanti harus mencari kemampuan `Rectangle` di berbagai tempat di library yang kita sediakan.

Perhatikan bahwa kita bisa memilih memberi nama method yang sama dengan salah satu field struct. Sebagai contoh, kita bisa mendefinisikan method pada `Rectangle` yang juga bernama `width`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-06-method-field-interaction/src/main.rs:here}}
```

</Listing>

Di sini, kita memilih membuat method `width` mengembalikan `true` jika nilai di field `width` instance lebih besar dari `0` dan `false` jika nilainya `0`: Kita bisa menggunakan field di dalam method dengan nama yang sama untuk tujuan apa pun. Di `main`, ketika kita menulis `rect1.width` diikuti tanda kurung, Rust tahu kita bermaksud method `width`. Ketika kita tidak menggunakan tanda kurung, Rust tahu kita bermaksud field `width`.

Sering, tapi tidak selalu, ketika kita memberi nama method yang sama dengan field, kita ingin method tersebut hanya mengembalikan nilai di field itu dan tidak melakukan hal lain. Method seperti ini disebut _getter_, dan Rust tidak mengimplementasikannya secara otomatis untuk field struct seperti yang dilakukan beberapa bahasa lain. Getter berguna karena kamu bisa membuat field menjadi private tapi method menjadi public dan dengan demikian memungkinkan akses read-only ke field tersebut sebagai bagian dari public API tipe tersebut. Kita akan membahas apa itu public dan private serta cara menandai field atau method sebagai public atau private di [Bab 7][public]<!-- ignore -->.

> ### Di Mana Operator `->`?
>
> Di C dan C++, dua operator berbeda digunakan untuk memanggil method: Kamu menggunakan `.` jika memanggil method pada objek secara langsung dan `->` jika memanggil method pada pointer ke objek dan perlu melakukan dereference pointer terlebih dahulu. Dengan kata lain, jika `object` adalah pointer, `object->something()` mirip dengan `(*object).something()`.
>
> Rust tidak punya padanan untuk operator `->`; sebagai gantinya, Rust punya fitur yang disebut _automatic referencing and dereferencing_. Memanggil method adalah salah satu dari sedikit tempat di Rust dengan perilaku ini.
>
> Begini cara kerjanya: Ketika kamu memanggil method dengan `object.something()`, Rust secara otomatis menambahkan `&`, `&mut`, atau `*` sehingga `object` cocok dengan signature method tersebut. Dengan kata lain, berikut ini sama:
>
> <!-- CAN'T EXTRACT SEE BUG https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust
> # #[derive(Debug,Copy,Clone)]
> # struct Point {
> #     x: f64,
> #     y: f64,
> # }
> #
> # impl Point {
> #    fn distance(&self, other: &Point) -> f64 {
> #        let x_squared = f64::powi(other.x - self.x, 2);
> #        let y_squared = f64::powi(other.y - self.y, 2);
> #
> #        f64::sqrt(x_squared + y_squared)
> #    }
> # }
> # let p1 = Point { x: 0.0, y: 0.0 };
> # let p2 = Point { x: 5.0, y: 6.5 };
> p1.distance(&p2);
> (&p1).distance(&p2);
> ```
>
> Yang pertama terlihat jauh lebih bersih. Perilaku automatic referencing ini bekerja karena method punya receiver yang jelas—tipe dari `self`. Dengan mengetahui receiver dan nama method, Rust bisa menentukan secara pasti apakah method tersebut membaca (`&self`), memutasi (`&mut self`), atau mengonsumsi (`self`). Fakta bahwa Rust membuat borrowing menjadi implisit untuk receiver method adalah bagian besar dari membuat ownership menjadi ergonomis dalam praktik.

### Method dengan Lebih Banyak Parameter

Mari kita berlatih menggunakan method dengan mengimplementasikan method kedua pada struct `Rectangle`. Kali ini kita ingin sebuah instance `Rectangle` menerima instance `Rectangle` lain dan mengembalikan `true` jika `Rectangle` kedua bisa muat sepenuhnya di dalam `self` (yaitu `Rectangle` pertama); jika tidak, ia harus mengembalikan `false`. Artinya, setelah kita mendefinisikan method `can_hold`, kita ingin bisa menulis program yang ditunjukkan di Listing 5-14.

<Listing number="5-14" file-name="src/main.rs" caption="Menggunakan method `can_hold` yang belum ditulis">

```rust,ignore
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-14/src/main.rs}}
```

</Listing>

Output yang diharapkan akan terlihat seperti berikut karena kedua dimensi `rect2` lebih kecil dari dimensi `rect1`, tapi `rect3` lebih lebar dari `rect1`:

```text
Can rect1 hold rect2? true
Can rect1 hold rect3? false
```

Kita tahu kita ingin mendefinisikan sebuah method, jadi method tersebut akan berada di dalam blok `impl Rectangle`. Nama method-nya adalah `can_hold`, dan ia akan menerima immutable borrow dari `Rectangle` lain sebagai parameter. Kita bisa tahu tipe parameternya dengan melihat kode yang memanggil method tersebut: `rect1.can_hold(&rect2)` mengoper `&rect2`, yang merupakan immutable borrow ke `rect2`, sebuah instance `Rectangle`. Ini masuk akal karena kita hanya perlu membaca `rect2` (bukan menulis, yang berarti kita perlu mutable borrow), dan kita ingin `main` tetap memegang ownership `rect2` supaya kita bisa menggunakannya lagi setelah memanggil method `can_hold`. Return value dari `can_hold` adalah Boolean, dan implementasinya akan memeriksa apakah width dan height `self` lebih besar dari width dan height `Rectangle` lainnya. Mari kita tambahkan method `can_hold` baru ke blok `impl` dari Listing 5-13, seperti yang ditunjukkan di Listing 5-15.

<Listing number="5-15" file-name="src/main.rs" caption="Mengimplementasikan method `can_hold` pada `Rectangle` yang menerima instance `Rectangle` lain sebagai parameter">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-15/src/main.rs:here}}
```

</Listing>

Ketika kita menjalankan kode ini dengan function `main` di Listing 5-14, kita akan mendapatkan output yang kita inginkan. Method bisa menerima beberapa parameter yang kita tambahkan ke signature setelah parameter `self`, dan parameter-parameter tersebut bekerja sama seperti parameter di function.

### Associated Function

Semua function yang didefinisikan di dalam blok `impl` disebut _associated function_ karena mereka diasosiasikan dengan tipe yang namanya tertulis setelah `impl`. Kita bisa mendefinisikan associated function yang tidak punya `self` sebagai parameter pertama (dan karenanya bukan method) karena mereka tidak memerlukan instance dari tipe tersebut untuk bekerja. Kita sudah menggunakan satu function seperti ini: function `String::from` yang didefinisikan pada tipe `String`.

Associated function yang bukan method sering digunakan untuk constructor yang akan mengembalikan instance baru dari struct. Ini sering disebut `new`, tapi `new` bukan nama khusus dan tidak built-in ke dalam bahasa. Sebagai contoh, kita bisa memilih menyediakan associated function bernama `square` yang punya satu parameter dimensi dan menggunakannya sebagai width sekaligus height, sehingga lebih mudah membuat `Rectangle` persegi daripada harus menentukan nilai yang sama dua kali:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-03-associated-functions/src/main.rs:here}}
```

Keyword `Self` di return type dan di body function adalah alias untuk tipe yang muncul setelah keyword `impl`, yang dalam kasus ini adalah `Rectangle`.

Untuk memanggil associated function ini, kita menggunakan sintaks `::` dengan nama struct; `let sq = Rectangle::square(3);` adalah contohnya. Function ini di-namespace oleh struct: Sintaks `::` digunakan untuk associated function maupun namespace yang dibuat oleh module. Kita akan membahas module di [Bab 7][modules]<!-- ignore -->.

### Beberapa Blok `impl`

Setiap struct boleh punya beberapa blok `impl`. Sebagai contoh, Listing 5-15 setara dengan kode yang ditunjukkan di Listing 5-16, yang menaruh setiap method di blok `impl`-nya sendiri.

<Listing number="5-16" caption="Menulis ulang Listing 5-15 menggunakan beberapa blok `impl`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-16/src/main.rs:here}}
```

</Listing>

Tidak ada alasan untuk memisahkan method-method ini ke beberapa blok `impl` di sini, tapi ini sintaks yang valid. Kita akan melihat kasus di mana beberapa blok `impl` berguna di Bab 10, tempat kita membahas generic type dan trait.

## Ringkasan

Struct memungkinkan kamu membuat tipe kustom yang bermakna untuk domainmu. Dengan menggunakan struct, kamu bisa menjaga potongan-potongan data yang saling terkait tetap terhubung satu sama lain dan memberi nama setiap bagian agar kodemu jelas. Di dalam blok `impl`, kamu bisa mendefinisikan function yang terkait dengan tipemu, dan method adalah sejenis associated function yang memungkinkan kamu menentukan perilaku yang dimiliki oleh instance struct-mu.

Tapi struct bukan satu-satunya cara untuk membuat tipe kustom: mari kita beralih ke fitur enum milik Rust untuk menambah alat lain ke kotak peralatanmu.

[enums]: ch06-00-enums.html
[trait-objects]: ch18-02-trait-objects.md
[public]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html#exposing-paths-with-the-pub-keyword
[modules]: ch07-02-defining-modules-to-control-scope-and-privacy.html
