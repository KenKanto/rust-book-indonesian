## Unsafe Rust

Semua kode yang kita bahas sejauh ini memiliki jaminan keamanan memori Rust yang ditegakkan saat compile time. Namun, Rust memiliki bahasa kedua yang tersembunyi di dalamnya yang tidak menegakkan jaminan keamanan memori ini: namanya _unsafe Rust_ dan bekerja persis seperti Rust biasa tetapi memberi kita kekuatan super tambahan.

Unsafe Rust ada karena, secara alami, static analysis bersifat konservatif. Ketika compiler mencoba menentukan apakah kode mematuhi jaminan atau tidak, lebih baik menolak beberapa program yang valid daripada menerima beberapa program yang tidak valid. Meskipun kode _mungkin_ baik-baik saja, jika compiler Rust tidak memiliki cukup informasi untuk yakin, ia akan menolak kode tersebut. Dalam kasus ini, kamu dapat menggunakan unsafe code untuk memberi tahu compiler, "Percayalah, aku tahu apa yang aku lakukan." Namun, perlu diingat bahwa kamu menggunakan unsafe Rust dengan risiko sendiri: Jika kamu menggunakan unsafe code secara tidak benar, masalah dapat terjadi karena ketidakamanan memori, seperti dereferencing null pointer.

Alasan lain Rust memiliki alter ego unsafe adalah bahwa perangkat keras komputer yang mendasarinya secara inheren tidak aman. Jika Rust tidak mengizinkanmu melakukan operasi unsafe, kamu tidak dapat melakukan tugas-tugas tertentu. Rust perlu mengizinkanmu melakukan pemrograman sistem tingkat rendah, seperti berinteraksi langsung dengan sistem operasi atau bahkan menulis sistem operasi sendiri. Bekerja dengan pemrograman sistem tingkat rendah adalah salah satu tujuan bahasa ini. Mari kita jelajahi apa yang dapat kita lakukan dengan unsafe Rust dan bagaimana melakukannya.

<!-- Old headings. Do not remove or links may break. -->

<a id="unsafe-superpowers"></a>

### Melakukan Kekuatan Super Unsafe

Untuk beralih ke unsafe Rust, gunakan keyword `unsafe` lalu mulai blok baru yang berisi unsafe code. Kamu dapat melakukan lima tindakan di unsafe Rust yang tidak dapat kamu lakukan di safe Rust, yang kita sebut _unsafe superpowers_. Kekuatan super tersebut meliputi kemampuan untuk:

1. Dereference raw pointer.
1. Memanggil unsafe function atau method.
1. Mengakses atau memodifikasi mutable static variable.
1. Mengimplementasikan unsafe trait.
1. Mengakses field dari `union`.

Penting untuk dipahami bahwa `unsafe` tidak mematikan borrow checker atau menonaktifkan pemeriksaan keamanan Rust lainnya: Jika kamu menggunakan reference dalam unsafe code, itu tetap akan diperiksa. Keyword `unsafe` hanya memberimu akses ke lima fitur ini yang kemudian tidak diperiksa oleh compiler untuk keamanan memori. Kamu tetap mendapatkan tingkat keamanan tertentu di dalam blok unsafe.

Selain itu, `unsafe` tidak berarti kode di dalam blok tersebut pasti berbahaya atau pasti memiliki masalah keamanan memori: Maksudnya adalah sebagai programmer, kamu akan memastikan bahwa kode di dalam blok `unsafe` akan mengakses memori dengan cara yang valid.

Manusia bisa salah dan kesalahan akan terjadi, tetapi dengan mewajibkan lima operasi unsafe ini berada di dalam blok yang dianotasi dengan `unsafe`, kamu akan tahu bahwa setiap error terkait keamanan memori harus berada di dalam blok `unsafe`. Jaga blok `unsafe` tetap kecil; kamu akan berterima kasih nanti ketika kamu menyelidiki bug memori.

Untuk mengisolasi unsafe code sebisa mungkin, yang terbaik adalah membungkus kode tersebut dalam abstraksi yang aman dan menyediakan API yang aman, yang akan kita bahas nanti di bab ini ketika kita memeriksa unsafe function dan method. Bagian-bagian dari standard library diimplementasikan sebagai abstraksi aman atas unsafe code yang telah diaudit. Membungkus unsafe code dalam abstraksi yang aman mencegah penggunaan `unsafe` bocor ke semua tempat di mana kamu atau penggunamu mungkin ingin menggunakan fungsionalitas yang diimplementasikan dengan unsafe code, karena menggunakan abstraksi yang aman itu aman.

Mari kita lihat masing-masing dari lima kekuatan super unsafe secara bergantian. Kita juga akan melihat beberapa abstraksi yang menyediakan antarmuka aman ke unsafe code.

### Dereferencing Raw Pointer

Di Bab 4, di bagian [“Dangling References”][dangling-references]<!-- ignore
-->, kita menyebutkan bahwa compiler memastikan reference selalu valid. Unsafe Rust memiliki dua tipe baru yang disebut _raw pointers_ yang mirip dengan reference. Seperti halnya reference, raw pointer bisa immutable atau mutable dan ditulis sebagai `*const T` dan `*mut T`, masing-masing. Tanda bintang bukanlah operator dereference; itu adalah bagian dari nama tipe. Dalam konteks raw pointer, _immutable_ berarti pointer tidak dapat langsung di-assign setelah di-dereference.

Berbeda dari reference dan smart pointer, raw pointer:

- Diizinkan mengabaikan aturan borrowing dengan memiliki pointer immutable dan mutable sekaligus atau beberapa pointer mutable ke lokasi yang sama
- Tidak dijamin menunjuk ke memori yang valid
- Diizinkan bernilai null
- Tidak mengimplementasikan pembersihan otomatis apa pun

Dengan memilih keluar dari penegakan jaminan ini oleh Rust, kamu dapat melepaskan keamanan yang terjamin sebagai gantinya performa yang lebih besar atau kemampuan untuk berinteraksi dengan bahasa atau perangkat keras lain di mana jaminan Rust tidak berlaku.

Listing 20-1 menunjukkan cara membuat raw pointer immutable dan mutable.

<Listing number="20-1" caption="Creating raw pointers with the raw borrow operators">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-01/src/main.rs:here}}
```

</Listing>

Perhatikan bahwa kita tidak menyertakan keyword `unsafe` dalam kode ini. Kita dapat membuat raw pointer dalam safe code; kita hanya tidak dapat melakukan dereference raw pointer di luar blok unsafe, seperti yang akan kamu lihat sebentar lagi.

Kita telah membuat raw pointer dengan menggunakan operator raw borrow: `&raw const num` membuat raw pointer immutable `*const i32`, dan `&raw mut num` membuat raw pointer mutable `*mut i32`. Karena kita membuatnya langsung dari variabel lokal, kita tahu raw pointer khusus ini valid, tetapi kita tidak dapat membuat asumsi itu tentang sembarang raw pointer.

Untuk mendemonstrasikan ini, selanjutnya kita akan membuat raw pointer yang validitasnya tidak dapat kita pastikan, menggunakan keyword `as` untuk melakukan cast pada nilai alih-alih menggunakan operator raw borrow. Listing 20-2 menunjukkan cara membuat raw pointer ke lokasi sembarang di memori. Mencoba menggunakan memori sembarang adalah undefined: Mungkin ada data di alamat itu atau mungkin tidak, compiler mungkin mengoptimalkan kode sehingga tidak ada akses memori, atau program mungkin berhenti dengan segmentation fault. Biasanya, tidak ada alasan baik untuk menulis kode seperti ini, terutama dalam kasus di mana kamu dapat menggunakan operator raw borrow sebagai gantinya, tetapi itu mungkin dilakukan.

<Listing number="20-2" caption="Creating a raw pointer to an arbitrary memory address">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-02/src/main.rs:here}}
```

</Listing>

Ingat bahwa kita dapat membuat raw pointer dalam safe code, tetapi kita tidak dapat melakukan dereference raw pointer dan membaca data yang ditunjuk. Di Listing 20-3, kita menggunakan operator dereference `*` pada raw pointer yang memerlukan blok `unsafe`.

<Listing number="20-3" caption="Dereferencing raw pointers within an `unsafe` block">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-03/src/main.rs:here}}
```

</Listing>

Membuat pointer tidak berbahaya; hanya ketika kita mencoba mengakses nilai yang ditunjuknya kita mungkin berakhir berurusan dengan nilai yang tidak valid.

Perhatikan juga bahwa di Listing 20-1 dan 20-3, kita membuat raw pointer `*const i32` dan `*mut i32` yang keduanya menunjuk ke lokasi memori yang sama, tempat `num` disimpan. Jika kita sebaliknya mencoba membuat reference immutable dan mutable ke `num`, kode tidak akan ter-compile karena aturan ownership Rust tidak mengizinkan reference mutable pada saat yang sama dengan reference immutable mana pun. Dengan raw pointer, kita dapat membuat pointer mutable dan pointer immutable ke lokasi yang sama dan mengubah data melalui pointer mutable, berpotensi menciptakan data race. Hati-hati!

Dengan semua bahaya ini, mengapa kamu pernah menggunakan raw pointer? Salah satu kasus penggunaan utama adalah ketika berinteraksi dengan kode C, seperti yang akan kamu lihat di bagian berikutnya. Kasus lain adalah ketika membangun abstraksi aman yang tidak dipahami oleh borrow checker. Kita akan memperkenalkan unsafe function dan kemudian melihat contoh abstraksi aman yang menggunakan unsafe code.

### Memanggil Unsafe Function atau Method

Tipe operasi kedua yang dapat kamu lakukan dalam blok unsafe adalah memanggil unsafe function. Unsafe function dan method terlihat persis seperti function dan method biasa, tetapi mereka memiliki `unsafe` tambahan sebelum sisa definisinya. Keyword `unsafe` dalam konteks ini menunjukkan bahwa function memiliki persyaratan yang perlu kita penuhi ketika kita memanggil function ini, karena Rust tidak dapat menjamin kita telah memenuhi persyaratan tersebut. Dengan memanggil unsafe function di dalam blok `unsafe`, kita mengatakan bahwa kita telah membaca dokumentasi function ini dan kita bertanggung jawab untuk memenuhi kontrak function tersebut.

Berikut adalah unsafe function bernama `dangerous` yang tidak melakukan apa pun di body-nya:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-01-unsafe-fn/src/main.rs:here}}
```

Kita harus memanggil function `dangerous` di dalam blok `unsafe` terpisah. Jika kita mencoba memanggil `dangerous` tanpa blok `unsafe`, kita akan mendapatkan error:

```console
{{#include ../listings/ch20-advanced-features/output-only-01-missing-unsafe/output.txt}}
```

Dengan blok `unsafe`, kita menegaskan kepada Rust bahwa kita telah membaca dokumentasi function, kita memahami cara menggunakannya dengan benar, dan kita telah memverifikasi bahwa kita memenuhi kontrak function tersebut.

Untuk melakukan operasi unsafe di body function `unsafe`, kamu tetap perlu menggunakan blok `unsafe`, sama seperti di dalam function biasa, dan compiler akan memperingatkanmu jika kamu lupa. Ini membantu kita menjaga blok `unsafe` sekecil mungkin, karena operasi unsafe mungkin tidak diperlukan di seluruh body function.

#### Membuat Abstraksi Aman atas Unsafe Code

Hanya karena sebuah function berisi unsafe code bukan berarti kita perlu menandai seluruh function sebagai unsafe. Faktanya, membungkus unsafe code dalam function yang aman adalah abstraksi yang umum. Sebagai contoh, mari kita pelajari function `split_at_mut` dari standard library, yang memerlukan beberapa unsafe code. Kita akan menjelajahi bagaimana kita mungkin mengimplementasikannya. Method aman ini didefinisikan pada mutable slice: Ia mengambil satu slice dan menjadikannya dua dengan membagi slice pada indeks yang diberikan sebagai argumen. Listing 20-4 menunjukkan cara menggunakan `split_at_mut`.

<Listing number="20-4" caption="Using the safe `split_at_mut` function">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-04/src/main.rs:here}}
```

</Listing>

Kita tidak dapat mengimplementasikan function ini hanya menggunakan safe Rust. Upaya mungkin terlihat seperti Listing 20-5, yang tidak akan ter-compile. Untuk kesederhanaan, kita akan mengimplementasikan `split_at_mut` sebagai function bukan method dan hanya untuk slice nilai `i32` bukan untuk tipe generic `T`.

<Listing number="20-5" caption="An attempted implementation of `split_at_mut` using only safe Rust">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-05/src/main.rs:here}}
```

</Listing>

Function ini pertama-tama mendapatkan total panjang slice. Kemudian, ia menegaskan bahwa indeks yang diberikan sebagai parameter berada di dalam slice dengan memeriksa apakah itu kurang dari atau sama dengan panjangnya. Assertion berarti bahwa jika kita melewatkan indeks yang lebih besar dari panjang untuk membagi slice, function akan panic sebelum mencoba menggunakan indeks tersebut.

Kemudian, kita mengembalikan dua mutable slice dalam tuple: satu dari awal slice asli ke indeks `mid` dan yang lainnya dari `mid` ke akhir slice.

Ketika kita mencoba meng-compile kode di Listing 20-5, kita akan mendapatkan error:

```console
{{#include ../listings/ch20-advanced-features/listing-20-05/output.txt}}
```

Borrow checker Rust tidak dapat memahami bahwa kita meminjam bagian berbeda dari slice; ia hanya tahu bahwa kita meminjam dari slice yang sama dua kali. Meminjam bagian berbeda dari slice pada dasarnya baik-baik saja karena kedua slice tidak tumpang tindih, tetapi Rust tidak cukup pintar untuk mengetahui ini. Ketika kita tahu kode baik-baik saja, tetapi Rust tidak, saatnya meraih unsafe code.

Listing 20-6 menunjukkan cara menggunakan blok `unsafe`, raw pointer, dan beberapa panggilan ke unsafe function untuk membuat implementasi `split_at_mut` berfungsi.

<Listing number="20-6" caption="Using unsafe code in the implementation of the `split_at_mut` function">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-06/src/main.rs:here}}
```

</Listing>

Ingat dari bagian [“The Slice Type”][the-slice-type]<!-- ignore --> di Bab 4 bahwa slice adalah pointer ke beberapa data dan panjang slice. Kita menggunakan method `len` untuk mendapatkan panjang slice dan method `as_mut_ptr` untuk mengakses raw pointer dari slice. Dalam kasus ini, karena kita memiliki mutable slice ke nilai `i32`, `as_mut_ptr` mengembalikan raw pointer dengan tipe `*mut i32`, yang telah kita simpan dalam variabel `ptr`.

Kita mempertahankan assertion bahwa indeks `mid` berada di dalam slice. Kemudian, kita sampai ke unsafe code: Function `slice::from_raw_parts_mut` mengambil raw pointer dan panjang, dan membuat slice. Kita menggunakan function ini untuk membuat slice yang dimulai dari `ptr` dan panjangnya `mid` item. Kemudian, kita memanggil method `add` pada `ptr` dengan `mid` sebagai argumen untuk mendapatkan raw pointer yang dimulai dari `mid`, dan kita membuat slice menggunakan pointer itu dan jumlah item yang tersisa setelah `mid` sebagai panjangnya.

Function `slice::from_raw_parts_mut` tidak aman karena ia mengambil raw pointer dan harus mempercayai bahwa pointer ini valid. Method `add` pada raw pointer juga tidak aman karena ia harus mempercayai bahwa lokasi offset juga merupakan pointer yang valid. Oleh karena itu, kita harus menempatkan blok `unsafe` di sekitar panggilan kita ke `slice::from_raw_parts_mut` dan `add` agar kita dapat memanggilnya. Dengan melihat kode dan dengan menambahkan assertion bahwa `mid` harus kurang dari atau sama dengan `len`, kita dapat mengetahui bahwa semua raw pointer yang digunakan di dalam blok `unsafe` akan menjadi pointer valid ke data di dalam slice. Ini adalah penggunaan `unsafe` yang dapat diterima dan tepat.

Perhatikan bahwa kita tidak perlu menandai function `split_at_mut` yang dihasilkan sebagai `unsafe`, dan kita dapat memanggil function ini dari safe Rust. Kita telah membuat abstraksi aman untuk unsafe code dengan implementasi function yang menggunakan unsafe code dengan cara yang aman, karena ia hanya membuat pointer valid dari data yang dapat diakses oleh function ini.

Sebaliknya, penggunaan `slice::from_raw_parts_mut` di Listing 20-7 kemungkinan akan crash ketika slice digunakan. Kode ini mengambil lokasi memori sembarang dan membuat slice sepanjang 10.000 item.

<Listing number="20-7" caption="Creating a slice from an arbitrary memory location">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-07/src/main.rs:here}}
```

</Listing>

Kita tidak memiliki memori di lokasi sembarang ini, dan tidak ada jaminan bahwa slice yang dibuat kode ini berisi nilai `i32` yang valid. Mencoba menggunakan `values` seolah-olah itu slice yang valid menghasilkan undefined behavior.

#### Menggunakan `extern` Function untuk Memanggil Kode Eksternal

Terkadang kode Rust-mu mungkin perlu berinteraksi dengan kode yang ditulis dalam bahasa lain. Untuk ini, Rust memiliki keyword `extern` yang memfasilitasi pembuatan dan penggunaan _Foreign Function Interface (FFI)_, yang merupakan cara bagi bahasa pemrograman untuk mendefinisikan function dan memungkinkan bahasa pemrograman lain (asing) untuk memanggil function tersebut.

Listing 20-8 mendemonstrasikan cara menyiapkan integrasi dengan function `abs` dari standard library C. Function yang dideklarasikan di dalam blok `extern` umumnya tidak aman untuk dipanggil dari kode Rust, jadi blok `extern` juga harus ditandai `unsafe`. Alasannya adalah bahasa lain tidak menegakkan aturan dan jaminan Rust, dan Rust tidak dapat memeriksanya, sehingga tanggung jawab jatuh pada programmer untuk memastikan keamanan.

<Listing number="20-8" file-name="src/main.rs" caption="Declaring and calling an `extern` function defined in another language">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-08/src/main.rs}}
```

</Listing>

Di dalam blok `unsafe extern "C"`, kita mendaftar nama dan signature function eksternal dari bahasa lain yang ingin kita panggil. Bagian `"C"` mendefinisikan _application binary interface (ABI)_ mana yang digunakan function eksternal: ABI mendefinisikan cara memanggil function pada tingkat assembly. ABI `"C"` adalah yang paling umum dan mengikuti ABI bahasa pemrograman C. Informasi tentang semua ABI yang didukung Rust tersedia di [the Rust Reference][ABI].

Setiap item yang dideklarasikan di dalam blok `unsafe extern` secara implisit tidak aman. Namun, beberapa function FFI *memang* aman untuk dipanggil. Misalnya, function `abs` dari standard library C tidak memiliki pertimbangan keamanan memori apa pun, dan kita tahu itu dapat dipanggil dengan `i32` apa pun. Dalam kasus seperti ini, kita dapat menggunakan keyword `safe` untuk mengatakan bahwa function khusus ini aman untuk dipanggil meskipun berada di dalam blok `unsafe extern`. Setelah kita membuat perubahan itu, memanggilnya tidak lagi memerlukan blok `unsafe`, seperti yang ditunjukkan di Listing 20-9.

<Listing number="20-9" file-name="src/main.rs" caption="Explicitly marking a function as `safe` within an `unsafe extern` block and calling it safely">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-09/src/main.rs}}
```

</Listing>

Menandai function sebagai `safe` tidak secara inheren membuatnya aman! Sebaliknya, itu seperti janji yang kamu buat kepada Rust bahwa itu aman. Tetap menjadi tanggung jawabmu untuk memastikan janji itu ditepati!

#### Memanggil Function Rust dari Bahasa Lain

Kita juga dapat menggunakan `extern` untuk membuat antarmuka yang memungkinkan bahasa lain memanggil function Rust. Alih-alih membuat seluruh blok `extern`, kita menambahkan keyword `extern` dan menentukan ABI yang akan digunakan tepat sebelum keyword `fn` untuk function yang relevan. Kita juga perlu menambahkan anotasi `#[unsafe(no_mangle)]` untuk memberi tahu compiler Rust agar tidak melakukan mangle pada nama function ini. _Mangling_ adalah ketika compiler mengubah nama yang kita berikan ke function menjadi nama berbeda yang berisi lebih banyak informasi untuk dikonsumsi bagian lain dari proses kompilasi tetapi kurang dapat dibaca manusia. Setiap compiler bahasa pemrograman melakukan mangle nama sedikit berbeda, jadi agar function Rust dapat dinamai oleh bahasa lain, kita harus menonaktifkan name mangling compiler Rust. Ini tidak aman karena mungkin ada tabrakan nama antar library tanpa mangling bawaan, jadi menjadi tanggung jawab kita untuk memastikan nama yang kita pilih aman untuk diekspor tanpa mangling.

Dalam contoh berikut, kita membuat function `call_from_c` dapat diakses dari kode C, setelah di-compile menjadi shared library dan di-link dari C:

```
#[unsafe(no_mangle)]
pub extern "C" fn call_from_c() {
    println!("Just called a Rust function from C!");
}
```

Penggunaan `extern` ini memerlukan `unsafe` hanya pada atribut, bukan pada blok `extern`.

### Mengakses atau Memodifikasi Mutable Static Variable

Dalam buku ini, kita belum membahas variabel global, yang didukung Rust tetapi bisa bermasalah dengan aturan ownership Rust. Jika dua thread mengakses mutable global variable yang sama, itu dapat menyebabkan data race.

Di Rust, variabel global disebut variabel _static_. Listing 20-10 menunjukkan contoh deklarasi dan penggunaan static variable dengan string slice sebagai nilainya.

<Listing number="20-10" file-name="src/main.rs" caption="Defining and using an immutable static variable">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-10/src/main.rs}}
```

</Listing>

Static variable mirip dengan constant, yang kita bahas di bagian [“Declaring Constants”][constants]<!-- ignore --> di Bab 3. Nama static variable secara konvensi menggunakan `SCREAMING_SNAKE_CASE`. Static variable hanya dapat menyimpan reference dengan lifetime `'static`, yang berarti compiler Rust dapat mengetahui lifetime-nya dan kita tidak diwajibkan untuk menganotasinya secara eksplisit. Mengakses static variable immutable adalah aman.

Perbedaan halus antara constant dan static variable immutable adalah bahwa nilai dalam static variable memiliki alamat tetap di memori. Menggunakan nilai tersebut akan selalu mengakses data yang sama. Constant, sebaliknya, diizinkan untuk menduplikasi datanya setiap kali digunakan. Perbedaan lainnya adalah static variable bisa mutable. Mengakses dan memodifikasi mutable static variable adalah _unsafe_. Listing 20-11 menunjukkan cara mendeklarasikan, mengakses, dan memodifikasi mutable static variable bernama `COUNTER`.

<Listing number="20-11" file-name="src/main.rs" caption="Reading from or writing to a mutable static variable is unsafe.">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-11/src/main.rs}}
```

</Listing>

Seperti variabel biasa, kita menentukan mutability menggunakan keyword `mut`. Setiap kode yang membaca atau menulis dari `COUNTER` harus berada di dalam blok `unsafe`. Kode di Listing 20-11 ter-compile dan mencetak `COUNTER: 3` seperti yang kita harapkan karena ini single threaded. Memiliki beberapa thread yang mengakses `COUNTER` kemungkinan akan menghasilkan data race, jadi itu undefined behavior. Oleh karena itu, kita perlu menandai seluruh function sebagai `unsafe` dan mendokumentasikan batasan keamanan agar siapa pun yang memanggil function tahu apa yang boleh dan tidak boleh mereka lakukan dengan aman.

Setiap kali kita menulis unsafe function, idiomatik untuk menulis komentar yang dimulai dengan `SAFETY` dan menjelaskan apa yang perlu dilakukan pemanggil untuk memanggil function dengan aman. Demikian pula, setiap kali kita melakukan operasi unsafe, idiomatik untuk menulis komentar yang dimulai dengan `SAFETY` untuk menjelaskan bagaimana aturan keamanan dipenuhi.

Selain itu, compiler akan menolak secara default setiap upaya membuat reference ke mutable static variable melalui lint compiler. Kamu harus secara eksplisit memilih keluar dari perlindungan lint tersebut dengan menambahkan anotasi `#[allow(static_mut_refs)]` atau mengakses mutable static variable melalui raw pointer yang dibuat dengan salah satu operator raw borrow. Itu termasuk kasus di mana reference dibuat secara tak terlihat, seperti ketika digunakan dalam `println!` di listing kode ini. Mewajibkan reference ke static mutable variable dibuat melalui raw pointer membantu membuat persyaratan keamanan untuk menggunakannya lebih jelas.

Dengan data mutable yang dapat diakses secara global, sulit untuk memastikan tidak ada data race, itulah sebabnya Rust menganggap mutable static variable tidak aman. Jika memungkinkan, lebih baik menggunakan teknik concurrency dan thread-safe smart pointer yang kita bahas di Bab 16 sehingga compiler memeriksa bahwa akses data dari thread berbeda dilakukan dengan aman.

### Mengimplementasikan Unsafe Trait

Kita dapat menggunakan `unsafe` untuk mengimplementasikan unsafe trait. Sebuah trait tidak aman ketika setidaknya salah satu method-nya memiliki invariant yang tidak dapat diverifikasi compiler. Kita mendeklarasikan bahwa sebuah trait adalah `unsafe` dengan menambahkan keyword `unsafe` sebelum `trait` dan menandai implementasi trait tersebut sebagai `unsafe` juga, seperti yang ditunjukkan di Listing 20-12.

<Listing number="20-12" caption="Defining and implementing an unsafe trait">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-12/src/main.rs:here}}
```

</Listing>

Dengan menggunakan `unsafe impl`, kita berjanji bahwa kita akan memenuhi invariant yang tidak dapat diverifikasi compiler.

Sebagai contoh, ingat kembali marker trait `Send` dan `Sync` yang kita bahas di bagian [“Extensible Concurrency with `Send` and `Sync`”][send-and-sync]<!-- ignore --> di Bab 16: Compiler mengimplementasikan trait ini secara otomatis jika tipe kita sepenuhnya terdiri dari tipe lain yang mengimplementasikan `Send` dan `Sync`. Jika kita mengimplementasikan tipe yang berisi tipe yang tidak mengimplementasikan `Send` atau `Sync`, seperti raw pointer, dan kita ingin menandai tipe itu sebagai `Send` atau `Sync`, kita harus menggunakan `unsafe`. Rust tidak dapat memverifikasi bahwa tipe kita memenuhi jaminan bahwa ia dapat dikirim dengan aman antar thread atau diakses dari beberapa thread; oleh karena itu, kita perlu melakukan pemeriksaan tersebut secara manual dan menunjukkannya dengan `unsafe`.

### Mengakses Field dari Union

Tindakan terakhir yang hanya berfungsi dengan `unsafe` adalah mengakses field dari union. Sebuah *union* mirip dengan `struct`, tetapi hanya satu field yang dideklarasikan yang digunakan dalam instance tertentu pada satu waktu. Union terutama digunakan untuk berinteraksi dengan union dalam kode C. Mengakses field union tidak aman karena Rust tidak dapat menjamin tipe data yang saat ini disimpan dalam instance union. Kamu dapat mempelajari lebih lanjut tentang union di [the Rust Reference][unions].

### Menggunakan Miri untuk Memeriksa Unsafe Code

Ketika menulis unsafe code, kamu mungkin ingin memeriksa bahwa apa yang telah kamu tulis benar-benar aman dan benar. Salah satu cara terbaik untuk melakukannya adalah menggunakan Miri, alat Rust resmi untuk mendeteksi undefined behavior. Sementara borrow checker adalah alat _static_ yang bekerja saat compile time, Miri adalah alat _dynamic_ yang bekerja saat runtime. Ia memeriksa kodemu dengan menjalankan programmu, atau test suite-nya, dan mendeteksi ketika kamu melanggar aturan yang ia pahami tentang bagaimana Rust seharusnya bekerja.

Menggunakan Miri memerlukan build nightly Rust (yang kita bahas lebih lanjut di [Appendix G: How Rust is Made and “Nightly Rust”][nightly]<!-- ignore -->). Kamu dapat menginstal versi nightly Rust dan alat Miri dengan mengetik `rustup +nightly component add miri`. Ini tidak mengubah versi Rust yang digunakan proyekmu; ia hanya menambahkan alat ke sistemmu sehingga kamu dapat menggunakannya saat kamu mau. Kamu dapat menjalankan Miri pada proyek dengan mengetik `cargo +nightly miri run` atau `cargo +nightly miri test`.

Untuk contoh seberapa membantu ini, pertimbangkan apa yang terjadi ketika kita menjalankannya terhadap Listing 20-7.

```console
{{#include ../listings/ch20-advanced-features/listing-20-07/output.txt}}
```

Miri dengan benar memperingatkan kita bahwa kita melakukan cast integer ke pointer, yang mungkin menjadi masalah, tetapi Miri tidak dapat menentukan apakah masalah ada karena ia tidak tahu bagaimana pointer itu berasal. Kemudian, Miri mengembalikan error di mana Listing 20-7 memiliki undefined behavior karena kita memiliki dangling pointer. Berkat Miri, kita sekarang tahu ada risiko undefined behavior, dan kita dapat memikirkan cara membuat kode aman. Dalam beberapa kasus, Miri bahkan dapat memberikan rekomendasi tentang cara memperbaiki error.

Miri tidak menangkap semua yang mungkin kamu lakukan salah saat menulis unsafe code. Miri adalah alat analisis dinamis, jadi ia hanya menangkap masalah dengan kode yang benar-benar dijalankan. Itu berarti kamu perlu menggunakannya bersama dengan teknik pengujian yang baik untuk meningkatkan keyakinanmu tentang unsafe code yang telah kamu tulis. Miri juga tidak mencakup setiap kemungkinan cara kodemu bisa tidak sound.

Dengan kata lain: Jika Miri _memang_ menangkap masalah, kamu tahu ada bug, tetapi hanya karena Miri _tidak_ menangkap bug bukan berarti tidak ada masalah. Namun, ia dapat menangkap banyak hal. Coba jalankan pada contoh unsafe code lainnya di bab ini dan lihat apa yang dikatakannya!

Kamu dapat mempelajari lebih lanjut tentang Miri di [repositori GitHub-nya][miri].

<!-- Old headings. Do not remove or links may break. -->

<a id="when-to-use-unsafe-code"></a>

### Menggunakan Unsafe Code dengan Benar

Menggunakan `unsafe` untuk menggunakan salah satu dari lima kekuatan super yang baru saja dibahas bukanlah hal yang salah atau bahkan tidak disukai, tetapi lebih sulit untuk membuat unsafe code benar karena compiler tidak dapat membantu menegakkan keamanan memori. Ketika kamu memiliki alasan untuk menggunakan unsafe code, kamu dapat melakukannya, dan memiliki anotasi `unsafe` yang eksplisit membuatnya lebih mudah untuk melacak sumber masalah ketika itu terjadi. Setiap kali kamu menulis unsafe code, kamu dapat menggunakan Miri untuk membantumu lebih yakin bahwa kode yang telah kamu tulis memenuhi aturan Rust.

Untuk eksplorasi yang jauh lebih mendalam tentang cara bekerja secara efektif dengan unsafe Rust, baca panduan resmi Rust untuk `unsafe`, [The Rustonomicon][nomicon].

[dangling-references]: ch04-02-references-and-borrowing.html#dangling-references
[ABI]: ../reference/items/external-blocks.html#abi
[constants]: ch03-01-variables-and-mutability.html#declaring-constants
[send-and-sync]: ch16-04-extensible-concurrency-sync-and-send.html
[the-slice-type]: ch04-03-slices.html#the-slice-type
[unions]: ../reference/items/unions.html
[miri]: https://github.com/rust-lang/miri
[editions]: appendix-05-editions.html
[nightly]: appendix-07-nightly-rust.html
[nomicon]: https://doc.rust-lang.org/nomicon/
