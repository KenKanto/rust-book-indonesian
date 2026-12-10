## Generic Data Types

Kita menggunakan generic untuk membuat definisi untuk item seperti function signature atau struct, yang kemudian bisa kita pakai dengan banyak tipe data konkret yang berbeda. Mari kita lihat dulu bagaimana cara mendefinisikan function, struct, enum, dan method menggunakan generic. Setelah itu, kita akan membahas bagaimana generic memengaruhi performa kode.

### In Function Definitions

Saat mendefinisikan function yang menggunakan generic, kita menempatkan generic di signature function tersebut di tempat yang biasanya kita tentukan tipe data dari parameter dan return value. Dengan begitu, kode kita jadi lebih fleksibel dan memberikan lebih banyak fungsionalitas kepada pemanggil function kita sekaligus mencegah duplikasi kode.

Melanjutkan function `largest` kita, Listing 10-4 menunjukkan dua function yang sama-sama mencari nilai terbesar dalam sebuah slice. Kita kemudian akan menggabungkan keduanya menjadi satu function yang menggunakan generic.

<Listing number="10-4" file-name="src/main.rs" caption="Dua function yang hanya berbeda pada nama dan tipe di signature-nya">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-04/src/main.rs:here}}
```

</Listing>

Function `largest_i32` adalah yang kita ekstrak di Listing 10-3 yang mencari `i32` terbesar dalam sebuah slice. Function `largest_char` mencari `char` terbesar dalam sebuah slice. Body function-nya punya kode yang sama, jadi mari kita hilangkan duplikasinya dengan memperkenalkan type parameter generic di satu function saja.

Untuk memparameterisasi tipe dalam satu function baru, kita perlu memberi nama type parameter-nya, sama seperti yang kita lakukan untuk parameter nilai pada sebuah function. Kamu bisa memakai identifier apa pun sebagai nama type parameter. Tapi kita akan memakai `T` karena, menurut konvensi, nama type parameter di Rust itu pendek, sering kali hanya satu huruf, dan konvensi penamaan tipe di Rust adalah UpperCamelCase. Singkatan dari _type_, `T` adalah pilihan default sebagian besar programmer Rust.

Saat kita menggunakan sebuah parameter di body function, kita harus mendeklarasikan nama parameter tersebut di signature supaya compiler tahu apa arti nama itu. Serupa dengan itu, saat kita menggunakan nama type parameter di signature function, kita harus mendeklarasikan nama type parameter tersebut sebelum kita memakainya. Untuk mendefinisikan function `largest` yang generic, kita menempatkan deklarasi nama tipe di dalam kurung sudut, `<>`, di antara nama function dan daftar parameter, seperti ini:

```rust,ignore
fn largest<T>(list: &[T]) -> &T {
```

Kita membaca definisi ini sebagai "Function `largest` bersifat generic terhadap suatu tipe `T`." Function ini punya satu parameter bernama `list`, yang merupakan slice dari nilai-nilai bertipe `T`. Function `largest` akan mengembalikan reference ke sebuah nilai dengan tipe `T` yang sama.

Listing 10-5 menunjukkan definisi function `largest` gabungan yang menggunakan generic data type di signature-nya. Listing ini juga menunjukkan bagaimana kita bisa memanggil function tersebut dengan slice berisi nilai `i32` atau nilai `char`. Perhatikan bahwa kode ini belum akan compile.

<Listing number="10-5" file-name="src/main.rs" caption="Function `largest` yang menggunakan type parameter generic; ini belum compile">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/src/main.rs}}
```

</Listing>

Kalau kita compile kode ini sekarang, kita akan mendapatkan error ini:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-05/output.txt}}
```

Teks bantuan menyebutkan `std::cmp::PartialOrd`, yang merupakan sebuah trait, dan kita akan membahas trait di bagian berikutnya. Untuk sekarang, ketahuilah bahwa error ini menyatakan bahwa body `largest` tidak akan bekerja untuk semua tipe yang mungkin menjadi `T`. Karena kita ingin membandingkan nilai bertipe `T` di dalam body, kita hanya bisa menggunakan tipe yang nilai-nilainya bisa diurutkan. Untuk memungkinkan perbandingan, standard library punya trait `std::cmp::PartialOrd` yang bisa kamu implementasikan pada tipe (lihat Appendix C untuk lebih lanjut tentang trait ini). Untuk memperbaiki Listing 10-5, kita bisa mengikuti saran dari teks bantuan dan membatasi tipe yang valid untuk `T` hanya pada tipe yang mengimplementasikan `PartialOrd`. Listing tersebut kemudian akan compile, karena standard library mengimplementasikan `PartialOrd` pada `i32` maupun `char`.

### In Struct Definitions

Kita juga bisa mendefinisikan struct yang menggunakan type parameter generic di satu atau lebih field-nya dengan sintaks `<>`. Listing 10-6 mendefinisikan struct `Point<T>` untuk menyimpan nilai koordinat `x` dan `y` dari tipe apa pun.

<Listing number="10-6" file-name="src/main.rs" caption="Struct `Point<T>` yang menyimpan nilai `x` dan `y` bertipe `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-06/src/main.rs}}
```

</Listing>

Sintaks untuk menggunakan generic di definisi struct mirip dengan yang dipakai di definisi function. Pertama, kita mendeklarasikan nama type parameter di dalam kurung sudut tepat setelah nama struct. Lalu, kita menggunakan tipe generic tersebut di definisi struct di tempat yang biasanya kita tentukan tipe data konkret.

Perhatikan bahwa karena kita hanya menggunakan satu tipe generic untuk mendefinisikan `Point<T>`, definisi ini menyatakan bahwa struct `Point<T>` bersifat generic terhadap suatu tipe `T`, dan field `x` dan `y` _keduanya_ bertipe sama, apa pun tipe itu. Kalau kita membuat instance `Point<T>` yang punya nilai dengan tipe berbeda, seperti di Listing 10-7, kode kita tidak akan compile.

<Listing number="10-7" file-name="src/main.rs" caption="Field `x` dan `y` harus bertipe sama karena keduanya punya generic data type `T` yang sama.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/src/main.rs}}
```

</Listing>

Dalam contoh ini, saat kita memberikan nilai integer `5` ke `x`, kita memberi tahu compiler bahwa tipe generic `T` akan berupa integer untuk instance `Point<T>` ini. Lalu, saat kita menentukan `4.0` untuk `y`, yang sudah kita definisikan bertipe sama dengan `x`, kita akan mendapatkan error type mismatch seperti ini:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-07/output.txt}}
```

Untuk mendefinisikan struct `Point` di mana `x` dan `y` sama-sama generic tapi bisa punya tipe berbeda, kita bisa menggunakan beberapa type parameter generic. Misalnya, di Listing 10-8, kita mengubah definisi `Point` menjadi generic terhadap tipe `T` dan `U` di mana `x` bertipe `T` dan `y` bertipe `U`.

<Listing number="10-8" file-name="src/main.rs" caption="`Point<T, U>` yang generic terhadap dua tipe sehingga `x` dan `y` bisa berupa nilai dengan tipe berbeda">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-08/src/main.rs}}
```

</Listing>

Sekarang semua instance `Point` yang ditunjukkan diperbolehkan! Kamu bisa menggunakan sebanyak apa pun type parameter generic dalam sebuah definisi, tapi menggunakan lebih dari beberapa akan membuat kode kamu sulit dibaca. Kalau kamu merasa butuh banyak tipe generic di kode kamu, itu bisa jadi tanda bahwa kode kamu perlu direstrukturisasi menjadi bagian-bagian yang lebih kecil.

### In Enum Definitions

Seperti yang kita lakukan pada struct, kita bisa mendefinisikan enum untuk menyimpan generic data type di varian-variannya. Mari kita lihat lagi enum `Option<T>` yang disediakan standard library, yang kita pakai di Bab 6:

```rust
enum Option<T> {
    Some(T),
    None,
}
```

Definisi ini sekarang seharusnya lebih masuk akal buat kamu. Seperti yang bisa kamu lihat, enum `Option<T>` bersifat generic terhadap tipe `T` dan punya dua varian: `Some`, yang menyimpan satu nilai bertipe `T`, dan varian `None` yang tidak menyimpan nilai apa pun. Dengan menggunakan enum `Option<T>`, kita bisa mengekspresikan konsep abstrak tentang nilai opsional, dan karena `Option<T>` bersifat generic, kita bisa menggunakan abstraksi ini apa pun tipe dari nilai opsional tersebut.

Enum juga bisa menggunakan beberapa tipe generic. Definisi enum `Result` yang kita pakai di Bab 9 adalah salah satu contohnya:

```rust
enum Result<T, E> {
    Ok(T),
    Err(E),
}
```

Enum `Result` bersifat generic terhadap dua tipe, `T` dan `E`, dan punya dua varian: `Ok`, yang menyimpan nilai bertipe `T`, dan `Err`, yang menyimpan nilai bertipe `E`. Definisi ini membuatnya nyaman untuk menggunakan enum `Result` di mana pun kita punya operasi yang mungkin berhasil (mengembalikan nilai dengan suatu tipe `T`) atau gagal (mengembalikan error dengan suatu tipe `E`). Sebenarnya, inilah yang kita pakai untuk membuka file di Listing 9-3, di mana `T` diisi dengan tipe `std::fs::File` saat file berhasil dibuka dan `E` diisi dengan tipe `std::io::Error` saat ada masalah dalam membuka file.

Saat kamu mengenali situasi di kode kamu dengan beberapa definisi struct atau enum yang hanya berbeda pada tipe nilai yang disimpannya, kamu bisa menghindari duplikasi dengan menggunakan tipe generic sebagai gantinya.

### In Method Definitions

Kita bisa mengimplementasikan method pada struct dan enum (seperti yang kita lakukan di Bab 5) dan menggunakan tipe generic di definisinya juga. Listing 10-9 menunjukkan struct `Point<T>` yang kita definisikan di Listing 10-6 dengan sebuah method bernama `x` yang diimplementasikan padanya.

<Listing number="10-9" file-name="src/main.rs" caption="Mengimplementasikan method bernama `x` pada struct `Point<T>` yang akan mengembalikan reference ke field `x` bertipe `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-09/src/main.rs}}
```

</Listing>

Di sini, kita telah mendefinisikan method bernama `x` pada `Point<T>` yang mengembalikan reference ke data di field `x`.

Perhatikan bahwa kita harus mendeklarasikan `T` tepat setelah `impl` supaya kita bisa menggunakan `T` untuk menentukan bahwa kita sedang mengimplementasikan method pada tipe `Point<T>`. Dengan mendeklarasikan `T` sebagai tipe generic setelah `impl`, Rust bisa mengidentifikasi bahwa tipe di dalam kurung sudut pada `Point` adalah tipe generic, bukan tipe konkret. Kita bisa saja memilih nama lain untuk parameter generic ini daripada parameter generic yang dideklarasikan di definisi struct, tapi menggunakan nama yang sama adalah konvensi. Kalau kamu menulis method di dalam sebuah `impl` yang mendeklarasikan tipe generic, method tersebut akan didefinisikan pada instance apa pun dari tipe itu, apa pun tipe konkret yang akhirnya menggantikan tipe generic tersebut.

Kita juga bisa menentukan batasan pada tipe generic saat mendefinisikan method pada tipe tersebut. Kita bisa, misalnya, mengimplementasikan method hanya pada instance `Point<f32>` dan bukan pada instance `Point<T>` dengan tipe generic apa pun. Di Listing 10-10, kita menggunakan tipe konkret `f32`, artinya kita tidak mendeklarasikan tipe apa pun setelah `impl`.

<Listing number="10-10" file-name="src/main.rs" caption="Blok `impl` yang hanya berlaku untuk struct dengan tipe konkret tertentu untuk type parameter generic `T`">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-10/src/main.rs:here}}
```

</Listing>

Kode ini berarti tipe `Point<f32>` akan punya method `distance_from_origin`; instance `Point<T>` lain di mana `T` bukan bertipe `f32` tidak akan punya method ini terdefinisi. Method ini mengukur seberapa jauh titik kita dari titik pada koordinat (0.0, 0.0) dan menggunakan operasi matematika yang hanya tersedia untuk tipe floating-point.

Type parameter generic di definisi struct tidak selalu sama dengan yang kamu pakai di signature method struct yang sama. Listing 10-11 menggunakan tipe generic `X1` dan `Y1` untuk struct `Point` dan `X2` dan `Y2` untuk signature method `mixup` supaya contohnya lebih jelas. Method ini membuat instance `Point` baru dengan nilai `x` dari `Point` `self` (bertipe `X1`) dan nilai `y` dari `Point` yang diberikan sebagai argumen (bertipe `Y2`).

<Listing number="10-11" file-name="src/main.rs" caption="Method yang menggunakan tipe generic yang berbeda dari definisi struct-nya">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-11/src/main.rs}}
```

</Listing>

Di `main`, kita telah mendefinisikan sebuah `Point` yang punya `i32` untuk `x` (dengan nilai `5`) dan `f64` untuk `y` (dengan nilai `10.4`). Variabel `p2` adalah struct `Point` yang punya string slice untuk `x` (dengan nilai `"Hello"`) dan `char` untuk `y` (dengan nilai `c`). Memanggil `mixup` pada `p1` dengan argumen `p2` menghasilkan `p3`, yang akan punya `i32` untuk `x` karena `x` berasal dari `p1`. Variabel `p3` akan punya `char` untuk `y` karena `y` berasal dari `p2`. Pemanggilan macro `println!` akan mencetak `p3.x = 5, p3.y = c`.

Tujuan contoh ini adalah untuk mendemonstrasikan situasi di mana sebagian parameter generic dideklarasikan dengan `impl` dan sebagian lagi dideklarasikan dengan definisi method. Di sini, parameter generic `X1` dan `Y1` dideklarasikan setelah `impl` karena mereka menyertai definisi struct. Parameter generic `X2` dan `Y2` dideklarasikan setelah `fn mixup` karena mereka hanya relevan untuk method tersebut.

### Performance of Code Using Generics

Kamu mungkin bertanya-tanya apakah ada biaya runtime saat menggunakan type parameter generic. Kabar baiknya adalah menggunakan tipe generic tidak akan membuat program kamu berjalan lebih lambat dibandingkan dengan tipe konkret.

Rust mencapai ini dengan melakukan monomorphization pada kode yang menggunakan generic saat compile time. _Monomorphization_ adalah proses mengubah kode generic menjadi kode spesifik dengan mengisi tipe konkret yang dipakai saat di-compile. Dalam proses ini, compiler melakukan kebalikan dari langkah-langkah yang kita pakai untuk membuat function generic di Listing 10-5: Compiler melihat semua tempat di mana kode generic dipanggil dan menghasilkan kode untuk tipe konkret yang dipakai saat kode generic tersebut dipanggil.

Mari kita lihat bagaimana ini bekerja dengan menggunakan enum generic `Option<T>` dari standard library:

```rust
let integer = Some(5);
let float = Some(5.0);
```

Saat Rust meng-compile kode ini, Rust melakukan monomorphization. Selama proses itu, compiler membaca nilai-nilai yang telah dipakai di instance `Option<T>` dan mengidentifikasi dua jenis `Option<T>`: Satu adalah `i32` dan yang lainnya adalah `f64`. Dengan demikian, compiler memperluas definisi generic `Option<T>` menjadi dua definisi yang dikhususkan untuk `i32` dan `f64`, sehingga menggantikan definisi generic dengan definisi yang spesifik.

Versi kode yang sudah dimonomorfisasi terlihat mirip dengan berikut ini (compiler menggunakan nama yang berbeda dari yang kita pakai di sini untuk ilustrasi):

<Listing file-name="src/main.rs">

```rust
enum Option_i32 {
    Some(i32),
    None,
}

enum Option_f64 {
    Some(f64),
    None,
}

fn main() {
    let integer = Option_i32::Some(5);
    let float = Option_f64::Some(5.0);
}
```

</Listing>

`Option<T>` yang generic digantikan dengan definisi spesifik yang dibuat oleh compiler. Karena Rust meng-compile kode generic menjadi kode yang menentukan tipe di setiap instance, kita tidak membayar biaya runtime apa pun untuk menggunakan generic. Saat kode berjalan, performanya sama persis seperti kalau kita menduplikasi setiap definisi secara manual. Proses monomorphization membuat generic di Rust sangat efisien saat runtime.
