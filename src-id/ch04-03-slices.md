## Tipe Slice

_Slice_ memungkinkan kamu mereferensikan urutan elemen yang berdekatan dalam sebuah
[collection](ch08-00-common-collections.md)<!-- ignore -->. Slice adalah sejenis
reference, jadi ia tidak memiliki ownership.

Berikut sebuah masalah pemrograman kecil: Tulislah sebuah function yang menerima string berisi
kata-kata yang dipisahkan oleh spasi dan mengembalikan kata pertama yang ditemukannya dalam string tersebut.
Jika function tersebut tidak menemukan spasi dalam string, berarti seluruh string itu
satu kata, jadi seluruh string harus dikembalikan.

> Catatan: Untuk keperluan memperkenalkan slice, kita mengasumsikan hanya ASCII di
> bagian ini; pembahasan lebih menyeluruh tentang penanganan UTF-8 ada di
> bagian [“Storing UTF-8 Encoded Text with Strings”][strings]<!-- ignore -->
> di Bab 8.

Mari kita telusuri bagaimana kita menulis signature function ini tanpa menggunakan
slice, untuk memahami masalah yang akan diselesaikan oleh slice:

```rust,ignore
fn first_word(s: &String) -> ?
```

Function `first_word` memiliki parameter bertipe `&String`. Kita tidak memerlukan
ownership, jadi ini tidak masalah. (Dalam Rust idiomatik, function tidak mengambil ownership
atas argumennya kecuali jika perlu, dan alasannya akan menjadi
jelas seiring kita melanjutkan.) Tapi apa yang harus kita kembalikan? Kita sebenarnya tidak punya cara
untuk membicarakan *sebagian* dari sebuah string. Namun, kita bisa mengembalikan indeks akhir
dari kata tersebut, yang ditandai oleh spasi. Mari kita coba itu, seperti yang ditunjukkan pada Listing 4-7.

<Listing number="4-7" file-name="src/main.rs" caption="Function `first_word` yang mengembalikan nilai indeks byte ke dalam parameter `String`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:here}}
```

</Listing>

Karena kita perlu menelusuri `String` elemen demi elemen dan memeriksa apakah
sebuah nilai adalah spasi, kita akan mengonversi `String` kita menjadi array byte menggunakan
method `as_bytes`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:as_bytes}}
```

Selanjutnya, kita membuat iterator atas array byte tersebut menggunakan method `iter`:

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:iter}}
```

Kita akan membahas iterator lebih detail di [Bab 13][ch13]<!-- ignore -->.
Untuk sekarang, ketahuilah bahwa `iter` adalah method yang mengembalikan setiap elemen dalam sebuah collection
dan bahwa `enumerate` membungkus hasil dari `iter` dan mengembalikan setiap elemen sebagai
bagian dari tuple. Elemen pertama dari tuple yang dikembalikan oleh
`enumerate` adalah indeks, dan elemen kedua adalah reference ke elemen tersebut.
Ini sedikit lebih nyaman daripada menghitung indeksnya sendiri.

Karena method `enumerate` mengembalikan tuple, kita bisa menggunakan pattern untuk
mendestrukturisasi tuple tersebut. Kita akan membahas pattern lebih lanjut di [Bab
6][ch6]<!-- ignore -->. Dalam loop `for`, kita menentukan pattern yang memiliki `i`
untuk indeks dalam tuple dan `&item` untuk byte tunggal dalam tuple.
Karena kita mendapatkan reference ke elemen dari `.iter().enumerate()`, kita menggunakan
`&` dalam pattern tersebut.

Di dalam loop `for`, kita mencari byte yang merepresentasikan spasi dengan
menggunakan sintaks byte literal. Jika kita menemukan spasi, kita mengembalikan posisinya.
Jika tidak, kita mengembalikan panjang string dengan menggunakan `s.len()`.

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-07/src/main.rs:inside_for}}
```

Sekarang kita punya cara untuk mengetahui indeks akhir dari kata pertama dalam
string, tapi ada masalah. Kita mengembalikan `usize` sendirian, tapi itu
hanya angka yang bermakna dalam konteks `&String`. Dengan kata lain,
karena itu adalah nilai terpisah dari `String`, tidak ada jaminan bahwa itu
akan tetap valid di masa depan. Perhatikan program pada Listing 4-8 yang
menggunakan function `first_word` dari Listing 4-7.

<Listing number="4-8" file-name="src/main.rs" caption="Menyimpan hasil dari pemanggilan function `first_word` lalu mengubah isi `String`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-08/src/main.rs:here}}
```

</Listing>

Program ini berhasil di-compile tanpa error dan juga akan begitu jika kita menggunakan `word`
setelah memanggil `s.clear()`. Karena `word` sama sekali tidak terhubung dengan state dari `s`,
`word` masih berisi nilai `5`. Kita bisa menggunakan nilai `5` itu dengan
variabel `s` untuk mencoba mengekstrak kata pertama, tapi ini akan menjadi bug
karena isi `s` telah berubah sejak kita menyimpan `5` di `word`.

Harus mengkhawatirkan indeks di `word` yang tidak sinkron dengan data di
`s` itu melelahkan dan rawan error! Mengelola indeks-indeks ini bahkan lebih rapuh jika
kita menulis function `second_word`. Signature-nya harus terlihat seperti ini:

```rust,ignore
fn second_word(s: &String) -> (usize, usize) {
```

Sekarang kita melacak indeks awal _dan_ akhir, dan kita punya lebih banyak lagi
nilai yang dihitung dari data dalam state tertentu tapi sama sekali tidak terikat
dengan state tersebut. Kita punya tiga variabel tak terkait yang berkeliaran dan perlu
dijaga tetap sinkron.

Untungnya, Rust punya solusi untuk masalah ini: string slice.

### String Slice

Sebuah _string slice_ adalah reference ke urutan elemen yang berdekatan dari sebuah
`String`, dan tampilannya seperti ini:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-17-slice/src/main.rs:here}}
```

Alih-alih reference ke seluruh `String`, `hello` adalah reference ke
sebagian dari `String`, yang ditentukan dalam bagian tambahan `[0..5]`. Kita membuat slice
menggunakan range di dalam kurung siku dengan menentukan
`[starting_index..ending_index]`, di mana _`starting_index`_ adalah posisi
pertama dalam slice dan _`ending_index`_ adalah satu lebihnya dari posisi terakhir
dalam slice. Secara internal, struktur data slice menyimpan posisi awal
dan panjang slice, yang sesuai dengan _`ending_index`_ dikurangi
_`starting_index`_. Jadi, dalam kasus `let world = &s[6..11];`, `world` akan
menjadi slice yang berisi pointer ke byte pada indeks 6 dari `s` dengan nilai
panjang `5`.

Gambar 4-7 menunjukkan ini dalam sebuah diagram.

<img alt="Three tables: a table representing the stack data of s, which points
to the byte at index 0 in a table of the string data &quot;hello world&quot; on
the heap. The third table represents the stack data of the slice world, which
has a length value of 5 and points to byte 6 of the heap data table."
src="img/trpl04-07.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-7: Sebuah string slice yang mereferensikan sebagian dari
`String`</span>

Dengan sintaks range `..` milik Rust, jika kamu ingin mulai dari indeks 0, kamu bisa menghilangkan
nilai sebelum dua titik. Dengan kata lain, ini setara:

```rust
let s = String::from("hello");

let slice = &s[0..2];
let slice = &s[..2];
```

Dengan cara yang sama, jika slice kamu mencakup byte terakhir dari `String`, kamu
bisa menghilangkan angka di belakangnya. Artinya ini setara:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[3..len];
let slice = &s[3..];
```

Kamu juga bisa menghilangkan kedua nilai untuk mengambil slice dari seluruh string. Jadi, ini
setara:

```rust
let s = String::from("hello");

let len = s.len();

let slice = &s[0..len];
let slice = &s[..];
```

> Catatan: Indeks range string slice harus berada pada batas karakter UTF-8 yang valid.
> Jika kamu mencoba membuat string slice di tengah-tengah karakter
> multibyte, program kamu akan berhenti dengan error.

Dengan semua informasi ini, mari kita tulis ulang `first_word` untuk mengembalikan
slice. Tipe yang menandakan "string slice" ditulis sebagai `&str`:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-18-first-word-slice/src/main.rs:here}}
```

</Listing>

Kita mendapatkan indeks untuk akhir kata dengan cara yang sama seperti pada Listing 4-7, yaitu dengan
mencari kemunculan pertama sebuah spasi. Ketika kita menemukan spasi, kita mengembalikan
string slice menggunakan awal string dan indeks spasi sebagai
indeks awal dan akhir.

Sekarang ketika kita memanggil `first_word`, kita mendapatkan kembali satu nilai yang terikat dengan
data yang mendasarinya. Nilai tersebut terdiri dari reference ke titik awal
slice dan jumlah elemen dalam slice.

Mengembalikan slice juga akan berfungsi untuk function `second_word`:

```rust,ignore
fn second_word(s: &String) -> &str {
```

Sekarang kita punya API yang lugas yang jauh lebih sulit untuk dikacaukan karena
compiler akan memastikan bahwa reference ke dalam `String` tetap valid.
Ingat bug dalam program pada Listing 4-8, ketika kita mendapatkan indeks ke
akhir kata pertama tapi kemudian mengosongkan string sehingga indeks kita menjadi tidak valid?
Kode itu secara logika salah tapi tidak menunjukkan error langsung. Masalahnya
akan muncul nanti jika kita terus mencoba menggunakan indeks kata pertama dengan
string yang sudah dikosongkan. Slice membuat bug ini mustahil dan memberi tahu kita jauh lebih cepat
bahwa ada masalah dengan kode kita. Menggunakan versi slice dari `first_word`
akan memunculkan error saat compile:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/src/main.rs:here}}
```

</Listing>

Berikut error dari compiler:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-19-slice-error/output.txt}}
```

Ingat dari aturan borrowing bahwa jika kita memiliki immutable reference ke
sesuatu, kita juga tidak bisa mengambil mutable reference. Karena `clear` perlu
memotong `String`, ia perlu mendapatkan mutable reference. `println!`
setelah pemanggilan `clear` menggunakan reference di `word`, jadi immutable
reference tersebut harus masih aktif pada titik itu. Rust melarang mutable
reference di `clear` dan immutable reference di `word` ada pada
waktu yang sama, dan kompilasi gagal. Rust tidak hanya membuat API kita lebih mudah digunakan,
tapi juga telah menghilangkan seluruh kelas error saat compile!

<!-- Old headings. Do not remove or links may break. -->

<a id="string-literals-are-slices"></a>

#### String Literal sebagai Slice

Ingat bahwa kita membahas string literal yang disimpan di dalam binary. Sekarang
setelah kita tahu tentang slice, kita bisa memahami string literal dengan benar:

```rust
let s = "Hello, world!";
```

Tipe dari `s` di sini adalah `&str`: Ini adalah slice yang menunjuk ke titik spesifik tersebut dari
binary. Inilah juga alasan string literal bersifat immutable; `&str` adalah
immutable reference.

#### String Slice sebagai Parameter

Mengetahui bahwa kamu bisa mengambil slice dari literal dan nilai `String` membawa kita ke
satu perbaikan lagi pada `first_word`, yaitu signature-nya:

```rust,ignore
fn first_word(s: &String) -> &str {
```

Seorang Rustacean yang lebih berpengalaman akan menulis signature seperti yang ditunjukkan pada Listing 4-9
sebagai gantinya karena memungkinkan kita menggunakan function yang sama pada nilai `&String`
maupun nilai `&str`.

<Listing number="4-9" caption="Memperbaiki function `first_word` dengan menggunakan string slice untuk tipe parameter `s`">

```rust,ignore
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:here}}
```

</Listing>

Jika kita memiliki string slice, kita bisa meneruskannya langsung. Jika kita memiliki `String`, kita
bisa meneruskan slice dari `String` tersebut atau reference ke `String` tersebut. Fleksibilitas
ini memanfaatkan deref coercion, sebuah fitur yang akan kita bahas di
bagian [“Using Deref Coercions in Functions and Methods”][deref-coercions]<!--
ignore --> di Bab 15.

Mendefinisikan function untuk menerima string slice alih-alih reference ke `String`
membuat API kita lebih umum dan berguna tanpa kehilangan fungsionalitas apa pun:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-09/src/main.rs:usage}}
```

</Listing>

### Slice Lainnya

String slice, seperti yang mungkin kamu bayangkan, khusus untuk string. Tapi ada
tipe slice yang lebih umum juga. Perhatikan array ini:

```rust
let a = [1, 2, 3, 4, 5];
```

Sama seperti kita mungkin ingin mereferensikan sebagian dari string, kita mungkin ingin mereferensikan
sebagian dari array. Kita melakukannya seperti ini:

```rust
let a = [1, 2, 3, 4, 5];

let slice = &a[1..3];

assert_eq!(slice, &[2, 3]);
```

Slice ini memiliki tipe `&[i32]`. Ia bekerja dengan cara yang sama seperti string slice, yaitu dengan
menyimpan reference ke elemen pertama dan sebuah panjang. Kamu akan menggunakan jenis
slice ini untuk berbagai macam collection lainnya. Kita akan membahas collection ini secara
detail ketika kita membahas vector di Bab 8.

## Ringkasan

Konsep ownership, borrowing, dan slice memastikan keamanan memori dalam program Rust saat compile time. Bahasa Rust memberimu kendali atas penggunaan memori dengan cara yang sama seperti bahasa pemrograman sistem lainnya. Tapi dengan adanya pemilik data yang otomatis membersihkan data tersebut ketika pemiliknya keluar dari scope, artinya kamu tidak perlu menulis dan men-debug kode tambahan untuk mendapatkan kendali ini.

Ownership memengaruhi banyak bagian lain dari cara kerja Rust, jadi kita akan membahas konsep-konsep ini lebih lanjut di sepanjang sisa buku ini. Mari kita lanjut ke Bab 5 dan melihat cara mengelompokkan potongan-potongan data bersama dalam sebuah `struct`.

[ch13]: ch13-02-iterators.html
[ch6]: ch06-02-match.html#patterns-that-bind-to-values
[strings]: ch08-02-strings.html#storing-utf-8-encoded-text-with-strings
[deref-coercions]: ch15-02-deref.html#using-deref-coercions-in-functions-and-methods
