## Mendefinisikan dan Membuat Instance Struct

Struct mirip dengan tuple, yang dibahas di bagian [“The Tuple Type”][tuples]<!--
ignore -->, karena keduanya menyimpan beberapa nilai yang saling terkait. Seperti tuple, bagian-bagian dari struct bisa memiliki tipe yang berbeda. Berbeda dengan tuple, di dalam struct kamu memberi nama setiap bagian data sehingga jelas apa arti nilai-nilainya. Menambahkan nama-nama ini berarti struct lebih fleksibel daripada tuple: kamu tidak perlu bergantung pada urutan data untuk menentukan atau mengakses nilai dari sebuah instance.

Untuk mendefinisikan struct, kita menuliskan keyword `struct` dan memberi nama seluruh struct. Nama struct sebaiknya menggambarkan makna dari bagian-bagian data yang dikelompokkan bersama. Lalu, di dalam kurung kurawal, kita mendefinisikan nama dan tipe dari bagian-bagian data, yang kita sebut _fields_. Sebagai contoh, Listing 5-1 menunjukkan sebuah struct yang menyimpan informasi tentang akun pengguna.

<Listing number="5-1" file-name="src/main.rs" caption="Definisi struct `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-01/src/main.rs:here}}
```

</Listing>

Untuk menggunakan struct setelah kita mendefinisikannya, kita membuat sebuah _instance_ dari struct tersebut dengan menentukan nilai konkret untuk setiap field-nya. Kita membuat instance dengan menuliskan nama struct lalu menambahkan kurung kurawal yang berisi pasangan _`key: value`_, di mana key adalah nama field dan value adalah data yang ingin kita simpan di field tersebut. Kita tidak harus menentukan field dalam urutan yang sama seperti saat kita mendeklarasikannya di struct. Dengan kata lain, definisi struct itu seperti template umum untuk tipe tersebut, dan instance mengisi template itu dengan data tertentu untuk membuat nilai dari tipe tersebut. Sebagai contoh, kita bisa mendeklarasikan pengguna tertentu seperti yang ditunjukkan di Listing 5-2.

<Listing number="5-2" file-name="src/main.rs" caption="Membuat instance dari struct `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-02/src/main.rs:here}}
```

</Listing>

Untuk mengambil nilai tertentu dari sebuah struct, kita menggunakan dot notation. Sebagai contoh, untuk mengakses alamat email pengguna ini, kita menggunakan `user1.email`. Jika instance-nya mutable, kita bisa mengubah sebuah nilai dengan menggunakan dot notation dan memberikan nilai ke field tertentu. Listing 5-3 menunjukkan cara mengubah nilai di field `email` dari instance `User` yang mutable.

<Listing number="5-3" file-name="src/main.rs" caption="Mengubah nilai di field `email` dari instance `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-03/src/main.rs:here}}
```

</Listing>

Perhatikan bahwa seluruh instance harus mutable; Rust tidak mengizinkan kita menandai hanya field tertentu saja sebagai mutable. Seperti ekspresi lainnya, kita bisa membuat instance baru dari struct sebagai ekspresi terakhir di body function untuk secara implisit mengembalikan instance baru tersebut.

Listing 5-4 menunjukkan function `build_user` yang mengembalikan instance `User` dengan email dan username yang diberikan. Field `active` mendapat nilai `true`, dan `sign_in_count` mendapat nilai `1`.

<Listing number="5-4" file-name="src/main.rs" caption="Function `build_user` yang menerima email dan username lalu mengembalikan instance `User`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-04/src/main.rs:here}}
```

</Listing>

Masuk akal untuk memberi nama parameter function sama dengan nama field struct, tapi harus mengulang nama field `email` dan `username` beserta variabelnya agak melelahkan. Kalau struct-nya punya lebih banyak field, mengulang setiap nama akan semakin menjengkelkan. Untungnya, ada singkatan yang praktis!

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-field-init-shorthand-when-variables-and-fields-have-the-same-name"></a>

### Menggunakan Field Init Shorthand

Karena nama parameter dan nama field struct persis sama di Listing 5-4, kita bisa menggunakan sintaks _field init shorthand_ untuk menulis ulang `build_user` supaya berperilaku persis sama tapi tanpa pengulangan `username` dan `email`, seperti yang ditunjukkan di Listing 5-5.

<Listing number="5-5" file-name="src/main.rs" caption="Function `build_user` yang menggunakan field init shorthand karena parameter `username` dan `email` memiliki nama yang sama dengan field struct">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-05/src/main.rs:here}}
```

</Listing>

Di sini, kita membuat instance baru dari struct `User`, yang memiliki field bernama `email`. Kita ingin mengisi nilai field `email` dengan nilai dari parameter `email` di function `build_user`. Karena field `email` dan parameter `email` memiliki nama yang sama, kita cukup menulis `email` daripada `email: email`.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-instances-from-other-instances-with-struct-update-syntax"></a>

### Membuat Instance dengan Struct Update Syntax

Sering kali berguna untuk membuat instance baru dari sebuah struct yang mencakup sebagian besar nilai dari instance lain dengan tipe yang sama, tapi mengubah beberapa di antaranya. Kamu bisa melakukannya menggunakan struct update syntax.

Pertama, di Listing 5-6 kita menunjukkan cara membuat instance `User` baru di `user2` dengan cara biasa, tanpa update syntax. Kita mengisi nilai baru untuk `email` tapi selain itu menggunakan nilai yang sama dari `user1` yang kita buat di Listing 5-2.

<Listing number="5-6" file-name="src/main.rs" caption="Membuat instance `User` baru menggunakan semua nilai dari `user1` kecuali satu">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-06/src/main.rs:here}}
```

</Listing>

Dengan struct update syntax, kita bisa mencapai efek yang sama dengan lebih sedikit kode, seperti yang ditunjukkan di Listing 5-7. Sintaks `..` menentukan bahwa field-field yang tersisa yang tidak diisi secara eksplisit harus memiliki nilai yang sama dengan field di instance yang diberikan.

<Listing number="5-7" file-name="src/main.rs" caption="Menggunakan struct update syntax untuk mengisi nilai `email` baru bagi instance `User` tapi menggunakan sisa nilai dari `user1`">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/listing-05-07/src/main.rs:here}}
```

</Listing>

Kode di Listing 5-7 juga membuat instance di `user2` yang memiliki nilai berbeda untuk `email` tapi memiliki nilai yang sama untuk field `username`, `active`, dan `sign_in_count` dari `user1`. `..user1` harus berada di akhir untuk menentukan bahwa field-field yang tersisa harus mengambil nilainya dari field yang sesuai di `user1`, tapi kita bisa memilih untuk menentukan nilai untuk sebanyak apa pun field yang kita mau dalam urutan apa pun, terlepas dari urutan field di definisi struct.

Perhatikan bahwa struct update syntax menggunakan `=` seperti assignment; ini karena ia memindahkan data, seperti yang kita lihat di bagian [“Variables and Data Interacting with Move”][move]<!-- ignore -->. Di contoh ini, kita tidak bisa lagi menggunakan `user1` setelah membuat `user2` karena `String` di field `username` milik `user1` telah dipindahkan ke `user2`. Kalau kita memberikan nilai `String` baru untuk `user2` pada `email` dan `username`, sehingga hanya menggunakan nilai `active` dan `sign_in_count` dari `user1`, maka `user1` masih tetap valid setelah membuat `user2`. Baik `active` maupun `sign_in_count` adalah tipe yang mengimplementasikan trait `Copy`, jadi perilaku yang kita bahas di bagian [“Stack-Only Data: Copy”][copy]<!-- ignore --> akan berlaku. Kita juga masih bisa menggunakan `user1.email` di contoh ini, karena nilainya tidak dipindahkan keluar dari `user1`.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-tuple-structs-without-named-fields-to-create-different-types"></a>

### Membuat Tipe Berbeda dengan Tuple Struct

Rust juga mendukung struct yang terlihat mirip dengan tuple, yang disebut _tuple structs_. Tuple struct memiliki makna tambahan yang diberikan oleh nama struct tapi tidak memiliki nama yang terkait dengan field-nya; sebaliknya, mereka hanya memiliki tipe dari field-nya. Tuple struct berguna ketika kamu ingin memberi nama pada keseluruhan tuple dan membuat tuple tersebut menjadi tipe yang berbeda dari tuple lain, dan ketika memberi nama setiap field seperti di struct biasa akan terlalu bertele-tele atau redundan.

Untuk mendefinisikan tuple struct, mulai dengan keyword `struct` dan nama struct diikuti dengan tipe-tipe di dalam tuple. Sebagai contoh, di sini kita mendefinisikan dan menggunakan dua tuple struct bernama `Color` dan `Point`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-01-tuple-structs/src/main.rs}}
```

</Listing>

Perhatikan bahwa nilai `black` dan `origin` adalah tipe yang berbeda karena mereka adalah instance dari tuple struct yang berbeda. Setiap struct yang kamu definisikan adalah tipenya sendiri, meskipun field di dalam struct tersebut mungkin memiliki tipe yang sama. Sebagai contoh, sebuah function yang menerima parameter bertipe `Color` tidak bisa menerima `Point` sebagai argumen, meskipun kedua tipe tersebut terdiri dari tiga nilai `i32`. Selain itu, instance tuple struct mirip dengan tuple karena kamu bisa mendestrukturisasinya menjadi bagian-bagian individualnya, dan kamu bisa menggunakan `.` diikuti dengan index untuk mengakses nilai individual. Berbeda dengan tuple, tuple struct mengharuskan kamu menyebutkan tipe dari struct tersebut saat kamu mendestrukturisasinya. Sebagai contoh, kita akan menulis `let Point(x, y, z) = origin;` untuk mendestrukturisasi nilai-nilai di point `origin` menjadi variabel bernama `x`, `y`, dan `z`.

<!-- Old headings. Do not remove or links may break. -->

<a id="unit-like-structs-without-any-fields"></a>

### Mendefinisikan Unit-Like Struct

Kamu juga bisa mendefinisikan struct yang tidak memiliki field sama sekali! Ini disebut _unit-like structs_ karena perilakunya mirip dengan `()`, unit type yang kita sebutkan di bagian [“The Tuple Type”][tuples]<!-- ignore -->. Unit-like struct bisa berguna ketika kamu perlu mengimplementasikan trait pada suatu tipe tapi tidak memiliki data yang ingin kamu simpan di tipe itu sendiri. Kita akan membahas trait di Bab 10. Berikut contoh mendeklarasikan dan membuat instance dari unit struct bernama `AlwaysEqual`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch05-using-structs-to-structure-related-data/no-listing-04-unit-like-structs/src/main.rs}}
```

</Listing>

Untuk mendefinisikan `AlwaysEqual`, kita menggunakan keyword `struct`, nama yang kita inginkan, lalu titik koma. Tidak perlu kurung kurawal atau tanda kurung! Lalu, kita bisa mendapatkan instance dari `AlwaysEqual` di variabel `subject` dengan cara serupa: menggunakan nama yang kita definisikan, tanpa kurung kurawal atau tanda kurung. Bayangkan nanti kita akan mengimplementasikan perilaku untuk tipe ini sehingga setiap instance dari `AlwaysEqual` selalu sama dengan setiap instance dari tipe lain mana pun, mungkin untuk mendapatkan hasil yang diketahui untuk keperluan testing. Kita tidak akan membutuhkan data apa pun untuk mengimplementasikan perilaku itu! Kamu akan melihat di Bab 10 cara mendefinisikan trait dan mengimplementasikannya pada tipe apa pun, termasuk unit-like struct.

> ### Ownership of Struct Data
>
> Di definisi struct `User` pada Listing 5-1, kita menggunakan tipe `String` yang dimiliki (owned) daripada tipe string slice `&str`. Ini adalah pilihan yang disengaja karena kita ingin setiap instance dari struct ini memiliki semua datanya sendiri dan agar data tersebut valid selama seluruh struct valid.
>
> Struct juga bisa menyimpan reference ke data yang dimiliki oleh sesuatu yang lain, tapi untuk melakukannya memerlukan penggunaan _lifetimes_, fitur Rust yang akan kita bahas di Bab 10. Lifetime memastikan bahwa data yang direferensikan oleh sebuah struct valid selama struct tersebut ada. Katakanlah kamu mencoba menyimpan reference di dalam struct tanpa menentukan lifetime, seperti berikut di *src/main.rs*; ini tidak akan berhasil:
>
> <Listing file-name="src/main.rs">
>
> <!-- CAN'T EXTRACT SEE https://github.com/rust-lang/mdBook/issues/1127 -->
>
> ```rust,ignore,does_not_compile
> struct User {
>     active: bool,
>     username: &str,
>     email: &str,
>     sign_in_count: u64,
> }
>
> fn main() {
>     let user1 = User {
>         active: true,
>         username: "someusername123",
>         email: "someone@example.com",
>         sign_in_count: 1,
>     };
> }
> ```
>
> </Listing>
>
> Compiler akan mengeluh bahwa ia membutuhkan lifetime specifier:
>
> ```console
> $ cargo run
>    Compiling structs v0.1.0 (file:///projects/structs)
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:3:15
>   |
> 3 |     username: &str,
>   |               ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 ~     username: &'a str,
>   |
>
> error[E0106]: missing lifetime specifier
>  --> src/main.rs:4:12
>   |
> 4 |     email: &str,
>   |            ^ expected named lifetime parameter
>   |
> help: consider introducing a named lifetime parameter
>   |
> 1 ~ struct User<'a> {
> 2 |     active: bool,
> 3 |     username: &str,
> 4 ~     email: &'a str,
>   |
>
> For more information about this error, try `rustc --explain E0106`.
> error: could not compile `structs` (bin "structs") due to 2 previous errors
> ```
>
> Di Bab 10, kita akan membahas cara memperbaiki error ini sehingga kamu bisa menyimpan reference di dalam struct, tapi untuk sekarang, kita akan memperbaiki error seperti ini menggunakan tipe yang dimiliki (owned) seperti `String` daripada reference seperti `&str`.

<!-- manual-regeneration
for the error above
after running update-rustc.sh:
pbcopy < listings/ch05-using-structs-to-structure-related-data/no-listing-02-reference-in-struct/output.txt
paste above
add `> ` before every line -->

[tuples]: ch03-02-data-types.html#the-tuple-type
[move]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-move
[copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
