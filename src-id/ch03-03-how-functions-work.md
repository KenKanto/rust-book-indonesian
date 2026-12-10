## Functions

Function sangat umum ditemukan dalam kode Rust. Kamu sudah melihat salah satu
function terpenting dalam bahasa ini: function `main`, yang merupakan entry
point dari banyak program. Kamu juga sudah melihat keyword `fn`, yang
memungkinkanmu mendeklarasikan function baru.

Kode Rust menggunakan _snake case_ sebagai gaya konvensional untuk nama function
dan variable, di mana semua huruf ditulis kecil dan garis bawah memisahkan
kata-kata. Berikut adalah program yang berisi contoh definisi function:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-16-functions/src/main.rs}}
```

Kita mendefinisikan function di Rust dengan menuliskan `fn` diikuti nama function
dan sepasang tanda kurung. Kurung kurawal memberi tahu compiler di mana body
function dimulai dan berakhir.

Kita bisa memanggil function apa pun yang sudah kita definisikan dengan
menuliskan namanya diikuti sepasang tanda kurung. Karena `another_function`
didefinisikan di dalam program, ia bisa dipanggil dari dalam function `main`.
Perhatikan bahwa kita mendefinisikan `another_function` _setelah_ function
`main` di dalam kode sumber; kita juga bisa mendefinisikannya sebelumnya.
Rust tidak peduli di mana kamu mendefinisikan function-mu, yang penting function
tersebut didefinisikan di suatu scope yang bisa dilihat oleh pemanggilnya.

Mari kita mulai proyek binary baru bernama _functions_ untuk mengeksplorasi
function lebih jauh. Letakkan contoh `another_function` di _src/main.rs_ lalu
jalankan. Kamu seharusnya melihat output berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-16-functions/output.txt}}
```

Baris-baris tersebut dieksekusi sesuai urutan kemunculannya di dalam function
`main`. Pertama pesan “Hello, world!” dicetak, lalu `another_function` dipanggil
dan pesannya dicetak.

### Parameters

Kita bisa mendefinisikan function agar memiliki _parameter_, yaitu variable
khusus yang merupakan bagian dari signature sebuah function. Ketika sebuah
function memiliki parameter, kamu bisa memberinya nilai konkret untuk
parameter-parameter tersebut. Secara teknis, nilai konkret itu disebut
_arguments_, tetapi dalam percakapan sehari-hari, orang cenderung menggunakan
kata _parameter_ dan _argument_ secara bergantian, baik untuk variable di dalam
definisi function maupun untuk nilai konkret yang diberikan saat kamu memanggil
sebuah function.

Pada versi `another_function` ini kita menambahkan satu parameter:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/src/main.rs}}
```

Coba jalankan program ini; kamu seharusnya mendapatkan output berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-17-functions-with-parameters/output.txt}}
```

Deklarasi `another_function` memiliki satu parameter bernama `x`. Tipe dari `x`
ditentukan sebagai `i32`. Ketika kita memberikan `5` ke `another_function`,
macro `println!` menempatkan `5` di posisi sepasang kurung kurawal yang berisi
`x` pada format string.

Dalam signature function, kamu _wajib_ mendeklarasikan tipe setiap parameter.
Ini adalah keputusan yang disengaja dalam desain Rust: mewajibkan anotasi tipe
pada definisi function berarti compiler hampir tidak pernah membutuhkanmu untuk
menggunakannya di tempat lain dalam kode untuk menebak tipe apa yang kamu
maksud. Compiler juga bisa memberikan pesan error yang lebih membantu jika ia
tahu tipe apa yang diharapkan oleh function tersebut.

Ketika mendefinisikan beberapa parameter, pisahkan deklarasi parameter dengan
koma, seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/src/main.rs}}
```

Contoh ini membuat function bernama `print_labeled_measurement` dengan dua
parameter. Parameter pertama bernama `value` dan bertipe `i32`. Parameter kedua
bernama `unit_label` dan bertipe `char`. Function tersebut lalu mencetak teks
yang berisi `value` dan `unit_label`.

Mari kita coba jalankan kode ini. Ganti program yang saat ini ada di file
_src/main.rs_ proyek _functions_-mu dengan contoh sebelumnya lalu jalankan
menggunakan `cargo run`:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-18-functions-with-multiple-parameters/output.txt}}
```

Karena kita memanggil function tersebut dengan `5` sebagai nilai untuk `value`
dan `'h'` sebagai nilai untuk `unit_label`, output program berisi nilai-nilai
tersebut.

### Statements and Expressions

Body function tersusun dari serangkaian statement yang opsional diakhiri dengan
sebuah expression. Sejauh ini, function yang kita bahas belum menyertakan
expression di akhir, tetapi kamu sudah melihat expression sebagai bagian dari
sebuah statement. Karena Rust adalah bahasa berbasis expression, perbedaan ini
penting untuk dipahami. Bahasa lain tidak memiliki perbedaan yang sama, jadi
mari kita lihat apa itu statement dan expression serta bagaimana perbedaannya
memengaruhi body function.

- _Statements_ adalah instruksi yang melakukan suatu aksi dan tidak
  mengembalikan nilai.
- _Expressions_ dievaluasi menjadi sebuah nilai hasil.

Mari kita lihat beberapa contoh.

Sebenarnya kita sudah menggunakan statement dan expression. Membuat variable dan
memberinya nilai dengan keyword `let` adalah sebuah statement. Pada Listing 3-1,
`let y = 6;` adalah sebuah statement.

<Listing number="3-1" file-name="src/main.rs" caption="Deklarasi function `main` yang berisi satu statement">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-01/src/main.rs}}
```

</Listing>

Definisi function juga merupakan statement; seluruh contoh sebelumnya adalah
sebuah statement tersendiri. (Seperti yang akan kita lihat sebentar lagi,
memanggil function bukanlah statement.)

Statement tidak mengembalikan nilai. Oleh karena itu, kamu tidak bisa
menetapkan statement `let` ke variable lain, seperti yang dicoba dilakukan kode
berikut; kamu akan mendapatkan error:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/src/main.rs}}
```

Ketika kamu menjalankan program ini, error yang kamu dapatkan akan terlihat
seperti ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-19-statements-vs-expressions/output.txt}}
```

Statement `let y = 6` tidak mengembalikan nilai, jadi tidak ada apa pun untuk
diikat oleh `x`. Ini berbeda dari yang terjadi di bahasa lain, seperti C dan
Ruby, di mana assignment mengembalikan nilai dari assignment tersebut. Di
bahasa-bahasa itu, kamu bisa menulis `x = y = 6` dan membuat baik `x` maupun `y`
bernilai `6`; hal itu tidak berlaku di Rust.

Expression dievaluasi menjadi sebuah nilai dan membentuk sebagian besar sisa
kode yang akan kamu tulis di Rust. Pertimbangkan operasi matematika, seperti
`5 + 6`, yang merupakan expression yang dievaluasi menjadi nilai `11`.
Expression bisa menjadi bagian dari statement: Pada Listing 3-1, `6` dalam
statement `let y = 6;` adalah expression yang dievaluasi menjadi nilai `6`.
Memanggil function adalah expression. Memanggil macro adalah expression. Blok
scope baru yang dibuat dengan kurung kurawal adalah expression, misalnya:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-20-blocks-are-expressions/src/main.rs}}
```

Expression ini:

```rust,ignore
{
    let x = 3;
    x + 1
}
```

adalah sebuah blok yang, dalam kasus ini, dievaluasi menjadi `4`. Nilai itu
diikat ke `y` sebagai bagian dari statement `let`. Perhatikan baris `x + 1` tanpa
titik koma di akhir, yang berbeda dari sebagian besar baris yang sudah kamu
lihat sejauh ini. Expression tidak menyertakan titik koma di akhir. Jika kamu
menambahkan titik koma di akhir sebuah expression, kamu mengubahnya menjadi
statement, dan ia tidak akan mengembalikan nilai. Ingatlah hal ini saat kamu
mengeksplorasi return value dan expression function selanjutnya.

### Functions with Return Values

Function bisa mengembalikan nilai ke kode yang memanggilnya. Kita tidak memberi
nama pada return value, tetapi kita harus mendeklarasikan tipenya setelah tanda
panah (`->`). Di Rust, return value dari function sama artinya dengan nilai
expression terakhir di dalam blok body sebuah function. Kamu bisa melakukan
return lebih awal dari sebuah function dengan menggunakan keyword `return` dan
menentukan sebuah nilai, tetapi sebagian besar function mengembalikan expression
terakhir secara implisit. Berikut adalah contoh function yang mengembalikan
sebuah nilai:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/src/main.rs}}
```

Tidak ada pemanggilan function, macro, atau bahkan statement `let` di dalam
function `five`—hanya angka `5` itu sendiri. Itu adalah function yang sepenuhnya
valid di Rust. Perhatikan bahwa tipe return function juga ditentukan, yaitu
`-> i32`. Coba jalankan kode ini; outputnya seharusnya terlihat seperti ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-21-function-return-values/output.txt}}
```

`5` di dalam `five` adalah return value function tersebut, itulah sebabnya tipe
return-nya adalah `i32`. Mari kita periksa ini lebih detail. Ada dua bagian
penting: Pertama, baris `let x = five();` menunjukkan bahwa kita menggunakan
return value sebuah function untuk menginisialisasi sebuah variable. Karena
function `five` mengembalikan `5`, baris tersebut sama dengan berikut:

```rust
let x = 5;
```

Kedua, function `five` tidak memiliki parameter dan mendefinisikan tipe return
value, tetapi body function-nya hanyalah `5` sendirian tanpa titik koma karena
ia adalah expression yang nilainya ingin kita kembalikan.

Mari kita lihat contoh lain:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-22-function-parameter-and-return/src/main.rs}}
```

Menjalankan kode ini akan mencetak `The value of x is: 6`. Tetapi apa yang
terjadi jika kita menempatkan titik koma di akhir baris yang berisi `x + 1`,
mengubahnya dari expression menjadi statement?

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/src/main.rs}}
```

Meng-compile kode ini akan menghasilkan error, sebagai berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-23-statements-dont-return-values/output.txt}}
```

Pesan error utamanya, `mismatched types`, mengungkapkan masalah inti pada kode
ini. Definisi function `plus_one` menyatakan bahwa ia akan mengembalikan `i32`,
tetapi statement tidak dievaluasi menjadi sebuah nilai, yang dinyatakan oleh
`()`, yaitu unit type. Oleh karena itu, tidak ada yang dikembalikan, yang
bertentangan dengan definisi function dan menghasilkan error. Pada output ini,
Rust memberikan pesan yang mungkin bisa membantu memperbaiki masalah ini: ia
menyarankan untuk menghapus titik koma, yang akan memperbaiki error tersebut.
