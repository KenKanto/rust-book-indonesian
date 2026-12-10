## Tipe Lanjutan

Sistem tipe Rust punya beberapa fitur yang sejauh ini sudah kita sebutkan tapi belum kita bahas. Kita akan mulai dengan membahas newtype secara umum sambil menelaah kenapa newtype berguna sebagai tipe. Lalu, kita akan lanjut ke type alias, fitur yang mirip dengan newtype tapi dengan semantik yang sedikit berbeda. Kita juga akan membahas tipe `!` dan dynamically sized type.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-for-type-safety-and-abstraction"></a>

### Keamanan Tipe dan Abstraksi dengan Pola Newtype

Bagian ini mengasumsikan kamu sudah membaca bagian sebelumnya [“Implementing External Traits with the Newtype Pattern”][newtype]<!-- ignore -->. Pola newtype juga berguna untuk tugas-tugas di luar yang sudah kita bahas sejauh ini, termasuk menegakkan secara statis bahwa nilai tidak pernah tertukar dan menunjukkan satuan dari sebuah nilai. Kamu sudah melihat contoh penggunaan newtype untuk menunjukkan satuan di Listing 20-16: Ingat bahwa struct `Millimeters` dan `Meters` membungkus nilai `u32` dalam sebuah newtype. Kalau kita menulis function dengan parameter bertipe `Millimeters`, kita tidak akan bisa meng-compile program yang secara tidak sengaja mencoba memanggil function itu dengan nilai bertipe `Meters` atau `u32` biasa.

Kita juga bisa menggunakan pola newtype untuk mengabstraksi beberapa detail implementasi dari sebuah tipe: Tipe baru tersebut bisa mengekspos API publik yang berbeda dari API tipe dalam yang bersifat privat.

Newtype juga bisa menyembunyikan implementasi internal. Misalnya, kita bisa menyediakan tipe `People` untuk membungkus `HashMap<i32, String>` yang menyimpan ID seseorang yang diasosiasikan dengan namanya. Kode yang menggunakan `People` hanya akan berinteraksi dengan API publik yang kita sediakan, seperti method untuk menambahkan string nama ke koleksi `People`; kode itu tidak perlu tahu bahwa kita memberikan ID `i32` ke nama-nama secara internal. Pola newtype adalah cara ringan untuk mencapai enkapsulasi guna menyembunyikan detail implementasi, yang kita bahas di bagian [“Encapsulation that Hides Implementation Details”][encapsulation-that-hides-implementation-details]<!-- ignore --> di Bab 18.

<!-- Old headings. Do not remove or links may break. -->

<a id="creating-type-synonyms-with-type-aliases"></a>

### Sinonim Tipe dan Type Alias

Rust menyediakan kemampuan untuk mendeklarasikan sebuah _type alias_ untuk memberi nama lain pada tipe yang sudah ada. Untuk ini kita menggunakan keyword `type`. Misalnya, kita bisa membuat alias `Kilometers` untuk `i32` seperti ini:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:here}}
```

Sekarang alias `Kilometers` adalah _sinonim_ untuk `i32`; tidak seperti tipe `Millimeters` dan `Meters` yang kita buat di Listing 20-16, `Kilometers` bukanlah tipe baru yang terpisah. Nilai yang bertipe `Kilometers` akan diperlakukan sama seperti nilai bertipe `i32`:

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-04-kilometers-alias/src/main.rs:there}}
```

Karena `Kilometers` dan `i32` adalah tipe yang sama, kita bisa menjumlahkan nilai dari kedua tipe tersebut dan bisa mengoper nilai `Kilometers` ke function yang menerima parameter `i32`. Namun, dengan cara ini, kita tidak mendapatkan keuntungan pengecekan tipe yang kita dapatkan dari pola newtype yang dibahas sebelumnya. Dengan kata lain, kalau kita mencampuradukkan nilai `Kilometers` dan `i32` di suatu tempat, compiler tidak akan memberi kita error.

Kasus penggunaan utama untuk sinonim tipe adalah mengurangi pengulangan. Misalnya, kita mungkin punya tipe yang panjang seperti ini:

```rust,ignore
Box<dyn Fn() + Send + 'static>
```

Menulis tipe yang panjang ini di signature function dan sebagai anotasi tipe di seluruh kode bisa melelahkan dan rawan error. Bayangkan punya proyek yang penuh dengan kode seperti di Listing 20-25.

<Listing number="20-25" caption="Menggunakan tipe yang panjang di banyak tempat">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-25/src/main.rs:here}}
```

</Listing>

Type alias membuat kode ini lebih mudah dikelola dengan mengurangi pengulangan. Di Listing 20-26, kita telah memperkenalkan alias bernama `Thunk` untuk tipe yang bertele-tele itu dan bisa mengganti semua penggunaan tipe tersebut dengan alias yang lebih pendek, `Thunk`.

<Listing number="20-26" caption="Memperkenalkan type alias, `Thunk`, untuk mengurangi pengulangan">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-26/src/main.rs:here}}
```

</Listing>

Kode ini jauh lebih mudah dibaca dan ditulis! Memilih nama yang bermakna untuk sebuah type alias juga bisa membantu mengomunikasikan maksudmu (_thunk_ adalah kata untuk kode yang akan dievaluasi di waktu nanti, jadi ini nama yang tepat untuk closure yang disimpan).

Type alias juga umum digunakan dengan tipe `Result<T, E>` untuk mengurangi pengulangan. Perhatikan modul `std::io` di standard library. Operasi I/O sering mengembalikan `Result<T, E>` untuk menangani situasi ketika operasi gagal berjalan. Library ini punya struct `std::io::Error` yang merepresentasikan semua kemungkinan error I/O. Banyak function di `std::io` akan mengembalikan `Result<T, E>` di mana `E` adalah `std::io::Error`, seperti function-function ini di trait `Write`:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-05-write-trait/src/lib.rs}}
```

`Result<..., Error>` diulang berkali-kali. Karena itu, `std::io` punya deklarasi type alias ini:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:here}}
```

Karena deklarasi ini ada di modul `std::io`, kita bisa menggunakan alias dengan nama lengkap `std::io::Result<T>`; yaitu, sebuah `Result<T, E>` dengan `E` diisi sebagai `std::io::Error`. Signature function trait `Write` akhirnya terlihat seperti ini:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-06-result-alias/src/lib.rs:there}}
```

Type alias membantu dalam dua hal: Membuat kode lebih mudah ditulis _dan_ memberi kita antarmuka yang konsisten di seluruh `std::io`. Karena ini sebuah alias, ia hanyalah `Result<T, E>` lain, yang berarti kita bisa menggunakan method apa pun yang bekerja pada `Result<T, E>` dengannya, serta sintaks khusus seperti operator `?`.

### Tipe Never yang Tidak Pernah Kembali

Rust punya tipe khusus bernama `!` yang dalam istilah teori tipe dikenal sebagai _empty type_ karena ia tidak punya nilai. Kita lebih suka menyebutnya _never type_ karena ia menggantikan posisi return type ketika sebuah function tidak akan pernah kembali. Berikut contohnya:

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-07-never-type/src/lib.rs:here}}
```

Kode ini dibaca sebagai “function `bar` tidak pernah kembali.” Function yang tidak pernah kembali disebut _diverging functions_. Kita tidak bisa membuat nilai bertipe `!`, jadi `bar` tidak mungkin bisa kembali.

Tapi apa gunanya tipe yang tidak pernah bisa kamu buat nilainya? Ingat kode dari Listing 2-5, bagian dari permainan tebak angka; kita sudah mereproduksi sebagiannya di sini di Listing 20-27.

<Listing number="20-27" caption="Sebuah `match` dengan arm yang berakhir dengan `continue`">

```rust,ignore
{{#rustdoc_include ../listings/ch02-guessing-game-tutorial/listing-02-05/src/main.rs:ch19}}
```

</Listing>

Saat itu, kita melewati beberapa detail di kode ini. Di bagian [“The `match` Control Flow Construct”][the-match-control-flow-construct]<!-- ignore --> di Bab 6, kita membahas bahwa arm `match` semuanya harus mengembalikan tipe yang sama. Jadi, sebagai contoh, kode berikut tidak berfungsi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-08-match-arms-different-types/src/main.rs:here}}
```

Tipe `guess` di kode ini harus berupa integer _dan_ string, dan Rust mengharuskan `guess` hanya punya satu tipe. Jadi, apa yang dikembalikan `continue`? Bagaimana kita diizinkan mengembalikan `u32` dari satu arm dan punya arm lain yang berakhir dengan `continue` di Listing 20-27?

Seperti yang mungkin sudah kamu duga, `continue` punya nilai `!`. Artinya, ketika Rust menghitung tipe `guess`, ia melihat kedua arm match, yang pertama dengan nilai `u32` dan yang kedua dengan nilai `!`. Karena `!` tidak pernah bisa punya nilai, Rust memutuskan bahwa tipe `guess` adalah `u32`.

Cara formal untuk mendeskripsikan perilaku ini adalah bahwa ekspresi bertipe `!` bisa di-coerce menjadi tipe lain apa pun. Kita diizinkan mengakhiri arm `match` ini dengan `continue` karena `continue` tidak mengembalikan nilai; sebaliknya, ia memindahkan kontrol kembali ke atas loop, jadi dalam kasus `Err`, kita tidak pernah memberikan nilai ke `guess`.

Never type juga berguna dengan macro `panic!`. Ingat function `unwrap` yang kita panggil pada nilai `Option<T>` untuk menghasilkan nilai atau panic dengan definisi ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-09-unwrap-definition/src/lib.rs:here}}
```

Di kode ini, hal yang sama terjadi seperti pada `match` di Listing 20-27: Rust melihat bahwa `val` bertipe `T` dan `panic!` bertipe `!`, jadi hasil dari keseluruhan ekspresi `match` adalah `T`. Kode ini berfungsi karena `panic!` tidak menghasilkan nilai; ia mengakhiri program. Dalam kasus `None`, kita tidak akan mengembalikan nilai dari `unwrap`, jadi kode ini valid.

Satu ekspresi terakhir yang bertipe `!` adalah loop:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-10-loop-returns-never/src/main.rs:here}}
```

Di sini, loop tidak pernah berakhir, jadi `!` adalah tipe dari ekspresi tersebut. Namun, ini tidak akan benar kalau kita menyertakan `break`, karena loop akan berhenti ketika mencapai `break`.

### Dynamically Sized Type dan Trait `Sized`

Rust perlu mengetahui detail tertentu tentang tipe-tipenya, seperti berapa banyak ruang yang harus dialokasikan untuk nilai dari tipe tertentu. Ini meninggalkan satu sudut dari sistem tipenya yang agak membingungkan pada awalnya: konsep _dynamically sized type_. Kadang disebut _DSTs_ atau _unsized types_, tipe-tipe ini memungkinkan kita menulis kode menggunakan nilai yang ukurannya hanya bisa kita ketahui saat runtime.

Mari kita gali detail dari dynamically sized type bernama `str`, yang sudah kita gunakan sepanjang buku ini. Benar, bukan `&str`, tapi `str` sendiri, adalah sebuah DST. Dalam banyak kasus, seperti ketika menyimpan teks yang dimasukkan pengguna, kita tidak bisa tahu seberapa panjang string itu sampai runtime. Itu berarti kita tidak bisa membuat variable bertipe `str`, juga tidak bisa menerima argumen bertipe `str`. Perhatikan kode berikut, yang tidak berfungsi:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-11-cant-create-str/src/main.rs:here}}
```

Rust perlu mengetahui berapa banyak memori yang harus dialokasikan untuk nilai apa pun dari tipe tertentu, dan semua nilai dari suatu tipe harus menggunakan jumlah memori yang sama. Kalau Rust mengizinkan kita menulis kode ini, kedua nilai `str` ini perlu menempati jumlah ruang yang sama. Tapi panjangnya berbeda: `s1` butuh 12 byte penyimpanan dan `s2` butuh 15. Inilah sebabnya tidak mungkin membuat variable yang menampung dynamically sized type.

Jadi, apa yang kita lakukan? Dalam kasus ini, kamu sudah tahu jawabannya: Kita membuat tipe `s1` dan `s2` menjadi string slice (`&str`) alih-alih `str`. Ingat dari bagian [“String Slices”][string-slices]<!-- ignore --> di Bab 4 bahwa struktur data slice hanya menyimpan posisi awal dan panjang dari slice. Jadi, meskipun `&T` adalah satu nilai yang menyimpan alamat memori tempat `T` berada, string slice adalah _dua_ nilai: alamat dari `str` dan panjangnya. Karena itu, kita bisa mengetahui ukuran nilai string slice saat compile time: Ukurannya dua kali panjang sebuah `usize`. Artinya, kita selalu tahu ukuran string slice, tidak peduli seberapa panjang string yang dirujuknya. Secara umum, inilah cara dynamically sized type digunakan di Rust: Mereka punya sedikit metadata tambahan yang menyimpan ukuran dari informasi dinamisnya. Aturan emas dynamically sized type adalah kita harus selalu menaruh nilai dari dynamically sized type di balik pointer semacam apa pun.

Kita bisa menggabungkan `str` dengan segala macam pointer: misalnya, `Box<str>` atau `Rc<str>`. Sebenarnya, kamu sudah melihat ini sebelumnya tapi dengan dynamically sized type yang berbeda: trait. Setiap trait adalah dynamically sized type yang bisa kita rujuk dengan menggunakan nama trait tersebut. Di bagian [“Using Trait Objects to Abstract over Shared Behavior”][using-trait-objects-to-abstract-over-shared-behavior]<!-- ignore --> di Bab 18, kita menyebutkan bahwa untuk menggunakan trait sebagai trait object, kita harus menaruhnya di balik pointer, seperti `&dyn Trait` atau `Box<dyn Trait>` (`Rc<dyn Trait>` juga akan berfungsi).

Untuk bekerja dengan DST, Rust menyediakan trait `Sized` untuk menentukan apakah ukuran sebuah tipe diketahui saat compile time atau tidak. Trait ini secara otomatis diimplementasikan untuk segala hal yang ukurannya diketahui saat compile time. Selain itu, Rust secara implisit menambahkan bound pada `Sized` ke setiap generic function. Artinya, definisi generic function seperti ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-12-generic-fn-definition/src/lib.rs}}
```

sebenarnya diperlakukan seolah-olah kita menulis ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-13-generic-implicit-sized-bound/src/lib.rs}}
```

Secara default, generic function hanya akan bekerja pada tipe yang ukurannya diketahui saat compile time. Namun, kamu bisa menggunakan sintaks khusus berikut untuk melonggarkan batasan ini:

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-14-generic-maybe-sized/src/lib.rs}}
```

Trait bound pada `?Sized` berarti “`T` mungkin atau mungkin bukan `Sized`,” dan notasi ini menimpa default bahwa generic type harus punya ukuran yang diketahui saat compile time. Sintaks `?Trait` dengan makna ini hanya tersedia untuk `Sized`, bukan untuk trait lain.

Perhatikan juga bahwa kita mengubah tipe parameter `t` dari `T` menjadi `&T`. Karena tipenya mungkin bukan `Sized`, kita perlu menggunakannya di balik semacam pointer. Dalam kasus ini, kita memilih reference.

Selanjutnya, kita akan membahas function dan closure!

[encapsulation-that-hides-implementation-details]: ch18-01-what-is-oo.html#encapsulation-that-hides-implementation-details
[string-slices]: ch04-03-slices.html#string-slices
[the-match-control-flow-construct]: ch06-02-match.html#the-match-control-flow-construct
[using-trait-objects-to-abstract-over-shared-behavior]: ch18-02-trait-objects.html#using-trait-objects-to-abstract-over-shared-behavior
[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
