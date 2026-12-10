## Variables and Mutability

Seperti yang disebutkan di bagian [“Storing Values with
Variables”][storing-values-with-variables]<!-- ignore -->, secara default,
variable bersifat immutable. Ini adalah salah satu dari banyak dorongan yang
Rust berikan kepadamu agar kamu menulis kode dengan cara yang memanfaatkan
keamanan dan konkurensi yang mudah yang ditawarkan Rust. Namun, kamu tetap
punya opsi untuk membuat variable-mu mutable. Mari kita jelajahi bagaimana dan
mengapa Rust mendorongmu untuk lebih memilih immutability dan mengapa kadang
kamu mungkin ingin menyimpang dari itu.

Ketika sebuah variable bersifat immutable, setelah sebuah nilai diikat ke
sebuah nama, kamu tidak bisa mengubah nilai tersebut. Untuk mengilustrasikan
hal ini, buatlah proyek baru bernama _variables_ di direktori _projects_-mu
dengan menggunakan `cargo new variables`.

Lalu, di direktori _variables_ yang baru, buka _src/main.rs_ dan ganti kodenya
dengan kode berikut, yang belum akan bisa di-compile:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/src/main.rs}}
```

Simpan dan jalankan programnya menggunakan `cargo run`. Kamu seharusnya
mendapatkan pesan error terkait error immutability, seperti yang ditunjukkan
pada output ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-01-variables-are-immutable/output.txt}}
```

Contoh ini menunjukkan bagaimana compiler membantumu menemukan error di
programmu. Error compiler bisa membuat frustrasi, tapi sebenarnya itu hanya
berarti programmu belum dengan aman melakukan apa yang kamu inginkan; itu
_bukan_ berarti kamu bukan programmer yang baik! Rustacean berpengalaman pun
masih mendapatkan error compiler.

Kamu menerima pesan error `` cannot assign twice to immutable variable `x` ``
karena kamu mencoba memberikan nilai kedua ke variable `x` yang immutable.

Penting bagi kita untuk mendapatkan error saat compile-time ketika kita
mencoba mengubah nilai yang ditetapkan sebagai immutable, karena situasi
inilah yang bisa menyebabkan bug. Jika satu bagian kode kita beroperasi dengan
asumsi bahwa sebuah nilai tidak akan pernah berubah dan bagian lain kode kita
mengubah nilai tersebut, mungkin saja bagian pertama kode tidak akan melakukan
apa yang dirancang untuk dilakukannya. Penyebab bug semacam ini bisa sulit
dilacak setelah kejadian, terutama ketika bagian kode kedua hanya mengubah
nilai tersebut _kadang-kadang_. Compiler Rust menjamin bahwa ketika kamu
menyatakan sebuah nilai tidak akan berubah, nilai itu benar-benar tidak akan
berubah, jadi kamu tidak perlu melacaknya sendiri. Kode-mu jadi lebih mudah
untuk dipahami.

Tapi mutability bisa sangat berguna dan bisa membuat kode lebih nyaman ditulis.
Meskipun variable secara default immutable, kamu bisa membuatnya mutable dengan
menambahkan `mut` di depan nama variable seperti yang kamu lakukan di [Bab
2][storing-values-with-variables]<!-- ignore -->. Menambahkan `mut` juga
menyampaikan niat kepada pembaca kode di masa depan dengan menunjukkan bahwa
bagian lain kode akan mengubah nilai variable ini.

Sebagai contoh, mari kita ubah _src/main.rs_ menjadi berikut:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/src/main.rs}}
```

Ketika kita menjalankan programnya sekarang, kita mendapatkan ini:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-02-adding-mut/output.txt}}
```

Kita diperbolehkan mengubah nilai yang diikat ke `x` dari `5` menjadi `6`
ketika `mut` digunakan. Pada akhirnya, memutuskan apakah akan menggunakan
mutability atau tidak terserah kamu dan bergantung pada apa yang menurutmu
paling jelas dalam situasi tertentu.

<!-- Old headings. Do not remove or links may break. -->
<a id="constants"></a>

### Declaring Constants

Seperti variable immutable, _constants_ adalah nilai yang diikat ke sebuah nama
dan tidak diperbolehkan berubah, tapi ada beberapa perbedaan antara constants
dan variable.

Pertama, kamu tidak diperbolehkan menggunakan `mut` dengan constants.
Constants bukan hanya immutable secara default—mereka selalu immutable. Kamu
mendeklarasikan constants menggunakan keyword `const` alih-alih keyword `let`,
dan tipe dari nilainya _harus_ dianotasi. Kita akan membahas tipe dan anotasi
tipe di bagian berikutnya, [“Data Types”][data-types]<!-- ignore -->, jadi
jangan khawatir tentang detailnya sekarang. Cukup ketahui bahwa kamu harus
selalu menganotasi tipenya.

Constants bisa dideklarasikan di scope mana pun, termasuk scope global, yang
membuatnya berguna untuk nilai-nilai yang perlu diketahui oleh banyak bagian
kode.

Perbedaan terakhir adalah constants hanya bisa diatur ke constant expression,
bukan hasil dari nilai yang hanya bisa dihitung saat runtime.

Berikut adalah contoh deklarasi constant:

```rust
const THREE_HOURS_IN_SECONDS: u32 = 60 * 60 * 3;
```

Nama constant-nya adalah `THREE_HOURS_IN_SECONDS`, dan nilainya diatur ke hasil
perkalian 60 (jumlah detik dalam satu menit) dengan 60 (jumlah menit dalam satu
jam) dengan 3 (jumlah jam yang ingin kita hitung dalam program ini). Konvensi
penamaan Rust untuk constants adalah menggunakan huruf kapital semua dengan
garis bawah di antara kata-kata. Compiler mampu mengevaluasi sekumpulan
operasi terbatas saat compile time, yang memungkinkan kita memilih untuk
menuliskan nilai ini dengan cara yang lebih mudah dipahami dan diverifikasi,
daripada mengatur constant ini ke nilai 10.800. Lihat [bagian Rust Reference
tentang constant evaluation][const-eval] untuk informasi lebih lanjut tentang
operasi apa saja yang bisa digunakan saat mendeklarasikan constants.

Constants berlaku selama seluruh waktu program berjalan, dalam scope di mana
mereka dideklarasikan. Properti ini membuat constants berguna untuk nilai-nilai
di domain aplikasimu yang mungkin perlu diketahui oleh banyak bagian program,
seperti jumlah poin maksimum yang boleh diperoleh pemain game mana pun, atau
kecepatan cahaya.

Menamai nilai hardcoded yang digunakan di seluruh programmu sebagai constants
berguna untuk menyampaikan makna nilai tersebut kepada pemelihara kode di masa
depan. Ini juga membantu karena hanya ada satu tempat di kodemu yang perlu
diubah jika nilai hardcoded tersebut perlu diperbarui di masa depan.

### Shadowing

Seperti yang kamu lihat di tutorial guessing game di [Bab
2][comparing-the-guess-to-the-secret-number]<!-- ignore -->, kamu bisa
mendeklarasikan variable baru dengan nama yang sama dengan variable sebelumnya.
Rustacean mengatakan bahwa variable pertama di-_shadow_ oleh variable kedua,
yang berarti variable kedua adalah yang akan dilihat compiler ketika kamu
menggunakan nama variable tersebut. Efektifnya, variable kedua menutupi
variable pertama, mengambil semua penggunaan nama variable tersebut untuk
dirinya sendiri sampai ia sendiri di-shadow atau scope berakhir. Kita bisa
men-shadow sebuah variable dengan menggunakan nama variable yang sama dan
mengulangi penggunaan keyword `let` sebagai berikut:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/src/main.rs}}
```

Program ini pertama-tama mengikat `x` ke nilai `5`. Lalu, ia membuat variable
baru `x` dengan mengulangi `let x =`, mengambil nilai aslinya dan menambahkan
`1` sehingga nilai `x` menjadi `6`. Lalu, di dalam scope dalam yang dibuat
dengan kurung kurawal, statement `let` ketiga juga men-shadow `x` dan membuat
variable baru, mengalikan nilai sebelumnya dengan `2` sehingga `x` bernilai
`12`. Ketika scope itu berakhir, shadowing di dalam berakhir dan `x` kembali
menjadi `6`. Ketika kita menjalankan program ini, ia akan menampilkan berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-03-shadowing/output.txt}}
```

Shadowing berbeda dari menandai variable sebagai `mut` karena kita akan
mendapatkan error saat compile-time jika kita secara tidak sengaja mencoba
menetapkan ulang variable ini tanpa menggunakan keyword `let`. Dengan
menggunakan `let`, kita bisa melakukan beberapa transformasi pada sebuah nilai
tapi membuat variable tersebut immutable setelah transformasi tersebut selesai.

Perbedaan lain antara `mut` dan shadowing adalah karena kita efektifnya
membuat variable baru ketika kita menggunakan keyword `let` lagi, kita bisa
mengubah tipe dari nilainya tapi menggunakan nama yang sama. Sebagai contoh,
misalkan program kita meminta pengguna menunjukkan berapa banyak spasi yang
mereka inginkan di antara beberapa teks dengan memasukkan karakter spasi, dan
lalu kita ingin menyimpan input tersebut sebagai angka:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-04-shadowing-can-change-types/src/main.rs:here}}
```

Variable `spaces` pertama bertipe string, dan variable `spaces` kedua bertipe
angka. Shadowing dengan demikian menyelamatkan kita dari keharusan membuat nama
yang berbeda, seperti `spaces_str` dan `spaces_num`; sebagai gantinya, kita
bisa menggunakan kembali nama `spaces` yang lebih sederhana. Namun, jika kita
mencoba menggunakan `mut` untuk ini, seperti yang ditunjukkan di sini, kita
akan mendapatkan error saat compile-time:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/src/main.rs:here}}
```

Error-nya mengatakan kita tidak diperbolehkan mengubah tipe sebuah variable:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-05-mut-cant-change-types/output.txt}}
```

Sekarang setelah kita menjelajahi bagaimana variable bekerja, mari kita lihat
lebih banyak tipe data yang bisa dimilikinya.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[data-types]: ch03-02-data-types.html#data-types
[storing-values-with-variables]: ch02-00-guessing-game-tutorial.html#storing-values-with-variables
[const-eval]: ../reference/const_eval.html
