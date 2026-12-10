## Mendefinisikan Enum

Kalau struct memberi kita cara untuk mengelompokkan field dan data yang saling terkait, seperti `Rectangle` dengan `width` dan `height`-nya, enum memberi kita cara untuk menyatakan bahwa sebuah nilai adalah salah satu dari sekumpulan nilai yang mungkin. Misalnya, kita mungkin ingin menyatakan bahwa `Rectangle` adalah salah satu dari sekumpulan bentuk yang mungkin, yang juga mencakup `Circle` dan `Triangle`. Untuk melakukan ini, Rust memungkinkan kita mengodekan kemungkinan-kemungkinan tersebut sebagai sebuah enum.

Mari kita lihat sebuah situasi yang mungkin ingin kita ungkapkan dalam kode dan lihat kenapa enum berguna dan lebih tepat daripada struct dalam kasus ini. Katakanlah kita perlu bekerja dengan alamat IP. Saat ini, ada dua standar utama yang digunakan untuk alamat IP: versi empat dan versi enam. Karena ini adalah satu-satunya kemungkinan untuk sebuah alamat IP yang akan ditemui program kita, kita bisa _menghitung_ (enumerate) semua varian yang mungkin, dan dari situlah istilah enumeration berasal.

Alamat IP apa pun bisa berupa alamat versi empat atau versi enam, tapi tidak keduanya sekaligus. Sifat alamat IP ini membuat struktur data enum cocok karena sebuah nilai enum hanya bisa menjadi salah satu variannya. Alamat versi empat dan versi enam tetap pada dasarnya adalah alamat IP, jadi keduanya harus diperlakukan sebagai tipe yang sama ketika kode menangani situasi yang berlaku untuk semua jenis alamat IP.

Kita bisa mengungkapkan konsep ini dalam kode dengan mendefinisikan enumerasi `IpAddrKind` dan mendaftar kemungkinan jenis yang bisa dimiliki sebuah alamat IP, yaitu `V4` dan `V6`. Ini adalah varian-varian dari enum tersebut:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:def}}
```

`IpAddrKind` sekarang adalah tipe data kustom yang bisa kita gunakan di tempat lain dalam kode kita.

### Nilai Enum

Kita bisa membuat instance dari masing-masing dua varian `IpAddrKind` seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:instance}}
```

Perhatikan bahwa varian-varian enum berada dalam namespace di bawah identifier-nya, dan kita menggunakan dua titik dua untuk memisahkan keduanya. Ini berguna karena sekarang kedua nilai `IpAddrKind::V4` dan `IpAddrKind::V6` bertipe sama: `IpAddrKind`. Kita kemudian bisa, misalnya, mendefinisikan sebuah function yang menerima `IpAddrKind` apa pun:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn}}
```

Dan kita bisa memanggil function ini dengan salah satu varian:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-01-defining-enums/src/main.rs:fn_call}}
```

Menggunakan enum punya lebih banyak keuntungan lagi. Kalau kita pikirkan lebih jauh tentang tipe alamat IP kita, saat ini kita tidak punya cara untuk menyimpan _data_ alamat IP yang sebenarnya; kita hanya tahu _jenisnya_. Mengingat kamu baru saja belajar tentang struct di Bab 5, kamu mungkin tergoda untuk menangani masalah ini dengan struct seperti yang ditunjukkan pada Listing 6-1.

<Listing number="6-1" caption="Menyimpan data dan varian `IpAddrKind` dari sebuah alamat IP menggunakan `struct`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-01/src/main.rs:here}}
```

</Listing>

Di sini, kita telah mendefinisikan sebuah struct `IpAddr` yang punya dua field: field `kind` yang bertipe `IpAddrKind` (enum yang kita definisikan sebelumnya) dan field `address` bertipe `String`. Kita punya dua instance dari struct ini. Yang pertama adalah `home`, dan ia punya nilai `IpAddrKind::V4` sebagai `kind`-nya dengan data alamat terkait `127.0.0.1`. Instance kedua adalah `loopback`. Ia punya varian lain dari `IpAddrKind` sebagai nilai `kind`-nya, yaitu `V6`, dan punya alamat `::1` yang terkait dengannya. Kita telah menggunakan struct untuk membundel nilai `kind` dan `address` bersama-sama, jadi sekarang varian tersebut terkait dengan nilainya.

Namun, merepresentasikan konsep yang sama hanya dengan enum lebih ringkas: Daripada enum di dalam struct, kita bisa menaruh data langsung ke setiap varian enum. Definisi baru dari enum `IpAddr` ini menyatakan bahwa varian `V4` dan `V6` keduanya akan punya nilai `String` yang terkait:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-02-enum-with-data/src/main.rs:here}}
```

Kita melampirkan data ke setiap varian enum secara langsung, jadi tidak perlu struct tambahan. Di sini, juga lebih mudah melihat detail lain tentang cara kerja enum: Nama setiap varian enum yang kita definisikan juga menjadi sebuah function yang mengonstruksi instance dari enum tersebut. Artinya, `IpAddr::V4()` adalah pemanggilan function yang menerima argumen `String` dan mengembalikan instance dari tipe `IpAddr`. Kita secara otomatis mendapatkan function konstruktor ini sebagai hasil dari mendefinisikan enum tersebut.

Ada keuntungan lain menggunakan enum daripada struct: Setiap varian bisa punya tipe dan jumlah data terkait yang berbeda. Alamat IP versi empat akan selalu punya empat komponen numerik yang nilainya antara 0 dan 255. Kalau kita ingin menyimpan alamat `V4` sebagai empat nilai `u8` tapi tetap mengungkapkan alamat `V6` sebagai satu nilai `String`, kita tidak bisa melakukannya dengan struct. Enum menangani kasus ini dengan mudah:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-03-variants-with-different-data/src/main.rs:here}}
```

Kita telah menunjukkan beberapa cara berbeda untuk mendefinisikan struktur data untuk menyimpan alamat IP versi empat dan versi enam. Namun, ternyata, keinginan untuk menyimpan alamat IP dan mengodekan jenisnya begitu umum sehingga [standard library punya definisi yang bisa kita gunakan!][IpAddr]<!-- ignore --> Mari kita lihat bagaimana standard library mendefinisikan `IpAddr`. Ia punya enum dan varian yang persis sama dengan yang telah kita definisikan dan gunakan, tapi ia menyematkan data alamat di dalam varian dalam bentuk dua struct berbeda, yang didefinisikan secara berbeda untuk setiap varian:

```rust
struct Ipv4Addr {
    // --snip--
}

struct Ipv6Addr {
    // --snip--
}

enum IpAddr {
    V4(Ipv4Addr),
    V6(Ipv6Addr),
}
```

Kode ini mengilustrasikan bahwa kamu bisa menaruh jenis data apa pun di dalam varian enum: string, tipe numerik, atau struct, misalnya. Kamu bahkan bisa menyertakan enum lain! Selain itu, tipe-tipe standard library sering kali tidak jauh lebih rumit daripada yang mungkin kamu buat sendiri.

Perhatikan bahwa meskipun standard library berisi definisi untuk `IpAddr`, kita tetap bisa membuat dan menggunakan definisi kita sendiri tanpa konflik karena kita belum membawa definisi standard library ke dalam scope kita. Kita akan membahas lebih lanjut tentang membawa tipe ke dalam scope di Bab 7.

Mari kita lihat contoh enum lain di Listing 6-2: Yang ini punya beragam tipe yang disematkan di varian-variannya.

<Listing number="6-2" caption="Enum `Message` yang setiap variannya menyimpan jumlah dan tipe nilai yang berbeda">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-02/src/main.rs:here}}
```

</Listing>

Enum ini punya empat varian dengan tipe berbeda:

- `Quit`: Tidak punya data yang terkait sama sekali
- `Move`: Punya field bernama, seperti yang dimiliki struct
- `Write`: Menyertakan satu `String`
- `ChangeColor`: Menyertakan tiga nilai `i32`

Mendefinisikan enum dengan varian seperti yang ada di Listing 6-2 mirip dengan mendefinisikan berbagai jenis definisi struct, kecuali enum tidak menggunakan keyword `struct` dan semua variannya dikelompokkan bersama di bawah tipe `Message`. Struct-struct berikut bisa menampung data yang sama dengan yang ditampung varian enum sebelumnya:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-04-structs-similar-to-message-enum/src/main.rs:here}}
```

Tapi kalau kita menggunakan struct-struct yang berbeda, yang masing-masing punya tipenya sendiri, kita tidak bisa dengan mudah mendefinisikan function untuk menerima salah satu jenis pesan ini seperti yang bisa kita lakukan dengan enum `Message` yang didefinisikan di Listing 6-2, yang merupakan satu tipe tunggal.

Ada satu lagi kesamaan antara enum dan struct: Sama seperti kita bisa mendefinisikan method pada struct menggunakan `impl`, kita juga bisa mendefinisikan method pada enum. Berikut adalah method bernama `call` yang bisa kita definisikan pada enum `Message` kita:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-05-methods-on-enums/src/main.rs:here}}
```

Body method tersebut akan menggunakan `self` untuk mendapatkan nilai yang menjadi target pemanggilan method. Dalam contoh ini, kita telah membuat variabel `m` yang bernilai `Message::Write(String::from("hello"))`, dan itulah yang akan menjadi `self` di dalam body method `call` ketika `m.call()` dijalankan.

Mari kita lihat enum lain di standard library yang sangat umum dan berguna: `Option`.

<!-- Old headings. Do not remove or links may break. -->

<a id="the-option-enum-and-its-advantages-over-null-values"></a>

### Enum `Option`

Bagian ini mengeksplorasi studi kasus `Option`, yang merupakan enum lain yang didefinisikan oleh standard library. Tipe `Option` mengodekan skenario yang sangat umum di mana sebuah nilai bisa berisi sesuatu, atau bisa juga tidak berisi apa-apa.

Misalnya, kalau kamu meminta item pertama dalam sebuah list yang tidak kosong, kamu akan mendapatkan sebuah nilai. Kalau kamu meminta item pertama dalam list kosong, kamu tidak akan mendapatkan apa-apa. Mengungkapkan konsep ini dalam kerangka sistem tipe berarti compiler bisa memeriksa apakah kamu telah menangani semua kasus yang seharusnya kamu tangani; fungsionalitas ini bisa mencegah bug yang sangat umum di bahasa pemrograman lain.

Desain bahasa pemrograman sering kali dipikirkan dalam kerangka fitur apa yang kamu sertakan, tapi fitur yang kamu kecualikan juga penting. Rust tidak punya fitur null yang dimiliki banyak bahasa lain. _Null_ adalah nilai yang berarti tidak ada nilai di sana. Dalam bahasa dengan null, variabel selalu bisa berada dalam salah satu dari dua keadaan: null atau tidak-null.

Dalam presentasinya tahun 2009 berjudul "Null References: The Billion Dollar Mistake," Tony Hoare, penemu null, mengatakan:

> I call it my billion-dollar mistake. At that time, I was designing the first
> comprehensive type system for references in an object-oriented language. My
> goal was to ensure that all use of references should be absolutely safe, with
> checking performed automatically by the compiler. But I couldn’t resist the
> temptation to put in a null reference, simply because it was so easy to
> implement. This has led to innumerable errors, vulnerabilities, and system
> crashes, which have probably caused a billion dollars of pain and damage in
> the last forty years.

Masalah dengan nilai null adalah kalau kamu mencoba menggunakan nilai null sebagai nilai tidak-null, kamu akan mendapatkan semacam error. Karena sifat null atau tidak-null ini meresap di mana-mana, sangat mudah membuat error jenis ini.

Namun, konsep yang coba diungkapkan oleh null tetap berguna: Null adalah nilai yang saat ini tidak valid atau tidak ada karena suatu alasan.

Masalahnya sebenarnya bukan pada konsepnya, melainkan pada implementasi khususnya. Karena itu, Rust tidak punya null, tapi ia punya enum yang bisa mengodekan konsep ada atau tidaknya sebuah nilai. Enum ini adalah `Option<T>`, dan ia [didefinisikan oleh standard library][option]<!-- ignore --> sebagai berikut:

```rust
enum Option<T> {
    None,
    Some(T),
}
```

Enum `Option<T>` begitu berguna sehingga ia bahkan disertakan dalam prelude; kamu tidak perlu membawanya ke dalam scope secara eksplisit. Varian-variannya juga disertakan dalam prelude: Kamu bisa menggunakan `Some` dan `None` secara langsung tanpa prefix `Option::`. Enum `Option<T>` tetap hanyalah enum biasa, dan `Some(T)` serta `None` tetap merupakan varian dari tipe `Option<T>`.

Sintaks `<T>` adalah fitur Rust yang belum kita bahas. Ia adalah parameter tipe generic, dan kita akan membahas generic lebih detail di Bab 10. Untuk sekarang, yang perlu kamu tahu adalah bahwa `<T>` berarti varian `Some` dari enum `Option` bisa menampung satu potong data dengan tipe apa pun, dan bahwa setiap tipe konkret yang digunakan menggantikan `T` membuat tipe `Option<T>` secara keseluruhan menjadi tipe yang berbeda. Berikut adalah beberapa contoh penggunaan nilai `Option` untuk menampung tipe angka dan tipe char:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-06-option-examples/src/main.rs:here}}
```

Tipe dari `some_number` adalah `Option<i32>`. Tipe dari `some_char` adalah `Option<char>`, yang merupakan tipe berbeda. Rust bisa menyimpulkan tipe-tipe ini karena kita telah menentukan sebuah nilai di dalam varian `Some`. Untuk `absent_number`, Rust mengharuskan kita menganotasi tipe `Option` secara keseluruhan: Compiler tidak bisa menyimpulkan tipe yang akan ditampung varian `Some` yang bersesuaian hanya dengan melihat nilai `None`. Di sini, kita memberi tahu Rust bahwa kita menginginkan `absent_number` bertipe `Option<i32>`.

Ketika kita punya nilai `Some`, kita tahu bahwa ada sebuah nilai, dan nilai tersebut ditampung di dalam `Some`. Ketika kita punya nilai `None`, dalam arti tertentu ia berarti hal yang sama dengan null: Kita tidak punya nilai yang valid. Jadi, kenapa memiliki `Option<T>` lebih baik daripada memiliki null?

Singkatnya, karena `Option<T>` dan `T` (di mana `T` bisa berupa tipe apa pun) adalah tipe yang berbeda, compiler tidak akan membiarkan kita menggunakan nilai `Option<T>` seolah-olah ia pasti nilai yang valid. Misalnya, kode ini tidak akan compile, karena ia mencoba menambahkan `i8` ke `Option<i8>`:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/src/main.rs:here}}
```

Kalau kita menjalankan kode ini, kita mendapatkan pesan error seperti ini:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-07-cant-use-option-directly/output.txt}}
```

Keren! Pada dasarnya, pesan error ini berarti Rust tidak mengerti cara menambahkan `i8` dan `Option<i8>`, karena keduanya adalah tipe yang berbeda. Ketika kita punya nilai bertipe seperti `i8` di Rust, compiler akan memastikan bahwa kita selalu punya nilai yang valid. Kita bisa melanjutkan dengan percaya diri tanpa harus memeriksa null sebelum menggunakan nilai tersebut. Hanya ketika kita punya `Option<i8>` (atau tipe nilai apa pun yang sedang kita kerjakan) kita harus khawatir tentang kemungkinan tidak adanya nilai, dan compiler akan memastikan kita menangani kasus tersebut sebelum menggunakan nilainya.

Dengan kata lain, kamu harus mengonversi `Option<T>` menjadi `T` sebelum kamu bisa melakukan operasi `T` dengannya. Secara umum, ini membantu menangkap salah satu masalah paling umum dengan null: mengasumsikan bahwa sesuatu bukan null padahal sebenarnya null.

Menghilangkan risiko keliru mengasumsikan sebuah nilai tidak-null membantu kamu lebih percaya diri dalam kode kamu. Untuk memiliki nilai yang mungkin null, kamu harus secara eksplisit memilih dengan membuat tipe nilai tersebut menjadi `Option<T>`. Kemudian, ketika kamu menggunakan nilai tersebut, kamu diwajibkan untuk secara eksplisit menangani kasus ketika nilainya null. Di mana pun sebuah nilai bertipe bukan `Option<T>`, kamu _bisa_ dengan aman mengasumsikan bahwa nilai tersebut bukan null. Ini adalah keputusan desain yang disengaja untuk Rust guna membatasi pervasifnya null dan meningkatkan keamanan kode Rust.

Jadi bagaimana kamu mendapatkan nilai `T` dari varian `Some` ketika kamu punya nilai bertipe `Option<T>` sehingga kamu bisa menggunakan nilai tersebut? Enum `Option<T>` punya banyak sekali method yang berguna dalam berbagai situasi; kamu bisa memeriksanya di [dokumentasinya][docs]<!-- ignore -->. Menjadi akrab dengan method-method pada `Option<T>` akan sangat berguna dalam perjalananmu dengan Rust.

Secara umum, untuk menggunakan nilai `Option<T>`, kamu ingin punya kode yang akan menangani setiap varian. Kamu ingin beberapa kode yang hanya akan berjalan ketika kamu punya nilai `Some(T)`, dan kode ini diizinkan menggunakan `T` di dalamnya. Kamu ingin kode lain berjalan hanya jika kamu punya nilai `None`, dan kode tersebut tidak punya nilai `T` yang tersedia. Ekspresi `match` adalah konstruk alur kontrol yang melakukan hal ini ketika digunakan dengan enum: Ia akan menjalankan kode yang berbeda tergantung pada varian enum mana yang dimilikinya, dan kode tersebut bisa menggunakan data di dalam nilai yang cocok.

[IpAddr]: ../std/net/enum.IpAddr.html
[option]: ../std/option/enum.Option.html
[docs]: ../std/option/enum.Option.html
