## Menyimpan Teks Berenkode UTF-8 dengan String

Kita sudah membahas tentang string di Bab 4, tapi sekarang kita akan melihatnya lebih dalam. Rustacean baru biasanya tersangkut pada string karena kombinasi tiga alasan: kecenderungan Rust untuk mengekspos kemungkinan error, string yang merupakan struktur data lebih rumit daripada yang banyak programmer kira, dan UTF-8. Faktor-faktor ini bergabung dengan cara yang bisa terasa sulit ketika kamu datang dari bahasa pemrograman lain.

Kita membahas string dalam konteks collection karena string diimplementasikan sebagai collection byte, ditambah beberapa method untuk menyediakan fungsionalitas berguna ketika byte-byte tersebut ditafsirkan sebagai teks. Di bagian ini, kita akan membahas operasi pada `String` yang dimiliki setiap tipe collection, seperti membuat, memperbarui, dan membaca. Kita juga akan membahas cara-cara di mana `String` berbeda dari collection lain, yaitu bagaimana indexing ke dalam `String` menjadi rumit karena perbedaan antara cara manusia dan komputer menafsirkan data `String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="what-is-a-string"></a>

### Mendefinisikan String

Pertama-tama kita akan mendefinisikan apa yang kita maksud dengan istilah _string_. Rust hanya memiliki satu tipe string di bahasa inti, yaitu string slice `str` yang biasanya terlihat dalam bentuk borrowed-nya, `&str`. Di Bab 4, kita membahas string slice, yang merupakan reference ke beberapa data string berenkode UTF-8 yang disimpan di tempat lain. String literal, misalnya, disimpan di binary program dan karenanya merupakan string slice.

Tipe `String`, yang disediakan oleh standard library Rust alih-alih dikodekan ke dalam bahasa inti, adalah tipe string berenkode UTF-8 yang bisa bertambah besar, mutable, dan memiliki ownership. Ketika Rustacean menyebut "string" di Rust, mereka mungkin merujuk ke tipe `String` atau string slice `&str`, bukan hanya salah satu dari tipe tersebut. Meskipun bagian ini sebagian besar tentang `String`, kedua tipe tersebut digunakan secara intensif di standard library Rust, dan baik `String` maupun string slice sama-sama berenkode UTF-8.

### Membuat String Baru

Banyak operasi yang sama yang tersedia dengan `Vec<T>` juga tersedia dengan `String` karena `String` sebenarnya diimplementasikan sebagai wrapper di sekitar vector byte dengan beberapa jaminan, batasan, dan kemampuan tambahan. Contoh function yang bekerja dengan cara yang sama pada `Vec<T>` dan `String` adalah function `new` untuk membuat sebuah instance, yang ditunjukkan pada Listing 8-11.

<Listing number="8-11" caption="Membuat `String` baru yang kosong">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-11/src/main.rs:here}}
```

</Listing>

Baris ini membuat string baru yang kosong bernama `s`, yang kemudian bisa kita isi dengan data. Sering kali, kita memiliki beberapa data awal yang ingin kita gunakan untuk memulai string. Untuk itu, kita menggunakan method `to_string`, yang tersedia pada tipe apa pun yang mengimplementasikan trait `Display`, seperti halnya string literal. Listing 8-12 menunjukkan dua contoh.

<Listing number="8-12" caption="Menggunakan method `to_string` untuk membuat `String` dari string literal">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-12/src/main.rs:here}}
```

</Listing>

Kode ini membuat string yang berisi `initial contents`.

Kita juga bisa menggunakan function `String::from` untuk membuat `String` dari string literal. Kode pada Listing 8-13 setara dengan kode pada Listing 8-12 yang menggunakan `to_string`.

<Listing number="8-13" caption="Menggunakan function `String::from` untuk membuat `String` dari string literal">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-13/src/main.rs:here}}
```

</Listing>

Karena string digunakan untuk begitu banyak hal, kita bisa menggunakan banyak API generic yang berbeda untuk string, memberi kita banyak pilihan. Beberapa di antaranya mungkin terasa redundan, tapi semuanya punya tempatnya masing-masing! Dalam kasus ini, `String::from` dan `to_string` melakukan hal yang sama, jadi mana yang kamu pilih adalah soal gaya dan keterbacaan.

Ingat bahwa string berenkode UTF-8, jadi kita bisa menyertakan data apa pun yang terenkode dengan benar di dalamnya, seperti yang ditunjukkan pada Listing 8-14.

<Listing number="8-14" caption="Menyimpan sapaan dalam berbagai bahasa di dalam string">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:here}}
```

</Listing>

Semua ini adalah nilai `String` yang valid.

### Memperbarui String

Sebuah `String` bisa bertambah ukurannya dan isinya bisa berubah, sama seperti isi dari `Vec<T>`, jika kamu mendorong lebih banyak data ke dalamnya. Selain itu, kamu bisa dengan mudah menggunakan operator `+` atau macro `format!` untuk menggabungkan nilai-nilai `String`.

<!-- Old headings. Do not remove or links may break. -->

<a id="appending-to-a-string-with-push_str-and-push"></a>

#### Menambahkan dengan `push_str` atau `push`

Kita bisa menumbuhkan `String` dengan menggunakan method `push_str` untuk menambahkan string slice, seperti yang ditunjukkan pada Listing 8-15.

<Listing number="8-15" caption="Menambahkan string slice ke `String` menggunakan method `push_str`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-15/src/main.rs:here}}
```

</Listing>

Setelah dua baris ini, `s` akan berisi `foobar`. Method `push_str` menerima string slice karena kita tidak selalu ingin mengambil ownership dari parameter tersebut. Misalnya, dalam kode pada Listing 8-16, kita ingin bisa menggunakan `s2` setelah menambahkan isinya ke `s1`.

<Listing number="8-16" caption="Menggunakan string slice setelah menambahkan isinya ke `String`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-16/src/main.rs:here}}
```

</Listing>

Jika method `push_str` mengambil ownership dari `s2`, kita tidak akan bisa mencetak nilainya pada baris terakhir. Namun, kode ini bekerja seperti yang kita harapkan!

Method `push` menerima satu karakter sebagai parameter dan menambahkannya ke `String`. Listing 8-17 menambahkan huruf _l_ ke sebuah `String` menggunakan method `push`.

<Listing number="8-17" caption="Menambahkan satu karakter ke nilai `String` menggunakan `push`">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-17/src/main.rs:here}}
```

</Listing>

Hasilnya, `s` akan berisi `lol`.

<!-- Old headings. Do not remove or links may break. -->

<a id="concatenation-with-the--operator-or-the-format-macro"></a>

#### Menggabungkan dengan `+` atau `format!`

Sering kali, kamu ingin menggabungkan dua string yang sudah ada. Salah satu caranya adalah menggunakan operator `+`, seperti yang ditunjukkan pada Listing 8-18.

<Listing number="8-18" caption="Menggunakan operator `+` untuk menggabungkan dua nilai `String` menjadi nilai `String` baru">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-18/src/main.rs:here}}
```

</Listing>

String `s3` akan berisi `Hello, world!`. Alasan `s1` tidak lagi valid setelah penambahan, dan alasan kita menggunakan reference ke `s2`, berkaitan dengan signature method yang dipanggil ketika kita menggunakan operator `+`. Operator `+` menggunakan method `add`, yang signature-nya kira-kira seperti ini:

```rust,ignore
fn add(self, s: &str) -> String {
```

Di standard library, kamu akan melihat `add` didefinisikan menggunakan generic dan associated type. Di sini, kita sudah menggantinya dengan tipe konkret, yang merupakan apa yang terjadi ketika kita memanggil method ini dengan nilai `String`. Kita akan membahas generic di Bab 10. Signature ini memberi kita petunjuk yang kita butuhkan untuk memahami bagian-bagian rumit dari operator `+`.

Pertama, `s2` memiliki `&`, artinya kita menambahkan reference dari string kedua ke string pertama. Ini karena parameter `s` pada function `add`: Kita hanya bisa menambahkan string slice ke `String`; kita tidak bisa menambahkan dua nilai `String` bersama-sama. Tapi tunggu—tipe dari `&s2` adalah `&String`, bukan `&str`, seperti yang ditentukan pada parameter kedua `add`. Jadi, mengapa Listing 8-18 bisa di-compile?

Alasan kita bisa menggunakan `&s2` dalam pemanggilan `add` adalah karena compiler bisa melakukan coerce pada argumen `&String` menjadi `&str`. Ketika kita memanggil method `add`, Rust menggunakan deref coercion, yang di sini mengubah `&s2` menjadi `&s2[..]`. Kita akan membahas deref coercion lebih dalam di Bab 15. Karena `add` tidak mengambil ownership dari parameter `s`, `s2` akan tetap menjadi `String` yang valid setelah operasi ini.

Kedua, kita bisa melihat pada signature bahwa `add` mengambil ownership dari `self` karena `self` _tidak_ memiliki `&`. Ini berarti `s1` pada Listing 8-18 akan di-move ke dalam pemanggilan `add` dan tidak akan valid lagi setelahnya. Jadi, meskipun `let s3 = s1 + &s2;` terlihat seperti akan menyalin kedua string dan membuat yang baru, statement ini sebenarnya mengambil ownership dari `s1`, menambahkan salinan dari isi `s2`, lalu mengembalikan ownership dari hasilnya. Dengan kata lain, terlihat seperti membuat banyak salinan, tapi sebenarnya tidak; implementasinya lebih efisien daripada menyalin.

Jika kita perlu menggabungkan banyak string, perilaku operator `+` menjadi tidak praktis:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-01-concat-multiple-strings/src/main.rs:here}}
```

Pada titik ini, `s` akan berisi `tic-tac-toe`. Dengan semua karakter `+` dan `"`, sulit untuk melihat apa yang sedang terjadi. Untuk menggabungkan string dengan cara yang lebih rumit, kita bisa menggunakan macro `format!`:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-02-format/src/main.rs:here}}
```

Kode ini juga mengatur `s` menjadi `tic-tac-toe`. Macro `format!` bekerja seperti `println!`, tapi alih-alih mencetak output ke layar, ia mengembalikan `String` berisi isinya. Versi kode yang menggunakan `format!` jauh lebih mudah dibaca, dan kode yang dihasilkan oleh macro `format!` menggunakan reference sehingga pemanggilan ini tidak mengambil ownership dari parameter mana pun.

### Indexing ke dalam String

Di banyak bahasa pemrograman lain, mengakses karakter individu dalam sebuah string dengan mereferensikannya berdasarkan index adalah operasi yang valid dan umum. Namun, jika kamu mencoba mengakses bagian dari `String` menggunakan sintaks indexing di Rust, kamu akan mendapat error. Perhatikan kode tidak valid pada Listing 8-19.

<Listing number="8-19" caption="Mencoba menggunakan sintaks indexing dengan `String`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-19/src/main.rs:here}}
```

</Listing>

Kode ini akan menghasilkan error berikut:

```console
{{#include ../listings/ch08-common-collections/listing-08-19/output.txt}}
```

Error tersebut menceritakan semuanya: string Rust tidak mendukung indexing. Tapi mengapa tidak? Untuk menjawab pertanyaan itu, kita perlu membahas bagaimana Rust menyimpan string di memori.

#### Representasi Internal

Sebuah `String` adalah wrapper di atas `Vec<u8>`. Mari kita lihat beberapa contoh string berenkode UTF-8 kita yang benar dari Listing 8-14. Pertama, yang ini:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:spanish}}
```

Dalam kasus ini, `len` akan bernilai `4`, yang berarti vector yang menyimpan string `"Hola"` memiliki panjang 4 byte. Masing-masing huruf ini memakan 1 byte ketika dienkode dalam UTF-8. Namun, baris berikut mungkin akan mengejutkanmu (perhatikan bahwa string ini dimulai dengan huruf kapital Cyrillic _Ze_, bukan angka 3):

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-14/src/main.rs:russian}}
```

Jika kamu ditanya berapa panjang string ini, kamu mungkin menjawab 12. Faktanya, jawaban Rust adalah 24: Itulah jumlah byte yang dibutuhkan untuk mengenkode "Здравствуйте" dalam UTF-8, karena setiap Unicode scalar value dalam string tersebut memakan 2 byte penyimpanan. Oleh karena itu, index ke dalam byte string tidak akan selalu berkorelasi dengan Unicode scalar value yang valid. Untuk mendemonstrasikannya, perhatikan kode Rust tidak valid ini:

```rust,ignore,does_not_compile
let hello = "Здравствуйте";
let answer = &hello[0];
```

Kamu sudah tahu bahwa `answer` tidak akan bernilai `З`, huruf pertama. Ketika dienkode dalam UTF-8, byte pertama dari `З` adalah `208` dan byte kedua adalah `151`, jadi tampaknya `answer` seharusnya bernilai `208`, tapi `208` bukan karakter yang valid dengan sendirinya. Mengembalikan `208` kemungkinan bukan yang diinginkan pengguna jika mereka meminta huruf pertama dari string ini; namun, itulah satu-satunya data yang dimiliki Rust pada byte index 0. Pengguna umumnya tidak ingin nilai byte dikembalikan, bahkan jika string hanya berisi huruf Latin: Jika `&"hi"[0]` adalah kode valid yang mengembalikan nilai byte, ia akan mengembalikan `104`, bukan `h`.

Jadi, jawabannya adalah untuk menghindari mengembalikan nilai yang tidak terduga dan menyebabkan bug yang mungkin tidak segera ditemukan, Rust tidak meng-compile kode ini sama sekali dan mencegah kesalahpahaman sejak awal dalam proses pengembangan.

<!-- Old headings. Do not remove or links may break. -->

<a id="bytes-and-scalar-values-and-grapheme-clusters-oh-my"></a>

#### Byte, Scalar Value, dan Grapheme Cluster

Poin lain tentang UTF-8 adalah sebenarnya ada tiga cara relevan untuk melihat string dari perspektif Rust: sebagai byte, scalar value, dan grapheme cluster (yang paling mendekati apa yang kita sebut _huruf_).

Jika kita melihat kata Hindi "नमस्ते" yang ditulis dalam aksara Devanagari, kata tersebut disimpan sebagai vector nilai `u8` yang terlihat seperti ini:

```text
[224, 164, 168, 224, 164, 174, 224, 164, 184, 224, 165, 141, 224, 164, 164,
224, 165, 135]
```

Itu 18 byte dan begitulah cara komputer pada akhirnya menyimpan data ini. Jika kita melihatnya sebagai Unicode scalar value, yang merupakan tipe `char` di Rust, byte-byte tersebut terlihat seperti ini:

```text
['न', 'म', 'स', '्', 'त', 'े']
```

Ada enam nilai `char` di sini, tapi yang keempat dan keenam bukan huruf: Itu adalah diakritik yang tidak masuk akal dengan sendirinya. Terakhir, jika kita melihatnya sebagai grapheme cluster, kita akan mendapatkan apa yang orang sebut sebagai empat huruf yang membentuk kata Hindi tersebut:

```text
["न", "म", "स्", "ते"]
```

Rust menyediakan berbagai cara untuk menafsirkan data string mentah yang disimpan komputer sehingga setiap program bisa memilih interpretasi yang dibutuhkannya, tidak peduli bahasa manusia apa data tersebut.

Alasan terakhir Rust tidak mengizinkan kita melakukan indexing ke dalam `String` untuk mendapatkan karakter adalah karena operasi indexing diharapkan selalu memakan waktu konstan (O(1)). Tapi tidak mungkin menjamin performa itu dengan `String`, karena Rust harus menelusuri isinya dari awal hingga index untuk menentukan berapa banyak karakter valid yang ada.

### Slicing String

Melakukan indexing ke dalam string sering kali merupakan ide buruk karena tidak jelas apa tipe return dari operasi string-indexing: nilai byte, karakter, grapheme cluster, atau string slice. Jadi, jika kamu benar-benar perlu menggunakan index untuk membuat string slice, Rust memintamu untuk lebih spesifik.

Alih-alih melakukan indexing menggunakan `[]` dengan satu angka, kamu bisa menggunakan `[]` dengan range untuk membuat string slice yang berisi byte tertentu:

```rust
let hello = "Здравствуйте";

let s = &hello[0..4];
```

Di sini, `s` akan menjadi `&str` yang berisi 4 byte pertama dari string. Sebelumnya, kita menyebutkan bahwa masing-masing karakter ini adalah 2 byte, yang berarti `s` akan bernilai `Зд`.

Jika kita mencoba melakukan slice hanya sebagian byte dari sebuah karakter dengan sesuatu seperti `&hello[0..1]`, Rust akan panic saat runtime sama seperti jika index tidak valid diakses dalam sebuah vector:

```console
{{#include ../listings/ch08-common-collections/output-only-01-not-char-boundary/output.txt}}
```

Kamu harus berhati-hati saat membuat string slice dengan range, karena melakukannya bisa membuat programmu crash.

<!-- Old headings. Do not remove or links may break. -->

<a id="methods-for-iterating-over-strings"></a>

### Iterasi atas String

Cara terbaik untuk mengoperasikan bagian-bagian string adalah dengan eksplisit tentang apakah kamu menginginkan karakter atau byte. Untuk Unicode scalar value individu, gunakan method `chars`. Memanggil `chars` pada "Зд" memisahkan dan mengembalikan dua nilai bertipe `char`, dan kamu bisa melakukan iterasi atas hasilnya untuk mengakses setiap elemen:

```rust
for c in "Зд".chars() {
    println!("{c}");
}
```

Kode ini akan mencetak berikut:

```text
З
д
```

Sebagai alternatif, method `bytes` mengembalikan setiap byte mentah, yang mungkin sesuai untuk domainmu:

```rust
for b in "Зд".bytes() {
    println!("{b}");
}
```

Kode ini akan mencetak 4 byte yang membentuk string ini:

```text
208
151
208
180
```

Tapi pastikan untuk mengingat bahwa Unicode scalar value yang valid bisa terdiri dari lebih dari 1 byte.

Mendapatkan grapheme cluster dari string, seperti pada aksara Devanagari, itu rumit, jadi fungsionalitas ini tidak disediakan oleh standard library. Crate tersedia di [crates.io](https://crates.io/)<!-- ignore --> jika ini adalah fungsionalitas yang kamu butuhkan.

<!-- Old headings. Do not remove or links may break. -->

<a id="strings-are-not-so-simple"></a>

### Menangani Kompleksitas String

Sebagai ringkasan, string itu rumit. Bahasa pemrograman yang berbeda membuat pilihan yang berbeda tentang bagaimana menyajikan kompleksitas ini kepada programmer. Rust telah memilih untuk menjadikan penanganan data `String` yang benar sebagai perilaku default untuk semua program Rust, yang berarti programmer harus lebih banyak berpikir dalam menangani data UTF-8 sejak awal. Trade-off ini mengekspos lebih banyak kompleksitas string daripada yang terlihat di bahasa pemrograman lain, tapi ini mencegahmu dari harus menangani error yang melibatkan karakter non-ASCII nanti dalam siklus pengembanganmu.

Kabar baiknya adalah standard library menawarkan banyak fungsionalitas yang dibangun di atas tipe `String` dan `&str` untuk membantu menangani situasi rumit ini dengan benar. Pastikan untuk memeriksa dokumentasi untuk method-method berguna seperti `contains` untuk mencari di dalam string dan `replace` untuk mengganti bagian dari sebuah string dengan string lain.

Mari kita beralih ke sesuatu yang sedikit kurang rumit: hash map!
