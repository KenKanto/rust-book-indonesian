## Memvalidasi Reference dengan Lifetime

Lifetime adalah jenis generic lain yang sudah kita gunakan. Alih-alih memastikan sebuah tipe memiliki perilaku yang kita inginkan, lifetime memastikan bahwa reference tetap valid selama kita membutuhkannya.

Satu detail yang belum kita bahas di bagian [“References and Borrowing”][references-and-borrowing]<!-- ignore --> di Bab 4 adalah bahwa setiap reference di Rust memiliki lifetime, yaitu scope di mana reference tersebut valid. Sebagian besar waktu, lifetime bersifat implisit dan diinferensi, sama seperti sebagian besar waktu, tipe juga diinferensi. Kita hanya perlu memberi anotasi tipe ketika ada beberapa tipe yang mungkin. Dengan cara yang serupa, kita harus memberi anotasi lifetime ketika lifetime dari reference bisa saling berhubungan dengan beberapa cara berbeda. Rust mengharuskan kita memberi anotasi hubungan tersebut menggunakan parameter generic lifetime untuk memastikan bahwa reference aktual yang digunakan saat runtime pasti valid.

Memberi anotasi lifetime bahkan bukan konsep yang dimiliki sebagian besar bahasa pemrograman lain, jadi ini akan terasa asing. Meskipun kita tidak akan membahas lifetime secara keseluruhan di bab ini, kita akan membahas cara-cara umum kamu mungkin menemui sintaks lifetime agar kamu bisa nyaman dengan konsepnya.

<!-- Old headings. Do not remove or links may break. -->

<a id="preventing-dangling-references-with-lifetimes"></a>

### Dangling Reference

Tujuan utama lifetime adalah mencegah dangling reference, yang jika dibiarkan ada, akan menyebabkan program mereferensikan data selain data yang seharusnya direferensikan. Perhatikan program di Listing 10-16, yang memiliki outer scope dan inner scope.

<Listing number="10-16" caption="Sebuah upaya menggunakan reference yang nilainya sudah keluar dari scope">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/src/main.rs}}
```

</Listing>

> Catatan: Contoh di Listing 10-16, 10-17, dan 10-23 mendeklarasikan variable
> tanpa memberikan nilai awal, sehingga nama variable tersebut ada di outer
> scope. Sekilas, ini mungkin tampak bertentangan dengan Rust yang tidak
> memiliki nilai null. Namun, jika kita mencoba menggunakan variable sebelum
> memberinya nilai, kita akan mendapatkan error saat compile, yang menunjukkan
> bahwa memang Rust tidak mengizinkan nilai null.

Outer scope mendeklarasikan variable bernama `r` tanpa nilai awal, dan inner scope mendeklarasikan variable bernama `x` dengan nilai awal `5`. Di dalam inner scope, kita mencoba menetapkan nilai `r` sebagai reference ke `x`. Kemudian, inner scope berakhir, dan kita mencoba mencetak nilai di `r`. Kode ini tidak akan compile, karena nilai yang direferensikan oleh `r` sudah keluar dari scope sebelum kita mencoba menggunakannya. Berikut pesan error-nya:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-16/output.txt}}
```

Pesan error mengatakan bahwa variable `x` “does not live long enough.” Alasannya adalah `x` akan keluar dari scope ketika inner scope berakhir di baris 7. Tetapi `r` masih valid untuk outer scope; karena scope-nya lebih besar, kita katakan bahwa ia “hidup lebih lama.” Jika Rust mengizinkan kode ini berjalan, `r` akan mereferensikan memori yang sudah didealokasi ketika `x` keluar dari scope, dan apa pun yang kita coba lakukan dengan `r` tidak akan berjalan dengan benar. Jadi, bagaimana Rust menentukan bahwa kode ini tidak valid? Ia menggunakan borrow checker.

### Borrow Checker

Compiler Rust memiliki _borrow checker_ yang membandingkan scope untuk menentukan apakah semua borrow valid. Listing 10-17 menunjukkan kode yang sama dengan Listing 10-16 tetapi dengan anotasi yang menunjukkan lifetime dari variable-variable tersebut.

<Listing number="10-17" caption="Anotasi lifetime dari `r` dan `x`, masing-masing dinamai `'a` dan `'b`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-17/src/main.rs}}
```

</Listing>

Di sini, kita telah memberi anotasi lifetime dari `r` dengan `'a` dan lifetime dari `x` dengan `'b`. Seperti yang bisa kamu lihat, blok `'b` di dalam jauh lebih kecil daripada blok lifetime `'a` di luar. Saat compile, Rust membandingkan ukuran kedua lifetime tersebut dan melihat bahwa `r` memiliki lifetime `'a` tetapi mereferensikan memori dengan lifetime `'b`. Program ditolak karena `'b` lebih pendek daripada `'a`: Subjek dari reference tidak hidup selama reference-nya.

Listing 10-18 memperbaiki kode sehingga tidak memiliki dangling reference dan bisa compile tanpa error.

<Listing number="10-18" caption="Reference yang valid karena data memiliki lifetime yang lebih panjang daripada reference-nya">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-18/src/main.rs}}
```

</Listing>

Di sini, `x` memiliki lifetime `'b`, yang dalam kasus ini lebih besar daripada `'a`. Ini berarti `r` bisa mereferensikan `x` karena Rust tahu bahwa reference di `r` akan selalu valid selama `x` valid.

Sekarang kamu sudah tahu di mana lifetime dari reference berada dan bagaimana Rust menganalisis lifetime untuk memastikan reference selalu valid, mari kita jelajahi generic lifetime di parameter function dan return value.

### Generic Lifetime di Function

Kita akan menulis sebuah function yang mengembalikan string slice yang lebih panjang dari dua string slice. Function ini akan menerima dua string slice dan mengembalikan satu string slice. Setelah kita mengimplementasikan function `longest`, kode di Listing 10-19 seharusnya mencetak `The longest string is abcd`.

<Listing number="10-19" file-name="src/main.rs" caption="Sebuah function `main` yang memanggil function `longest` untuk menemukan yang lebih panjang dari dua string slice">

```rust,ignore
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-19/src/main.rs}}
```

</Listing>

Perhatikan bahwa kita ingin function menerima string slice, yang merupakan reference, bukan string, karena kita tidak ingin function `longest` mengambil ownership dari parameter-nya. Rujuk ke [“String Slices as Parameters”][string-slices-as-parameters]<!-- ignore --> di Bab 4 untuk pembahasan lebih lanjut tentang mengapa parameter yang kita gunakan di Listing 10-19 adalah yang kita inginkan.

Jika kita mencoba mengimplementasikan function `longest` seperti yang ditunjukkan di Listing 10-20, ia tidak akan compile.

<Listing number="10-20" file-name="src/main.rs" caption="Sebuah implementasi function `longest` yang mengembalikan yang lebih panjang dari dua string slice tetapi belum bisa compile">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/src/main.rs:here}}
```

</Listing>

Sebagai gantinya, kita mendapatkan error berikut yang membahas tentang lifetime:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-20/output.txt}}
```

Teks bantuan mengungkapkan bahwa tipe return memerlukan parameter generic lifetime karena Rust tidak bisa menentukan apakah reference yang dikembalikan mereferensikan `x` atau `y`. Sebenarnya, kita juga tidak tahu, karena blok `if` di body function ini mengembalikan reference ke `x` dan blok `else` mengembalikan reference ke `y`!

Ketika kita mendefinisikan function ini, kita tidak tahu nilai konkret yang akan diteruskan ke function ini, jadi kita tidak tahu apakah kasus `if` atau kasus `else` yang akan dieksekusi. Kita juga tidak tahu lifetime konkret dari reference yang akan diteruskan, jadi kita tidak bisa melihat scope seperti yang kita lakukan di Listing 10-17 dan 10-18 untuk menentukan apakah reference yang kita kembalikan akan selalu valid. Borrow checker juga tidak bisa menentukan ini, karena ia tidak tahu bagaimana lifetime `x` dan `y` berhubungan dengan lifetime dari return value. Untuk memperbaiki error ini, kita akan menambahkan parameter generic lifetime yang mendefinisikan hubungan antara reference-reference tersebut sehingga borrow checker bisa melakukan analisisnya.

### Sintaks Anotasi Lifetime

Anotasi lifetime tidak mengubah berapa lama reference mana pun hidup. Sebaliknya, mereka mendeskripsikan hubungan lifetime dari beberapa reference satu sama lain tanpa memengaruhi lifetime-nya. Sama seperti function bisa menerima tipe apa pun ketika signature-nya menentukan parameter generic type, function bisa menerima reference dengan lifetime apa pun dengan menentukan parameter generic lifetime.

Anotasi lifetime memiliki sintaks yang sedikit tidak biasa: Nama parameter lifetime harus dimulai dengan apostrof (`'`) dan biasanya semuanya huruf kecil dan sangat pendek, seperti generic type. Kebanyakan orang menggunakan nama `'a` untuk anotasi lifetime pertama. Kita menempatkan anotasi parameter lifetime setelah `&` dari sebuah reference, menggunakan spasi untuk memisahkan anotasi dari tipe reference-nya.

Berikut beberapa contoh—reference ke `i32` tanpa parameter lifetime, reference ke `i32` yang memiliki parameter lifetime bernama `'a`, dan mutable reference ke `i32` yang juga memiliki lifetime `'a`:

```rust,ignore
&i32        // a reference
&'a i32     // a reference with an explicit lifetime
&'a mut i32 // a mutable reference with an explicit lifetime
```

Satu anotasi lifetime saja tidak memiliki banyak makna, karena anotasi tersebut dimaksudkan untuk memberi tahu Rust bagaimana parameter generic lifetime dari beberapa reference saling berhubungan. Mari kita periksa bagaimana anotasi lifetime saling berhubungan dalam konteks function `longest`.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-function-signatures"></a>

### Di Signature Function

Untuk menggunakan anotasi lifetime di signature function, kita perlu mendeklarasikan parameter generic lifetime di dalam kurung sudut antara nama function dan daftar parameter, sama seperti yang kita lakukan dengan parameter generic type.

Kita ingin signature mengekspresikan batasan berikut: Reference yang dikembalikan akan valid selama kedua parameter valid. Ini adalah hubungan antara lifetime parameter dan return value. Kita akan menamai lifetime-nya `'a` lalu menambahkannya ke setiap reference, seperti yang ditunjukkan di Listing 10-21.

<Listing number="10-21" file-name="src/main.rs" caption="Definisi function `longest` yang menentukan bahwa semua reference di signature harus memiliki lifetime `'a` yang sama">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-21/src/main.rs:here}}
```

</Listing>

Kode ini seharusnya compile dan menghasilkan hasil yang kita inginkan ketika kita menggunakannya dengan function `main` di Listing 10-19.

Signature function sekarang memberi tahu Rust bahwa untuk suatu lifetime `'a`, function menerima dua parameter, yang keduanya adalah string slice yang hidup setidaknya selama lifetime `'a`. Signature function juga memberi tahu Rust bahwa string slice yang dikembalikan dari function akan hidup setidaknya selama lifetime `'a`. Dalam praktiknya, ini berarti bahwa lifetime dari reference yang dikembalikan oleh function `longest` sama dengan yang lebih kecil dari lifetime nilai-nilai yang direferensikan oleh argumen function. Hubungan inilah yang kita ingin Rust gunakan ketika menganalisis kode ini.

Ingat, ketika kita menentukan parameter lifetime di signature function ini, kita tidak mengubah lifetime dari nilai apa pun yang diteruskan atau dikembalikan. Sebaliknya, kita menentukan bahwa borrow checker harus menolak nilai apa pun yang tidak mematuhi batasan-batasan ini. Perhatikan bahwa function `longest` tidak perlu tahu persis berapa lama `x` dan `y` akan hidup, hanya bahwa beberapa scope bisa disubstitusikan untuk `'a` yang akan memenuhi signature ini.

Ketika memberi anotasi lifetime di function, anotasi tersebut masuk ke signature function, bukan ke body function. Anotasi lifetime menjadi bagian dari kontrak function, sama seperti tipe di signature. Memiliki signature function yang berisi kontrak lifetime berarti analisis yang dilakukan compiler Rust bisa lebih sederhana. Jika ada masalah dengan cara sebuah function dianotasi atau cara ia dipanggil, error compiler bisa menunjuk ke bagian kode kita dan batasan-batasannya dengan lebih tepat. Jika sebaliknya, compiler Rust membuat lebih banyak inferensi tentang apa yang kita maksudkan untuk hubungan lifetime-nya, compiler mungkin hanya bisa menunjuk ke penggunaan kode kita yang jauh dari penyebab masalahnya.

Ketika kita meneruskan reference konkret ke `longest`, lifetime konkret yang disubstitusikan untuk `'a` adalah bagian dari scope `x` yang tumpang tindih dengan scope `y`. Dengan kata lain, generic lifetime `'a` akan mendapatkan lifetime konkret yang sama dengan yang lebih kecil dari lifetime `x` dan `y`. Karena kita telah memberi anotasi reference yang dikembalikan dengan parameter lifetime `'a` yang sama, reference yang dikembalikan juga akan valid selama yang lebih kecil dari lifetime `x` dan `y`.

Mari kita lihat bagaimana anotasi lifetime membatasi function `longest` dengan meneruskan reference yang memiliki lifetime konkret berbeda. Listing 10-22 adalah contoh yang lugas.

<Listing number="10-22" file-name="src/main.rs" caption="Menggunakan function `longest` dengan reference ke nilai `String` yang memiliki lifetime konkret berbeda">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-22/src/main.rs:here}}
```

</Listing>

Dalam contoh ini, `string1` valid sampai akhir outer scope, `string2` valid sampai akhir inner scope, dan `result` mereferensikan sesuatu yang valid sampai akhir inner scope. Jalankan kode ini dan kamu akan melihat bahwa borrow checker menyetujuinya; ia akan compile dan mencetak `The longest string is long string is long`.

Selanjutnya, mari kita coba contoh yang menunjukkan bahwa lifetime dari reference di `result` haruslah lifetime yang lebih kecil dari kedua argumen. Kita akan memindahkan deklarasi variable `result` ke luar inner scope tetapi membiarkan penetapan nilai ke variable `result` di dalam scope dengan `string2`. Kemudian, kita akan memindahkan `println!` yang menggunakan `result` ke luar inner scope, setelah inner scope berakhir. Kode di Listing 10-23 tidak akan compile.

<Listing number="10-23" file-name="src/main.rs" caption="Mencoba menggunakan `result` setelah `string2` keluar dari scope">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/src/main.rs:here}}
```

</Listing>

Ketika kita mencoba mengompilasi kode ini, kita mendapatkan error ini:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-23/output.txt}}
```

Error menunjukkan bahwa agar `result` valid untuk statement `println!`, `string2` perlu valid sampai akhir outer scope. Rust tahu ini karena kita memberi anotasi lifetime dari parameter function dan return value menggunakan parameter lifetime `'a` yang sama.

Sebagai manusia, kita bisa melihat kode ini dan melihat bahwa `string1` lebih panjang daripada `string2`, dan oleh karena itu, `result` akan berisi reference ke `string1`. Karena `string1` belum keluar dari scope, reference ke `string1` akan tetap valid untuk statement `println!`. Namun, compiler tidak bisa melihat bahwa reference tersebut valid dalam kasus ini. Kita telah memberi tahu Rust bahwa lifetime dari reference yang dikembalikan oleh function `longest` sama dengan yang lebih kecil dari lifetime reference yang diteruskan. Oleh karena itu, borrow checker tidak mengizinkan kode di Listing 10-23 karena kemungkinan memiliki reference yang tidak valid.

Cobalah merancang lebih banyak eksperimen yang memvariasikan nilai dan lifetime dari reference yang diteruskan ke function `longest` dan bagaimana reference yang dikembalikan digunakan. Buat hipotesis tentang apakah eksperimenmu akan lolos borrow checker sebelum kamu compile; lalu, periksa apakah kamu benar!

<!-- Old headings. Do not remove or links may break. -->

<a id="thinking-in-terms-of-lifetimes"></a>

### Hubungan

Cara kamu perlu menentukan parameter lifetime bergantung pada apa yang dilakukan function-mu. Misalnya, jika kita mengubah implementasi function `longest` untuk selalu mengembalikan parameter pertama alih-alih string slice yang lebih panjang, kita tidak perlu menentukan lifetime pada parameter `y`. Kode berikut akan compile:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-08-only-one-reference-with-lifetime/src/main.rs:here}}
```

</Listing>

Kita telah menentukan parameter lifetime `'a` untuk parameter `x` dan tipe return, tetapi tidak untuk parameter `y`, karena lifetime `y` tidak memiliki hubungan apa pun dengan lifetime `x` atau return value.

Ketika mengembalikan reference dari sebuah function, parameter lifetime untuk tipe return perlu cocok dengan parameter lifetime untuk salah satu parameter. Jika reference yang dikembalikan _tidak_ mereferensikan salah satu parameter, ia harus mereferensikan nilai yang dibuat di dalam function ini. Namun, ini akan menjadi dangling reference karena nilai tersebut akan keluar dari scope di akhir function. Perhatikan upaya implementasi function `longest` berikut yang tidak akan compile:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/src/main.rs:here}}
```

</Listing>

Di sini, meskipun kita telah menentukan parameter lifetime `'a` untuk tipe return, implementasi ini akan gagal compile karena lifetime return value sama sekali tidak berhubungan dengan lifetime parameter. Berikut pesan error yang kita dapatkan:

```console
{{#include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-09-unrelated-lifetime/output.txt}}
```

Masalahnya adalah `result` keluar dari scope dan dibersihkan di akhir function `longest`. Kita juga mencoba mengembalikan reference ke `result` dari function. Tidak ada cara kita bisa menentukan parameter lifetime yang akan mengubah dangling reference tersebut, dan Rust tidak akan membiarkan kita membuat dangling reference. Dalam kasus ini, perbaikan terbaik adalah mengembalikan tipe data yang dimiliki (owned) alih-alih reference sehingga function pemanggil kemudian bertanggung jawab untuk membersihkan nilainya.

Pada akhirnya, sintaks lifetime adalah tentang menghubungkan lifetime berbagai parameter dan return value dari function. Setelah terhubung, Rust memiliki cukup informasi untuk mengizinkan operasi yang aman terhadap memori dan melarang operasi yang akan membuat dangling pointer atau melanggar keamanan memori.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-struct-definitions"></a>

### Di Definisi Struct

Sejauh ini, struct yang kita definisikan semuanya menyimpan tipe yang dimiliki (owned). Kita bisa mendefinisikan struct untuk menyimpan reference, tetapi dalam kasus itu, kita perlu menambahkan anotasi lifetime pada setiap reference di definisi struct. Listing 10-24 memiliki struct bernama `ImportantExcerpt` yang menyimpan string slice.

<Listing number="10-24" file-name="src/main.rs" caption="Sebuah struct yang menyimpan reference, memerlukan anotasi lifetime">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-24/src/main.rs}}
```

</Listing>

Struct ini memiliki satu field `part` yang menyimpan string slice, yang merupakan reference. Seperti halnya generic data type, kita mendeklarasikan nama parameter generic lifetime di dalam kurung sudut setelah nama struct sehingga kita bisa menggunakan parameter lifetime di body definisi struct. Anotasi ini berarti sebuah instance `ImportantExcerpt` tidak bisa hidup lebih lama daripada reference yang disimpannya di field `part`-nya.

Function `main` di sini membuat instance struct `ImportantExcerpt` yang menyimpan reference ke kalimat pertama dari `String` yang dimiliki oleh variable `novel`. Data di `novel` sudah ada sebelum instance `ImportantExcerpt` dibuat. Selain itu, `novel` tidak keluar dari scope sampai setelah `ImportantExcerpt` keluar dari scope, jadi reference di instance `ImportantExcerpt` valid.

### Lifetime Elision

Kamu telah mempelajari bahwa setiap reference memiliki lifetime dan bahwa kamu perlu menentukan parameter lifetime untuk function atau struct yang menggunakan reference. Namun, kita memiliki function di Listing 4-9, yang ditunjukkan lagi di Listing 10-25, yang compile tanpa anotasi lifetime.

<Listing number="10-25" file-name="src/lib.rs" caption="Sebuah function yang kita definisikan di Listing 4-9 yang compile tanpa anotasi lifetime, meskipun parameter dan tipe return-nya adalah reference">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-25/src/main.rs:here}}
```

</Listing>

Alasan function ini compile tanpa anotasi lifetime bersifat historis: Pada versi awal (pra-1.0) Rust, kode ini tidak akan compile, karena setiap reference memerlukan lifetime eksplisit. Pada saat itu, signature function akan ditulis seperti ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Setelah menulis banyak kode Rust, tim Rust menemukan bahwa programmer Rust memasukkan anotasi lifetime yang sama berulang-ulang dalam situasi tertentu. Situasi-situasi ini dapat diprediksi dan mengikuti beberapa pola deterministik. Para pengembang memprogram pola-pola ini ke dalam kode compiler sehingga borrow checker bisa menginferensi lifetime dalam situasi-situasi ini dan tidak perlu anotasi eksplisit.

Bagian sejarah Rust ini relevan karena mungkin saja lebih banyak pola deterministik akan muncul dan ditambahkan ke compiler. Di masa depan, bahkan lebih sedikit anotasi lifetime yang mungkin diperlukan.

Pola yang diprogram ke dalam analisis reference Rust disebut _aturan lifetime elision_. Ini bukan aturan yang harus diikuti programmer; ini adalah sekumpulan kasus tertentu yang akan dipertimbangkan compiler, dan jika kodemu cocok dengan kasus-kasus ini, kamu tidak perlu menulis lifetime secara eksplisit.

Aturan elision tidak memberikan inferensi penuh. Jika masih ada ambiguitas tentang lifetime apa yang dimiliki reference setelah Rust menerapkan aturan-aturan tersebut, compiler tidak akan menebak apa lifetime dari reference yang tersisa. Alih-alih menebak, compiler akan memberimu error yang bisa kamu selesaikan dengan menambahkan anotasi lifetime.

Lifetime pada parameter function atau method disebut _input lifetime_, dan lifetime pada return value disebut _output lifetime_.

Compiler menggunakan tiga aturan untuk menentukan lifetime dari reference ketika tidak ada anotasi eksplisit. Aturan pertama berlaku untuk input lifetime, dan aturan kedua dan ketiga berlaku untuk output lifetime. Jika compiler sampai ke akhir ketiga aturan dan masih ada reference yang lifetime-nya tidak bisa ia tentukan, compiler akan berhenti dengan error. Aturan-aturan ini berlaku untuk definisi `fn` serta blok `impl`.

Aturan pertama adalah compiler menetapkan parameter lifetime ke setiap parameter yang merupakan reference. Dengan kata lain, function dengan satu parameter mendapatkan satu parameter lifetime: `fn foo<'a>(x: &'a i32)`; function dengan dua parameter mendapatkan dua parameter lifetime terpisah: `fn foo<'a, 'b>(x: &'a i32, y: &'b i32)`; dan seterusnya.

Aturan kedua adalah, jika ada tepat satu parameter input lifetime, lifetime tersebut ditetapkan ke semua parameter output lifetime: `fn foo<'a>(x: &'a i32) -> &'a i32`.

Aturan ketiga adalah, jika ada beberapa parameter input lifetime, tetapi salah satunya adalah `&self` atau `&mut self` karena ini adalah method, lifetime dari `self` ditetapkan ke semua parameter output lifetime. Aturan ketiga ini membuat method jauh lebih enak dibaca dan ditulis karena lebih sedikit simbol yang diperlukan.

Mari kita berpura-pura menjadi compiler. Kita akan menerapkan aturan-aturan ini untuk menentukan lifetime dari reference di signature function `first_word` di Listing 10-25. Signature dimulai tanpa lifetime apa pun yang terkait dengan reference:

```rust,ignore
fn first_word(s: &str) -> &str {
```

Kemudian, compiler menerapkan aturan pertama, yang menentukan bahwa setiap parameter mendapatkan lifetime-nya sendiri. Kita akan menyebutnya `'a` seperti biasa, jadi sekarang signature-nya menjadi seperti ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &str {
```

Aturan kedua berlaku karena ada tepat satu input lifetime. Aturan kedua menentukan bahwa lifetime dari satu parameter input ditetapkan ke output lifetime, jadi signature-nya sekarang menjadi seperti ini:

```rust,ignore
fn first_word<'a>(s: &'a str) -> &'a str {
```

Sekarang semua reference di signature function ini memiliki lifetime, dan compiler bisa melanjutkan analisisnya tanpa memerlukan programmer untuk memberi anotasi lifetime di signature function ini.

Mari kita lihat contoh lain, kali ini menggunakan function `longest` yang tidak memiliki parameter lifetime ketika kita mulai mengerjakannya di Listing 10-20:

```rust,ignore
fn longest(x: &str, y: &str) -> &str {
```

Mari kita terapkan aturan pertama: Setiap parameter mendapatkan lifetime-nya sendiri. Kali ini kita memiliki dua parameter alih-alih satu, jadi kita memiliki dua lifetime:

```rust,ignore
fn longest<'a, 'b>(x: &'a str, y: &'b str) -> &str {
```

Kamu bisa melihat bahwa aturan kedua tidak berlaku, karena ada lebih dari satu input lifetime. Aturan ketiga juga tidak berlaku, karena `longest` adalah function bukan method, jadi tidak ada parameter yang merupakan `self`. Setelah melalui ketiga aturan, kita masih belum menentukan apa lifetime dari tipe return. Inilah mengapa kita mendapatkan error saat mencoba mengompilasi kode di Listing 10-20: Compiler telah melalui aturan lifetime elision tetapi masih tidak bisa menentukan semua lifetime dari reference di signature.

Karena aturan ketiga benar-benar hanya berlaku di signature method, kita akan melihat lifetime dalam konteks itu selanjutnya untuk melihat mengapa aturan ketiga berarti kita tidak perlu sering memberi anotasi lifetime di signature method.

<!-- Old headings. Do not remove or links may break. -->

<a id="lifetime-annotations-in-method-definitions"></a>

### Di Definisi Method

Ketika kita mengimplementasikan method pada struct dengan lifetime, kita menggunakan sintaks yang sama dengan parameter generic type, seperti yang ditunjukkan di Listing 10-11. Di mana kita mendeklarasikan dan menggunakan parameter lifetime bergantung pada apakah mereka berhubungan dengan field struct atau parameter method dan return value.

Nama lifetime untuk field struct selalu perlu dideklarasikan setelah keyword `impl` lalu digunakan setelah nama struct karena lifetime tersebut adalah bagian dari tipe struct.

Di signature method di dalam blok `impl`, reference mungkin terikat pada lifetime reference di field struct, atau mungkin independen. Selain itu, aturan lifetime elision sering membuat anotasi lifetime tidak diperlukan di signature method. Mari kita lihat beberapa contoh menggunakan struct bernama `ImportantExcerpt` yang kita definisikan di Listing 10-24.

Pertama, kita akan menggunakan method bernama `level` yang satu-satunya parameter adalah reference ke `self` dan return value-nya adalah `i32`, yang bukan reference ke apa pun:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:1st}}
```

Deklarasi parameter lifetime setelah `impl` dan penggunaannya setelah nama tipe diperlukan, tetapi karena aturan elision pertama, kita tidak diwajibkan memberi anotasi lifetime dari reference ke `self`.

Berikut contoh di mana aturan lifetime elision ketiga berlaku:

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-10-lifetimes-on-methods/src/main.rs:3rd}}
```

Ada dua input lifetime, jadi Rust menerapkan aturan lifetime elision pertama dan memberikan `&self` dan `announcement` lifetime-nya masing-masing. Kemudian, karena salah satu parameter adalah `&self`, tipe return mendapatkan lifetime dari `&self`, dan semua lifetime telah diperhitungkan.

### Lifetime Statis

Satu lifetime khusus yang perlu kita bahas adalah `'static`, yang menunjukkan bahwa reference yang terpengaruh _bisa_ hidup selama seluruh durasi program. Semua string literal memiliki lifetime `'static`, yang bisa kita anotasi sebagai berikut:

```rust
let s: &'static str = "I have a static lifetime.";
```

Teks string ini disimpan langsung di binary program, yang selalu tersedia. Oleh karena itu, lifetime dari semua string literal adalah `'static`.

Kamu mungkin melihat saran di pesan error untuk menggunakan lifetime `'static`. Tetapi sebelum menentukan `'static` sebagai lifetime untuk sebuah reference, pikirkan apakah reference yang kamu miliki benar-benar hidup selama seluruh lifetime programmu, dan apakah kamu menginginkannya. Sebagian besar waktu, pesan error yang menyarankan lifetime `'static` berasal dari upaya membuat dangling reference atau ketidakcocokan lifetime yang tersedia. Dalam kasus seperti itu, solusinya adalah memperbaiki masalah tersebut, bukan menentukan lifetime `'static`.

<!-- Old headings. Do not remove or links may break. -->

<a id="generic-type-parameters-trait-bounds-and-lifetimes-together"></a>

## Generic Type Parameters, Trait Bounds, dan Lifetime

Mari kita lihat sekilas sintaks untuk menentukan generic type parameter, trait bound, dan lifetime sekaligus dalam satu function!

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/no-listing-11-generics-traits-and-lifetimes/src/main.rs:here}}
```

Ini adalah function `longest` dari Listing 10-21 yang mengembalikan yang lebih panjang dari dua string slice. Tapi sekarang ia punya parameter tambahan bernama `ann` dengan generic type `T`, yang bisa diisi oleh tipe apa pun yang mengimplementasikan trait `Display` seperti yang ditentukan oleh klausa `where`. Parameter tambahan ini akan dicetak menggunakan `{}`, itulah sebabnya trait bound `Display` diperlukan. Karena lifetime adalah sejenis generic, deklarasi lifetime parameter `'a` dan generic type parameter `T` diletakkan dalam daftar yang sama di dalam kurung sudut setelah nama function.

## Ringkasan

Banyak sekali yang kita bahas di bab ini! Sekarang setelah kamu tahu tentang generic type parameter, trait dan trait bound, serta generic lifetime parameter, kamu siap menulis kode tanpa pengulangan yang bekerja di berbagai situasi berbeda. Generic type parameter memungkinkanmu menerapkan kode ke tipe yang berbeda. Trait dan trait bound memastikan bahwa meskipun tipenya generic, mereka akan memiliki perilaku yang dibutuhkan kode. Kamu telah mempelajari cara menggunakan lifetime annotation untuk memastikan bahwa kode yang fleksibel ini tidak akan memiliki dangling reference. Dan semua analisis ini terjadi saat compile time, yang tidak memengaruhi performa runtime!

Percaya atau tidak, masih banyak yang bisa dipelajari tentang topik yang kita bahas di bab ini: Bab 18 membahas trait object, yang merupakan cara lain untuk menggunakan trait. Ada juga skenario yang lebih kompleks melibatkan lifetime annotation yang hanya kamu butuhkan dalam skenario sangat lanjutan; untuk itu, kamu sebaiknya membaca [Rust Reference][reference]. Tapi selanjutnya, kamu akan mempelajari cara menulis test di Rust supaya kamu bisa memastikan kodemu bekerja sebagaimana mestinya.

[references-and-borrowing]: ch04-02-references-and-borrowing.html#references-and-borrowing
[string-slices-as-parameters]: ch04-03-slices.html#string-slices-as-parameters
[reference]: ../reference/trait-bounds.html
