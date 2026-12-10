## Macro

Kita sudah menggunakan macro seperti `println!` di sepanjang buku ini, tapi kita belum sepenuhnya menjelajahi apa itu macro dan bagaimana cara kerjanya. Istilah _macro_ merujuk pada sekelompok fitur di Rust—declarative macro dengan `macro_rules!` dan tiga jenis procedural macro:

- Custom `#[derive]` macro yang menentukan kode yang ditambahkan dengan atribut `derive` yang dipakai pada struct dan enum
- Attribute-like macro yang mendefinisikan atribut kustom yang bisa dipakai pada item apa pun
- Function-like macro yang terlihat seperti pemanggilan function tapi beroperasi pada token yang ditentukan sebagai argumennya

Kita akan membahas masing-masing secara bergantian, tapi pertama-tama, mari kita lihat kenapa kita bahkan butuh macro padahal kita sudah punya function.

### Perbedaan Antara Macro dan Function

Pada dasarnya, macro adalah cara menulis kode yang menulis kode lain, yang dikenal sebagai _metaprogramming_. Di Lampiran C, kita membahas atribut `derive`, yang menghasilkan implementasi berbagai trait untukmu. Kita juga sudah menggunakan macro `println!` dan `vec!` di sepanjang buku ini. Semua macro ini _expand_ (memuai) untuk menghasilkan lebih banyak kode daripada kode yang kamu tulis secara manual.

Metaprogramming berguna untuk mengurangi jumlah kode yang harus kamu tulis dan pelihara, yang juga merupakan salah satu peran function. Namun, macro punya beberapa kekuatan tambahan yang tidak dimiliki function.

Signature function harus mendeklarasikan jumlah dan tipe parameter yang dimiliki function tersebut. Sebaliknya, macro bisa menerima jumlah parameter yang bervariasi: Kita bisa memanggil `println!("hello")` dengan satu argumen atau `println!("hello {}", name)` dengan dua argumen. Selain itu, macro di-expand sebelum compiler menginterpretasikan makna kode, jadi macro bisa, misalnya, mengimplementasikan trait pada tipe tertentu. Function tidak bisa, karena function dipanggil saat runtime dan trait perlu diimplementasikan saat compile time.

Kekurangan mengimplementasikan macro alih-alih function adalah definisi macro lebih kompleks daripada definisi function karena kamu menulis kode Rust yang menulis kode Rust. Karena indireksi ini, definisi macro umumnya lebih sulit dibaca, dipahami, dan dipelihara daripada definisi function.

Perbedaan penting lain antara macro dan function adalah kamu harus mendefinisikan macro atau membawanya ke scope _sebelum_ kamu memanggilnya dalam sebuah file, berbeda dengan function yang bisa kamu definisikan di mana saja dan panggil di mana saja.

<!-- Old headings. Do not remove or links may break. -->

<a id="declarative-macros-with-macro_rules-for-general-metaprogramming"></a>

### Declarative Macro untuk Metaprogramming Umum

Bentuk macro yang paling banyak digunakan di Rust adalah _declarative macro_. Ini juga kadang disebut sebagai "macro by example," "macro `macro_rules!`," atau sekadar "macro" biasa. Pada intinya, declarative macro memungkinkan kamu menulis sesuatu yang mirip dengan ekspresi `match` di Rust. Seperti yang dibahas di Bab 6, ekspresi `match` adalah struktur kontrol yang mengambil sebuah ekspresi, membandingkan nilai hasil ekspresi tersebut dengan pattern, lalu menjalankan kode yang terkait dengan pattern yang cocok. Macro juga membandingkan sebuah nilai dengan pattern yang terkait dengan kode tertentu: Dalam situasi ini, nilainya adalah source code Rust literal yang diteruskan ke macro; pattern-nya dibandingkan dengan struktur source code tersebut; dan kode yang terkait dengan setiap pattern, ketika cocok, menggantikan kode yang diteruskan ke macro. Semua ini terjadi selama kompilasi.

Untuk mendefinisikan macro, kamu menggunakan konstruk `macro_rules!`. Mari kita jelajahi cara menggunakan `macro_rules!` dengan melihat bagaimana macro `vec!` didefinisikan. Bab 8 membahas bagaimana kita bisa menggunakan macro `vec!` untuk membuat vector baru dengan nilai-nilai tertentu. Sebagai contoh, macro berikut membuat vector baru yang berisi tiga integer:

```rust
let v: Vec<u32> = vec![1, 2, 3];
```

Kita juga bisa menggunakan macro `vec!` untuk membuat vector berisi dua integer atau vector berisi lima string slice. Kita tidak akan bisa menggunakan function untuk melakukan hal yang sama karena kita tidak akan tahu jumlah atau tipe nilainya di awal.

Listing 20-35 menunjukkan definisi yang sedikit disederhanakan dari macro `vec!`.

<Listing number="20-35" file-name="src/lib.rs" caption="Versi sederhana dari definisi macro `vec!`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-35/src/lib.rs}}
```

</Listing>

> Catatan: Definisi sebenarnya dari macro `vec!` di standard library menyertakan kode untuk pra-alokasi jumlah memori yang tepat di awal. Kode tersebut adalah optimasi yang tidak kami sertakan di sini, untuk membuat contohnya lebih sederhana.

Anotasi `#[macro_export]` menunjukkan bahwa macro ini harus tersedia setiap kali crate tempat macro didefinisikan dibawa ke scope. Tanpa anotasi ini, macro tidak bisa dibawa ke scope.

Kita kemudian memulai definisi macro dengan `macro_rules!` dan nama macro yang kita definisikan _tanpa_ tanda seru. Nama tersebut, dalam hal ini `vec`, diikuti oleh kurung kurawal yang menandakan body dari definisi macro.

Struktur di dalam body `vec!` mirip dengan struktur ekspresi `match`. Di sini kita punya satu arm dengan pattern `( $( $x:expr ),* )`, diikuti oleh `=>` dan blok kode yang terkait dengan pattern ini. Jika pattern cocok, blok kode yang terkait akan dihasilkan. Mengingat ini adalah satu-satunya pattern dalam macro ini, hanya ada satu cara valid untuk mencocokkan; pattern lain akan menghasilkan error. Macro yang lebih kompleks akan memiliki lebih dari satu arm.

Sintaks pattern yang valid dalam definisi macro berbeda dari sintaks pattern yang dibahas di Bab 19 karena pattern macro dicocokkan terhadap struktur kode Rust bukan terhadap nilai. Mari kita telusuri apa arti bagian-bagian pattern di Listing 20-29; untuk sintaks pattern macro lengkapnya, lihat [Rust Reference][ref].

Pertama, kita menggunakan sepasang tanda kurung untuk mencakup seluruh pattern. Kita menggunakan tanda dolar (`$`) untuk mendeklarasikan variabel dalam sistem macro yang akan berisi kode Rust yang cocok dengan pattern. Tanda dolar membuatnya jelas bahwa ini adalah variabel macro berbeda dengan variabel Rust biasa. Berikutnya adalah sepasang tanda kurung yang menangkap nilai-nilai yang cocok dengan pattern di dalam tanda kurung untuk digunakan dalam kode pengganti. Di dalam `$()` ada `$x:expr`, yang cocok dengan ekspresi Rust apa pun dan memberi nama `$x` pada ekspresi tersebut.

Koma setelah `$()` menunjukkan bahwa karakter pemisah koma literal harus muncul di antara setiap instance kode yang cocok dengan kode di `$()`. Tanda `*` menentukan bahwa pattern cocok dengan nol atau lebih dari apa pun yang mendahului `*`.

Ketika kita memanggil macro ini dengan `vec![1, 2, 3];`, pattern `$x` cocok tiga kali dengan tiga ekspresi `1`, `2`, dan `3`.

Sekarang mari kita lihat pattern di dalam body kode yang terkait dengan arm ini: `temp_vec.push()` di dalam `$()*` dihasilkan untuk setiap bagian yang cocok dengan `$()` dalam pattern nol kali atau lebih tergantung pada berapa kali pattern cocok. `$x` diganti dengan setiap ekspresi yang cocok. Ketika kita memanggil macro ini dengan `vec![1, 2, 3];`, kode yang dihasilkan yang menggantikan pemanggilan macro ini adalah sebagai berikut:

```rust,ignore
{
    let mut temp_vec = Vec::new();
    temp_vec.push(1);
    temp_vec.push(2);
    temp_vec.push(3);
    temp_vec
}
```

Kita telah mendefinisikan macro yang bisa menerima sejumlah argumen dengan tipe apa pun dan bisa menghasilkan kode untuk membuat vector yang berisi elemen-elemen yang ditentukan.

Untuk mempelajari lebih lanjut tentang cara menulis macro, konsultasikan dokumentasi online atau sumber daya lain, seperti ["The Little Book of Rust Macros"][tlborm] yang dimulai oleh Daniel Keep dan dilanjutkan oleh Lukas Wirth.

### Procedural Macro untuk Menghasilkan Kode dari Atribut

Bentuk kedua dari macro adalah procedural macro, yang bertindak lebih seperti function (dan merupakan jenis prosedur). _Procedural macro_ menerima sejumlah kode sebagai input, beroperasi pada kode tersebut, dan menghasilkan sejumlah kode sebagai output alih-alih mencocokkan dengan pattern dan mengganti kode dengan kode lain seperti yang dilakukan declarative macro. Tiga jenis procedural macro adalah custom `derive`, attribute-like, dan function-like, dan semuanya bekerja dengan cara yang serupa.

Saat membuat procedural macro, definisinya harus berada di crate-nya sendiri dengan tipe crate khusus. Ini karena alasan teknis yang kompleks yang kami harap bisa dihilangkan di masa depan. Di Listing 20-36, kami menunjukkan cara mendefinisikan procedural macro, di mana `some_attribute` adalah placeholder untuk menggunakan variasi macro tertentu.

<Listing number="20-36" file-name="src/lib.rs" caption="Contoh mendefinisikan procedural macro">

```rust,ignore
use proc_macro::TokenStream;

#[some_attribute]
pub fn some_name(input: TokenStream) -> TokenStream {
}
```

</Listing>

Function yang mendefinisikan procedural macro menerima `TokenStream` sebagai input dan menghasilkan `TokenStream` sebagai output. Tipe `TokenStream` didefinisikan oleh crate `proc_macro` yang disertakan dengan Rust dan merepresentasikan urutan token. Ini adalah inti dari macro: Source code yang dioperasikan oleh macro membentuk input `TokenStream`, dan kode yang dihasilkan macro adalah output `TokenStream`. Function tersebut juga memiliki atribut yang dilampirkan padanya yang menentukan jenis procedural macro yang kita buat. Kita bisa memiliki beberapa jenis procedural macro dalam crate yang sama.

Mari kita lihat berbagai jenis procedural macro. Kita akan mulai dengan custom `derive` macro lalu menjelaskan perbedaan kecil yang membuat bentuk lainnya berbeda.

<!-- Old headings. Do not remove or links may break. -->

<a id="how-to-write-a-custom-derive-macro"></a>

### Custom `derive` Macro

Mari kita buat crate bernama `hello_macro` yang mendefinisikan trait bernama `HelloMacro` dengan satu associated function bernama `hello_macro`. Alih-alih membuat pengguna kita mengimplementasikan trait `HelloMacro` untuk setiap tipe mereka, kita akan menyediakan procedural macro sehingga pengguna bisa menganotasi tipe mereka dengan `#[derive(HelloMacro)]` untuk mendapatkan implementasi default dari function `hello_macro`. Implementasi default akan mencetak `Hello, Macro! My name is TypeName!` di mana `TypeName` adalah nama tipe tempat trait ini didefinisikan. Dengan kata lain, kita akan menulis crate yang memungkinkan programmer lain menulis kode seperti Listing 20-37 menggunakan crate kita.

<Listing number="20-37" file-name="src/main.rs" caption="Kode yang bisa ditulis pengguna crate kita saat menggunakan procedural macro kita">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-37/src/main.rs}}
```

</Listing>

Kode ini akan mencetak `Hello, Macro! My name is Pancakes!` ketika kita selesai. Langkah pertama adalah membuat library crate baru, seperti ini:

```console
$ cargo new hello_macro --lib
```

Berikutnya, di Listing 20-38, kita akan mendefinisikan trait `HelloMacro` dan associated function-nya.

<Listing file-name="src/lib.rs" number="20-38" caption="Trait sederhana yang akan kita gunakan dengan macro `derive`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-38/hello_macro/src/lib.rs}}
```

</Listing>

Kita punya trait dan function-nya. Pada titik ini, pengguna crate kita bisa mengimplementasikan trait untuk mencapai fungsionalitas yang diinginkan, seperti di Listing 20-39.

<Listing number="20-39" file-name="src/main.rs" caption="Bagaimana tampilannya jika pengguna menulis implementasi manual dari trait `HelloMacro`">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-39/pancakes/src/main.rs}}
```

</Listing>

Namun, mereka perlu menulis blok implementasi untuk setiap tipe yang ingin mereka gunakan dengan `hello_macro`; kita ingin membebaskan mereka dari keharusan melakukan pekerjaan ini.

Selain itu, kita belum bisa menyediakan function `hello_macro` dengan implementasi default yang akan mencetak nama tipe tempat trait diimplementasikan: Rust tidak memiliki kemampuan reflection, jadi tidak bisa mencari nama tipe saat runtime. Kita butuh macro untuk menghasilkan kode saat compile time.

Langkah berikutnya adalah mendefinisikan procedural macro. Pada saat penulisan ini, procedural macro harus berada di crate-nya sendiri. Pada akhirnya, pembatasan ini mungkin akan dihapus. Konvensi untuk menyusun crate dan crate macro adalah sebagai berikut: Untuk crate bernama `foo`, crate procedural macro custom `derive` disebut `foo_derive`. Mari kita mulai crate baru bernama `hello_macro_derive` di dalam proyek `hello_macro` kita:

```console
$ cargo new hello_macro_derive --lib
```

Kedua crate kita saling terkait erat, jadi kita membuat crate procedural macro di dalam direktori crate `hello_macro` kita. Jika kita mengubah definisi trait di `hello_macro`, kita juga harus mengubah implementasi procedural macro di `hello_macro_derive`. Kedua crate perlu dipublikasikan secara terpisah, dan programmer yang menggunakan crate ini perlu menambahkan keduanya sebagai dependency dan membawa keduanya ke scope. Kita bisa saja membuat crate `hello_macro` menggunakan `hello_macro_derive` sebagai dependency dan me-re-export kode procedural macro. Namun, cara kita menyusun proyek memungkinkan programmer menggunakan `hello_macro` bahkan jika mereka tidak menginginkan fungsionalitas `derive`.

Kita perlu mendeklarasikan crate `hello_macro_derive` sebagai crate procedural macro. Kita juga membutuhkan fungsionalitas dari crate `syn` dan `quote`, seperti yang akan kamu lihat sebentar lagi, jadi kita perlu menambahkannya sebagai dependency. Tambahkan berikut ini ke file _Cargo.toml_ untuk `hello_macro_derive`:

<Listing file-name="hello_macro_derive/Cargo.toml">

```toml
{{#include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/Cargo.toml:6:12}}
```

</Listing>

Untuk mulai mendefinisikan procedural macro, letakkan kode di Listing 20-40 ke file _src/lib.rs_ untuk crate `hello_macro_derive`. Perhatikan bahwa kode ini tidak akan compile sampai kita menambahkan definisi untuk function `impl_hello_macro`.

<Listing number="20-40" file-name="hello_macro_derive/src/lib.rs" caption="Kode yang dibutuhkan sebagian besar crate procedural macro untuk memproses kode Rust">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-40/hello_macro/hello_macro_derive/src/lib.rs}}
```

</Listing>

Perhatikan bahwa kita telah memisahkan kode menjadi function `hello_macro_derive`, yang bertanggung jawab untuk mem-parsing `TokenStream`, dan function `impl_hello_macro`, yang bertanggung jawab untuk mentransformasi syntax tree: Ini membuat penulisan procedural macro lebih nyaman. Kode di function luar (`hello_macro_derive` dalam kasus ini) akan sama untuk hampir setiap crate procedural macro yang kamu lihat atau buat. Kode yang kamu tentukan di body function dalam (`impl_hello_macro` dalam kasus ini) akan berbeda tergantung pada tujuan procedural macro-mu.

Kita telah memperkenalkan tiga crate baru: `proc_macro`, [`syn`][syn]<!-- ignore -->, dan [`quote`][quote]<!-- ignore -->. Crate `proc_macro` disertakan dengan Rust, jadi kita tidak perlu menambahkannya ke dependency di _Cargo.toml_. Crate `proc_macro` adalah API compiler yang memungkinkan kita membaca dan memanipulasi kode Rust dari kode kita.

Crate `syn` mem-parsing kode Rust dari string menjadi struktur data yang bisa kita operasikan. Crate `quote` mengubah struktur data `syn` kembali menjadi kode Rust. Crate ini membuatnya jauh lebih sederhana untuk mem-parsing segala jenis kode Rust yang mungkin ingin kita tangani: Menulis parser lengkap untuk kode Rust bukanlah tugas yang sederhana.

Function `hello_macro_derive` akan dipanggil ketika pengguna library kita menentukan `#[derive(HelloMacro)]` pada sebuah tipe. Ini dimungkinkan karena kita telah menganotasi function `hello_macro_derive` di sini dengan `proc_macro_derive` dan menentukan nama `HelloMacro`, yang cocok dengan nama trait kita; ini adalah konvensi yang diikuti sebagian besar procedural macro.

Function `hello_macro_derive` pertama-tama mengonversi `input` dari `TokenStream` menjadi struktur data yang kemudian bisa kita interpretasikan dan operasikan. Di sinilah `syn` berperan. Function `parse` di `syn` menerima `TokenStream` dan mengembalikan struct `DeriveInput` yang merepresentasikan kode Rust yang telah di-parse. Listing 20-41 menunjukkan bagian-bagian relevan dari struct `DeriveInput` yang kita dapatkan dari mem-parsing string `struct Pancakes;`.

<Listing number="20-41" caption="Instance `DeriveInput` yang kita dapatkan saat mem-parsing kode yang memiliki atribut macro di Listing 20-37">

```rust,ignore
DeriveInput {
    // --snip--

    ident: Ident {
        ident: "Pancakes",
        span: #0 bytes(95..103)
    },
    data: Struct(
        DataStruct {
            struct_token: Struct,
            fields: Unit,
            semi_token: Some(
                Semi
            )
        }
    )
}
```

</Listing>

Field-field dari struct ini menunjukkan bahwa kode Rust yang telah kita parse adalah unit struct dengan `ident` (_identifier_, artinya nama) `Pancakes`. Ada lebih banyak field pada struct ini untuk mendeskripsikan segala jenis kode Rust; periksa [dokumentasi `syn` untuk `DeriveInput`][syn-docs] untuk informasi lebih lanjut.

Segera kita akan mendefinisikan function `impl_hello_macro`, di mana kita akan membangun kode Rust baru yang ingin kita sertakan. Tapi sebelum itu, perhatikan bahwa output untuk macro `derive` kita juga merupakan `TokenStream`. `TokenStream` yang dikembalikan ditambahkan ke kode yang ditulis pengguna crate kita, jadi ketika mereka meng-compile crate mereka, mereka akan mendapatkan fungsionalitas tambahan yang kita sediakan dalam `TokenStream` yang dimodifikasi.

Kamu mungkin memperhatikan bahwa kita memanggil `unwrap` untuk menyebabkan function `hello_macro_derive` panic jika pemanggilan function `syn::parse` gagal di sini. Penting bagi procedural macro kita untuk panic pada error karena function `proc_macro_derive` harus mengembalikan `TokenStream` bukan `Result` untuk menyesuaikan dengan API procedural macro. Kita telah menyederhanakan contoh ini dengan menggunakan `unwrap`; dalam kode produksi, kamu sebaiknya memberikan pesan error yang lebih spesifik tentang apa yang salah dengan menggunakan `panic!` atau `expect`.

Sekarang kita punya kode untuk mengubah kode Rust yang dianotasi dari `TokenStream` menjadi instance `DeriveInput`, mari kita hasilkan kode yang mengimplementasikan trait `HelloMacro` pada tipe yang dianotasi, seperti yang ditunjukkan di Listing 20-42.

<Listing number="20-42" file-name="hello_macro_derive/src/lib.rs" caption="Mengimplementasikan trait `HelloMacro` menggunakan kode Rust yang telah di-parse">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-42/hello_macro/hello_macro_derive/src/lib.rs:here}}
```

</Listing>

Kita mendapatkan instance struct `Ident` yang berisi nama (identifier) dari tipe yang dianotasi menggunakan `ast.ident`. Struct di Listing 20-41 menunjukkan bahwa ketika kita menjalankan function `impl_hello_macro` pada kode di Listing 20-37, `ident` yang kita dapatkan akan memiliki field `ident` dengan nilai `"Pancakes"`. Jadi, variabel `name` di Listing 20-42 akan berisi instance struct `Ident` yang, ketika dicetak, akan menjadi string `"Pancakes"`, nama struct di Listing 20-37.

Macro `quote!` memungkinkan kita mendefinisikan kode Rust yang ingin kita kembalikan. Compiler mengharapkan sesuatu yang berbeda dari hasil langsung eksekusi macro `quote!`, jadi kita perlu mengonversinya menjadi `TokenStream`. Kita melakukan ini dengan memanggil method `into`, yang mengonsumsi representasi perantara ini dan mengembalikan nilai dengan tipe `TokenStream` yang dibutuhkan.

Macro `quote!` juga menyediakan mekanisme templating yang sangat keren: Kita bisa memasukkan `#name`, dan `quote!` akan menggantinya dengan nilai dalam variabel `name`. Kamu bahkan bisa melakukan beberapa pengulangan mirip dengan cara kerja macro biasa. Periksa [dokumentasi crate `quote`][quote-docs] untuk pengenalan menyeluruh.

Kita ingin procedural macro kita menghasilkan implementasi trait `HelloMacro` untuk tipe yang dianotasi pengguna, yang bisa kita dapatkan dengan menggunakan `#name`. Implementasi trait memiliki satu function `hello_macro`, yang body-nya berisi fungsionalitas yang ingin kita sediakan: mencetak `Hello, Macro! My name is` lalu nama tipe yang dianotasi.

Macro `stringify!` yang digunakan di sini adalah bawaan Rust. Macro ini menerima ekspresi Rust, seperti `1 + 2`, dan pada compile time mengubah ekspresi tersebut menjadi string literal, seperti `"1 + 2"`. Ini berbeda dari `format!` atau `println!`, yang merupakan macro yang mengevaluasi ekspresi lalu mengubah hasilnya menjadi `String`. Ada kemungkinan bahwa input `#name` mungkin berupa ekspresi untuk dicetak secara literal, jadi kita menggunakan `stringify!`. Menggunakan `stringify!` juga menghemat alokasi dengan mengonversi `#name` menjadi string literal pada compile time.

Pada titik ini, `cargo build` seharusnya berhasil diselesaikan di kedua `hello_macro` dan `hello_macro_derive`. Mari kita hubungkan crate ini ke kode di Listing 20-37 untuk melihat procedural macro beraksi! Buat proyek binary baru di direktori _projects_-mu menggunakan `cargo new pancakes`. Kita perlu menambahkan `hello_macro` dan `hello_macro_derive` sebagai dependency di _Cargo.toml_ crate `pancakes`. Jika kamu mempublikasikan versi `hello_macro` dan `hello_macro_derive` milikmu ke [crates.io](https://crates.io/)<!-- ignore -->, keduanya akan menjadi dependency biasa; jika tidak, kamu bisa menentukannya sebagai dependency `path` seperti berikut:

```toml
{{#include ../listings/ch20-advanced-features/no-listing-21-pancakes/pancakes/Cargo.toml:6:8}}
```

Letakkan kode di Listing 20-37 ke _src/main.rs_, dan jalankan `cargo run`: Seharusnya mencetak `Hello, Macro! My name is Pancakes!`. Implementasi trait `HelloMacro` dari procedural macro disertakan tanpa crate `pancakes` perlu mengimplementasikannya; `#[derive(HelloMacro)]` menambahkan implementasi trait tersebut.

Berikutnya, mari kita jelajahi bagaimana jenis procedural macro lainnya berbeda dari custom `derive` macro.

### Attribute-Like Macro

Attribute-like macro mirip dengan custom `derive` macro, tapi alih-alih menghasilkan kode untuk atribut `derive`, mereka memungkinkanmu membuat atribut baru. Mereka juga lebih fleksibel: `derive` hanya bekerja untuk struct dan enum; atribut bisa diterapkan pada item lain juga, seperti function. Berikut adalah contoh penggunaan attribute-like macro. Katakanlah kamu punya atribut bernama `route` yang menganotasi function saat menggunakan framework aplikasi web:

```rust,ignore
#[route(GET, "/")]
fn index() {
```

Atribut `#[route]` ini akan didefinisikan oleh framework sebagai procedural macro. Signature dari function definisi macro akan terlihat seperti ini:

```rust,ignore
#[proc_macro_attribute]
pub fn route(attr: TokenStream, item: TokenStream) -> TokenStream {
```

Di sini, kita punya dua parameter dengan tipe `TokenStream`. Yang pertama untuk isi atribut: bagian `GET, "/"`. Yang kedua adalah body dari item tempat atribut dilampirkan: dalam kasus ini, `fn index() {}` dan sisa body function tersebut.

Selain itu, attribute-like macro bekerja dengan cara yang sama seperti custom `derive` macro: Kamu membuat crate dengan tipe crate `proc-macro` dan mengimplementasikan function yang menghasilkan kode yang kamu inginkan!

### Function-Like Macro

Function-like macro mendefinisikan macro yang terlihat seperti pemanggilan function. Mirip dengan macro `macro_rules!`, mereka lebih fleksibel daripada function; misalnya, mereka bisa menerima jumlah argumen yang tidak diketahui. Namun, macro `macro_rules!` hanya bisa didefinisikan menggunakan sintaks mirip match yang kita bahas di bagian ["Declarative Macro untuk Metaprogramming Umum"][decl]<!-- ignore --> sebelumnya. Function-like macro menerima parameter `TokenStream`, dan definisinya memanipulasi `TokenStream` tersebut menggunakan kode Rust seperti yang dilakukan dua jenis procedural macro lainnya. Contoh function-like macro adalah macro `sql!` yang mungkin dipanggil seperti ini:

```rust,ignore
let sql = sql!(SELECT * FROM posts WHERE id=1);
```

Macro ini akan mem-parsing pernyataan SQL di dalamnya dan memeriksa apakah sintaksnya benar, yang merupakan pemrosesan jauh lebih kompleks daripada yang bisa dilakukan macro `macro_rules!`. Macro `sql!` akan didefinisikan seperti ini:

```rust,ignore
#[proc_macro]
pub fn sql(input: TokenStream) -> TokenStream {
```

Definisi ini mirip dengan signature custom `derive` macro: Kita menerima token yang ada di dalam tanda kurung dan mengembalikan kode yang ingin kita hasilkan.

## Ringkasan

Wah! Sekarang kamu sudah punya beberapa fitur Rust di toolbox-mu yang mungkin jarang kamu pakai, tapi kamu akan tahu bahwa fitur-fitur itu tersedia dalam situasi yang sangat khusus. Kita sudah memperkenalkan beberapa topik kompleks supaya saat kamu menemukannya di saran pesan error atau di kode orang lain, kamu bisa mengenali konsep dan sintaks tersebut. Gunakan bab ini sebagai referensi untuk membantumu menemukan solusi.

Selanjutnya, kita akan mempraktikkan semua yang sudah kita bahas sepanjang buku ini dan mengerjakan satu proyek lagi!

[ref]: ../reference/macros-by-example.html
[tlborm]: https://veykril.github.io/tlborm/
[syn]: https://crates.io/crates/syn
[quote]: https://crates.io/crates/quote
[syn-docs]: https://docs.rs/syn/2.0/syn/struct.DeriveInput.html
[quote-docs]: https://docs.rs/quote
[decl]: #declarative-macros-with-macro_rules-for-general-metaprogramming
