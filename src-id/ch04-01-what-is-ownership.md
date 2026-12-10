## Apa Itu Ownership?

_Ownership_ adalah seperangkat aturan yang mengatur bagaimana program Rust mengelola memori. Semua program harus mengelola cara mereka menggunakan memori komputer saat berjalan. Beberapa bahasa memiliki garbage collection yang secara berkala mencari memori yang sudah tidak terpakai saat program berjalan; di bahasa lain, programmer harus secara eksplisit mengalokasikan dan membebaskan memori. Rust menggunakan pendekatan ketiga: Memori dikelola melalui sistem ownership dengan seperangkat aturan yang diperiksa oleh compiler. Jika ada aturan yang dilanggar, program tidak akan compile. Tidak ada fitur ownership yang akan memperlambat program kamu saat berjalan.

Karena ownership adalah konsep baru bagi banyak programmer, memang butuh waktu untuk terbiasa. Kabar baiknya adalah semakin berpengalaman kamu dengan Rust dan aturan sistem ownership, semakin mudah kamu secara alami mengembangkan kode yang aman dan efisien. Teruslah berlatih!

Ketika kamu memahami ownership, kamu akan memiliki fondasi yang kokoh untuk memahami fitur-fitur yang membuat Rust unik. Di bab ini, kamu akan mempelajari ownership dengan mengerjakan beberapa contoh yang berfokus pada struktur data yang sangat umum: string.

> ### Stack dan Heap
>
> Banyak bahasa pemrograman tidak menuntut kamu untuk sering memikirkan stack dan heap. Tapi dalam bahasa pemrograman sistem seperti Rust, apakah sebuah nilai berada di stack atau heap memengaruhi bagaimana bahasa berperilaku dan mengapa kamu harus membuat keputusan tertentu. Bagian-bagian ownership akan dijelaskan terkait dengan stack dan heap nanti di bab ini, jadi berikut adalah penjelasan singkat sebagai persiapan.
>
> Baik stack maupun heap adalah bagian dari memori yang tersedia untuk kode kamu gunakan saat runtime, tetapi keduanya terstruktur dengan cara yang berbeda. Stack menyimpan nilai sesuai urutan diterimanya dan menghapus nilai dalam urutan sebaliknya. Ini disebut sebagai _last in, first out (LIFO)_. Bayangkan tumpukan piring: Ketika kamu menambah piring, kamu meletakkannya di atas tumpukan, dan ketika kamu membutuhkan piring, kamu mengambilnya dari atas. Menambah atau menghapus piring dari tengah atau bawah tidak akan berjalan baik! Menambah data disebut _pushing onto the stack_, dan menghapus data disebut _popping off the stack_. Semua data yang disimpan di stack harus memiliki ukuran yang diketahui dan tetap. Data dengan ukuran yang tidak diketahui saat compile time atau ukuran yang mungkin berubah harus disimpan di heap.
>
> Heap kurang terorganisir: Ketika kamu meletakkan data di heap, kamu meminta sejumlah ruang tertentu. Memory allocator menemukan tempat kosong di heap yang cukup besar, menandainya sebagai sedang digunakan, dan mengembalikan sebuah _pointer_, yaitu alamat lokasi tersebut. Proses ini disebut _allocating on the heap_ dan kadang disingkat menjadi _allocating_ saja (pushing nilai ke stack tidak dianggap allocating). Karena pointer ke heap memiliki ukuran yang diketahui dan tetap, kamu dapat menyimpan pointer tersebut di stack, tetapi ketika kamu menginginkan data yang sebenarnya, kamu harus mengikuti pointer tersebut. Bayangkan sedang duduk di restoran. Ketika kamu masuk, kamu menyebutkan jumlah orang dalam kelompokmu, dan host mencari meja kosong yang muat untuk semua orang dan mengantarmu ke sana. Jika seseorang dalam kelompokmu datang terlambat, mereka bisa bertanya di mana kamu duduk untuk menemukanmu.
>
> Pushing ke stack lebih cepat daripada allocating di heap karena allocator tidak pernah harus mencari tempat untuk menyimpan data baru; lokasi itu selalu di atas stack. Sebagai perbandingan, mengalokasikan ruang di heap membutuhkan lebih banyak kerja karena allocator harus terlebih dahulu menemukan ruang yang cukup besar untuk menampung data dan kemudian melakukan pembukuan untuk mempersiapkan alokasi berikutnya.
>
> Mengakses data di heap umumnya lebih lambat daripada mengakses data di stack karena kamu harus mengikuti pointer untuk mencapainya. Prosesor modern lebih cepat jika mereka tidak banyak melompat di memori. Melanjutkan analogi, pertimbangkan pelayan di restoran yang mengambil pesanan dari banyak meja. Paling efisien untuk mengambil semua pesanan di satu meja sebelum pindah ke meja berikutnya. Mengambil pesanan dari meja A, lalu pesanan dari meja B, lalu dari A lagi, dan kemudian dari B lagi akan menjadi proses yang jauh lebih lambat. Dengan cara yang sama, prosesor biasanya dapat melakukan tugasnya lebih baik jika ia bekerja pada data yang dekat dengan data lain (seperti di stack) daripada yang lebih jauh (seperti yang bisa terjadi di heap).
>
> Ketika kode kamu memanggil sebuah function, nilai-nilai yang diteruskan ke function tersebut (termasuk, mungkin, pointer ke data di heap) dan variabel lokal function tersebut di-push ke stack. Ketika function selesai, nilai-nilai tersebut di-pop dari stack.
>
> Melacak bagian kode mana yang menggunakan data apa di heap, meminimalkan jumlah data duplikat di heap, dan membersihkan data yang tidak terpakai di heap agar kamu tidak kehabisan ruang adalah semua masalah yang ditangani oleh ownership. Setelah kamu memahami ownership, kamu tidak perlu sering memikirkan stack dan heap. Tetapi mengetahui bahwa tujuan utama ownership adalah mengelola data heap dapat membantu menjelaskan mengapa ia bekerja seperti itu.

### Aturan Ownership

Pertama, mari kita lihat aturan ownership. Ingatlah aturan-aturan ini saat kita mengerjakan contoh-contoh yang mengilustrasikannya:

- Setiap nilai di Rust memiliki sebuah _owner_.
- Hanya boleh ada satu owner pada satu waktu.
- Ketika owner keluar dari scope, nilai tersebut akan di-drop.

### Scope Variabel

Sekarang setelah kita melewati sintaks dasar Rust, kita tidak akan menyertakan semua kode `fn main() {` dalam contoh, jadi jika kamu mengikuti, pastikan untuk menempatkan contoh-contoh berikut di dalam function `main` secara manual. Hasilnya, contoh kita akan sedikit lebih ringkas, memungkinkan kita fokus pada detail sebenarnya daripada kode boilerplate.

Sebagai contoh pertama ownership, kita akan melihat scope dari beberapa variabel. Sebuah _scope_ adalah rentang dalam program di mana sebuah item valid. Ambil variabel berikut:

```rust
let s = "hello";
```

Variabel `s` merujuk pada string literal, di mana nilai string tersebut di-hardcode ke dalam teks program kita. Variabel ini valid dari titik di mana ia dideklarasikan hingga akhir scope saat ini. Listing 4-1 menunjukkan sebuah program dengan komentar yang menandai di mana variabel `s` akan valid.

<Listing number="4-1" caption="Sebuah variabel dan scope di mana ia valid">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-01/src/main.rs:here}}
```

</Listing>

Dengan kata lain, ada dua titik waktu penting di sini:

- Ketika `s` masuk _ke dalam_ scope, ia valid.
- Ia tetap valid sampai ia keluar _dari_ scope.

Pada titik ini, hubungan antara scope dan kapan variabel valid mirip dengan di bahasa pemrograman lain. Sekarang kita akan membangun pemahaman ini dengan memperkenalkan tipe `String`.

### Tipe `String`

Untuk mengilustrasikan aturan ownership, kita membutuhkan tipe data yang lebih kompleks daripada yang kita bahas di bagian [“Data Types”][data-types]<!-- ignore --> di Bab 3. Tipe-tipe yang dibahas sebelumnya memiliki ukuran yang diketahui, dapat disimpan di stack dan di-pop dari stack ketika scope-nya berakhir, dan dapat dengan cepat dan mudah di-copy untuk membuat instance baru yang independen jika bagian lain dari kode perlu menggunakan nilai yang sama di scope yang berbeda. Tetapi kita ingin melihat data yang disimpan di heap dan mengeksplorasi bagaimana Rust tahu kapan harus membersihkan data tersebut, dan tipe `String` adalah contoh yang bagus.

Kita akan berkonsentrasi pada bagian-bagian `String` yang berkaitan dengan ownership. Aspek-aspek ini juga berlaku untuk tipe data kompleks lainnya, baik yang disediakan oleh standard library maupun yang kamu buat sendiri. Kita akan membahas aspek `String` yang bukan tentang ownership di [Bab 8][ch8]<!-- ignore -->.

Kita sudah melihat string literal, di mana nilai string di-hardcode ke dalam program kita. String literal nyaman, tetapi tidak cocok untuk setiap situasi di mana kita mungkin ingin menggunakan teks. Salah satu alasannya adalah mereka immutable. Alasan lainnya adalah tidak setiap nilai string dapat diketahui saat kita menulis kode kita: Misalnya, bagaimana jika kita ingin mengambil input pengguna dan menyimpannya? Untuk situasi inilah Rust memiliki tipe `String`. Tipe ini mengelola data yang dialokasikan di heap dan dengan demikian dapat menyimpan sejumlah teks yang tidak kita ketahui saat compile time. Kamu dapat membuat `String` dari string literal menggunakan function `from`, seperti ini:

```rust
let s = String::from("hello");
```

Operator double colon `::` memungkinkan kita untuk menempatkan function `from` tertentu ini di bawah namespace tipe `String` daripada menggunakan semacam nama seperti `string_from`. Kita akan membahas sintaks ini lebih lanjut di bagian [“Methods”][methods]<!-- ignore --> di Bab 5, dan ketika kita membahas namespacing dengan module di [“Paths for Referring to an Item in the Module Tree”][paths-module-tree]<!-- ignore --> di Bab 7.

String jenis ini _dapat_ di-mutasi:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-01-can-mutate-string/src/main.rs:here}}
```

Jadi, apa perbedaannya di sini? Mengapa `String` dapat di-mutasi tetapi literal tidak bisa? Perbedaannya terletak pada bagaimana kedua tipe ini menangani memori.

### Memori dan Alokasi

Dalam kasus string literal, kita mengetahui isinya saat compile time, sehingga teks di-hardcode langsung ke dalam executable akhir. Inilah sebabnya string literal cepat dan efisien. Tetapi sifat-sifat ini hanya berasal dari immutability string literal. Sayangnya, kita tidak dapat menempatkan seblok memori ke dalam binary untuk setiap bagian teks yang ukurannya tidak diketahui saat compile time dan ukurannya mungkin berubah saat program berjalan.

Dengan tipe `String`, untuk mendukung sepotong teks yang mutable dan dapat tumbuh, kita perlu mengalokasikan sejumlah memori di heap, yang tidak diketahui saat compile time, untuk menampung isinya. Ini berarti:

- Memori harus diminta dari memory allocator saat runtime.
- Kita membutuhkan cara untuk mengembalikan memori ini ke allocator ketika kita selesai dengan `String` kita.

Bagian pertama dilakukan oleh kita: Ketika kita memanggil `String::from`, implementasinya meminta memori yang dibutuhkannya. Ini hampir universal di bahasa pemrograman.

Namun, bagian kedua berbeda. Dalam bahasa dengan _garbage collector (GC)_, GC melacak dan membersihkan memori yang tidak lagi digunakan, dan kita tidak perlu memikirkannya. Di sebagian besar bahasa tanpa GC, menjadi tanggung jawab kita untuk mengidentifikasi kapan memori tidak lagi digunakan dan memanggil kode untuk membebaskannya secara eksplisit, sama seperti yang kita lakukan untuk memintanya. Melakukan ini dengan benar secara historis merupakan masalah pemrograman yang sulit. Jika kita lupa, kita akan membuang-buang memori. Jika kita melakukannya terlalu awal, kita akan memiliki variabel yang tidak valid. Jika kita melakukannya dua kali, itu juga bug. Kita perlu memasangkan tepat satu `allocate` dengan tepat satu `free`.

Rust mengambil jalur yang berbeda: Memori secara otomatis dikembalikan setelah variabel yang memilikinya keluar dari scope. Berikut adalah versi contoh scope kita dari Listing 4-1 menggunakan `String` alih-alih string literal:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-02-string-scope/src/main.rs:here}}
```

Ada titik alami di mana kita dapat mengembalikan memori yang dibutuhkan `String` kita ke allocator: ketika `s` keluar dari scope. Ketika sebuah variabel keluar dari scope, Rust memanggil function khusus untuk kita. Function ini disebut `drop`, dan di sinilah penulis `String` dapat menempatkan kode untuk mengembalikan memori. Rust memanggil `drop` secara otomatis pada kurung kurawal penutup.

> Catatan: Di C++, pola dealokasi resource di akhir lifetime sebuah item ini kadang disebut _Resource Acquisition Is Initialization (RAII)_. Function `drop` di Rust akan familiar bagi kamu jika kamu pernah menggunakan pola RAII.

Pola ini memiliki dampak yang mendalam pada cara kode Rust ditulis. Mungkin terlihat sederhana sekarang, tetapi perilaku kode bisa tidak terduga dalam situasi yang lebih rumit ketika kita ingin memiliki beberapa variabel yang menggunakan data yang telah kita alokasikan di heap. Mari kita eksplorasi beberapa situasi tersebut sekarang.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-move"></a>

#### Variabel dan Data yang Berinteraksi dengan Move

Beberapa variabel dapat berinteraksi dengan data yang sama dengan cara yang berbeda di Rust. Listing 4-2 menunjukkan contoh menggunakan integer.

<Listing number="4-2" caption="Menetapkan nilai integer dari variabel `x` ke `y`">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-02/src/main.rs:here}}
```

</Listing>

Kita mungkin bisa menebak apa yang dilakukan ini: “Ikat nilai `5` ke `x`; lalu, buat salinan nilai di `x` dan ikat ke `y`.” Sekarang kita memiliki dua variabel, `x` dan `y`, dan keduanya sama dengan `5`. Ini memang yang terjadi, karena integer adalah nilai sederhana dengan ukuran yang diketahui dan tetap, dan kedua nilai `5` ini di-push ke stack.

Sekarang mari kita lihat versi `String`:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-03-string-move/src/main.rs:here}}
```

Ini terlihat sangat mirip, jadi kita mungkin mengira cara kerjanya akan sama: Yaitu, baris kedua akan membuat salinan nilai di `s1` dan mengikatnya ke `s2`. Tapi bukan itu yang sebenarnya terjadi.

Lihat Gambar 4-1 untuk melihat apa yang terjadi pada `String` di balik layar. Sebuah `String` terdiri dari tiga bagian, ditunjukkan di sebelah kiri: sebuah pointer ke memori yang menampung isi string, sebuah length, dan sebuah capacity. Kelompok data ini disimpan di stack. Di sebelah kanan adalah memori di heap yang menampung isinya.

<img alt="Two tables: the first table contains the representation of s1 on the
stack, consisting of its length (5), capacity (5), and a pointer to the first
value in the second table. The second table contains the representation of the
string data on the heap, byte by byte." src="img/trpl04-01.svg" class="center"
style="width: 50%;" />

<span class="caption">Gambar 4-1: Representasi di memori dari sebuah `String`
yang menampung nilai `"hello"` yang diikat ke `s1`</span>

Length adalah berapa banyak memori, dalam byte, yang saat ini digunakan oleh isi `String`. Capacity adalah jumlah total memori, dalam byte, yang telah diterima `String` dari allocator. Perbedaan antara length dan capacity penting, tetapi tidak dalam konteks ini, jadi untuk sekarang, tidak apa-apa mengabaikan capacity.

Ketika kita menetapkan `s1` ke `s2`, data `String` di-copy, artinya kita menyalin pointer, length, dan capacity yang ada di stack. Kita tidak menyalin data di heap yang dirujuk oleh pointer tersebut. Dengan kata lain, representasi data di memori terlihat seperti Gambar 4-2.

<img alt="Three tables: tables s1 and s2 representing those strings on the
stack, respectively, and both pointing to the same string data on the heap."
src="img/trpl04-02.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-2: Representasi di memori dari variabel
`s2` yang memiliki salinan pointer, length, dan capacity dari `s1`</span>

Representasinya _tidak_ terlihat seperti Gambar 4-3, yang merupakan tampilan memori jika Rust malah menyalin data heap juga. Jika Rust melakukan ini, operasi `s2 = s1` bisa sangat mahal dalam hal performa runtime jika data di heap besar.

<img alt="Four tables: two tables representing the stack data for s1 and s2,
and each points to its own copy of string data on the heap."
src="img/trpl04-03.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-3: Kemungkinan lain untuk apa yang mungkin dilakukan `s2 = s1`
jika Rust menyalin data heap juga</span>

Sebelumnya, kita mengatakan bahwa ketika sebuah variabel keluar dari scope, Rust secara otomatis memanggil function `drop` dan membersihkan memori heap untuk variabel tersebut. Tetapi Gambar 4-2 menunjukkan kedua pointer data menunjuk ke lokasi yang sama. Ini adalah masalah: Ketika `s2` dan `s1` keluar dari scope, keduanya akan mencoba membebaskan memori yang sama. Ini dikenal sebagai error _double free_ dan merupakan salah satu bug keamanan memori yang kita sebutkan sebelumnya. Membebaskan memori dua kali dapat menyebabkan korupsi memori, yang berpotensi menyebabkan kerentanan keamanan.

Untuk memastikan keamanan memori, setelah baris `let s2 = s1;`, Rust menganggap `s1` tidak lagi valid. Oleh karena itu, Rust tidak perlu membebaskan apa pun ketika `s1` keluar dari scope. Lihat apa yang terjadi ketika kamu mencoba menggunakan `s1` setelah `s2` dibuat; itu tidak akan berhasil:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/src/main.rs:here}}
```

Kamu akan mendapatkan error seperti ini karena Rust mencegah kamu menggunakan reference yang sudah tidak valid:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-04-cant-use-after-move/output.txt}}
```

Jika kamu pernah mendengar istilah _shallow copy_ dan _deep copy_ saat bekerja dengan bahasa lain, konsep menyalin pointer, length, dan capacity tanpa menyalin data mungkin terdengar seperti membuat shallow copy. Tetapi karena Rust juga membatalkan variabel pertama, alih-alih disebut shallow copy, ini dikenal sebagai _move_. Dalam contoh ini, kita akan mengatakan bahwa `s1` telah _di-move_ ke `s2`. Jadi, apa yang sebenarnya terjadi ditunjukkan pada Gambar 4-4.

<img alt="Three tables: tables s1 and s2 representing those strings on the
stack, respectively, and both pointing to the same string data on the heap.
Table s1 is grayed out because s1 is no longer valid; only s2 can be used to
access the heap data." src="img/trpl04-04.svg" class="center" style="width:
50%;" />

<span class="caption">Gambar 4-4: Representasi di memori setelah `s1` telah
dibatalkan</span>

Itu menyelesaikan masalah kita! Dengan hanya `s2` yang valid, ketika ia keluar dari scope, hanya ia sendiri yang akan membebaskan memori, dan selesai.

Selain itu, ada pilihan desain yang tersirat dari ini: Rust tidak akan pernah secara otomatis membuat salinan “deep” dari data kamu. Oleh karena itu, setiap penyalinan _otomatis_ dapat diasumsikan tidak mahal dalam hal performa runtime.

#### Scope dan Assignment

Kebalikannya juga berlaku untuk hubungan antara scoping, ownership, dan memori yang dibebaskan melalui function `drop`. Ketika kamu menetapkan nilai yang sepenuhnya baru ke variabel yang sudah ada, Rust akan memanggil `drop` dan membebaskan memori nilai asli segera. Pertimbangkan kode ini, misalnya:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-04b-replacement-drop/src/main.rs:here}}
```

Kita awalnya mendeklarasikan variabel `s` dan mengikatnya ke sebuah `String` dengan nilai `"hello"`. Kemudian, kita segera membuat `String` baru dengan nilai `"ahoy"` dan menetapkannya ke `s`. Pada titik ini, tidak ada yang merujuk ke nilai asli di heap sama sekali. Gambar 4-5 mengilustrasikan data stack dan heap sekarang:

<img alt="One table representing the string value on the stack, pointing to
the second piece of string data (ahoy) on the heap, with the original string
data (hello) grayed out because it cannot be accessed anymore."
src="img/trpl04-05.svg" class="center" style="width: 50%;" />

<span class="caption">Gambar 4-5: Representasi di memori setelah nilai awal
telah sepenuhnya diganti</span>

String asli dengan demikian segera keluar dari scope. Rust akan menjalankan function `drop` padanya dan memorinya akan segera dibebaskan. Ketika kita mencetak nilainya di akhir, itu akan menjadi `"ahoy, world!"`.

<!-- Old headings. Do not remove or links may break. -->

<a id="ways-variables-and-data-interact-clone"></a>

#### Variabel dan Data yang Berinteraksi dengan Clone

Jika kita _memang_ ingin menyalin data heap dari `String` secara deep, bukan hanya data stack, kita dapat menggunakan method umum yang disebut `clone`. Kita akan membahas sintaks method di Bab 5, tetapi karena method adalah fitur umum di banyak bahasa pemrograman, kamu mungkin pernah melihatnya sebelumnya.

Berikut adalah contoh method `clone` dalam aksi:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-05-clone/src/main.rs:here}}
```

Ini berjalan dengan baik dan secara eksplisit menghasilkan perilaku yang ditunjukkan pada Gambar 4-3, di mana data heap _memang_ di-copy.

Ketika kamu melihat pemanggilan `clone`, kamu tahu bahwa beberapa kode arbitrer sedang dieksekusi dan kode tersebut mungkin mahal. Ini adalah indikator visual bahwa ada sesuatu yang berbeda sedang terjadi.

#### Data Hanya-Stack: Copy

Ada kerutan lain yang belum kita bahas. Kode ini menggunakan integer—sebagiannya ditunjukkan pada Listing 4-2—berjalan dan valid:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-06-copy/src/main.rs:here}}
```

Tetapi kode ini tampaknya bertentangan dengan apa yang baru saja kita pelajari: Kita tidak memiliki pemanggilan ke `clone`, tetapi `x` masih valid dan tidak di-move ke `y`.

Alasannya adalah tipe seperti integer yang memiliki ukuran yang diketahui saat compile time disimpan sepenuhnya di stack, sehingga salinan dari nilai sebenarnya cepat dibuat. Itu berarti tidak ada alasan kita ingin mencegah `x` menjadi valid setelah kita membuat variabel `y`. Dengan kata lain, tidak ada perbedaan antara deep dan shallow copying di sini, jadi memanggil `clone` tidak akan melakukan sesuatu yang berbeda dari shallow copying biasa, dan kita bisa menghilangkannya.

Rust memiliki anotasi khusus yang disebut trait `Copy` yang dapat kita tempatkan pada tipe yang disimpan di stack, seperti integer (kita akan membahas lebih lanjut tentang trait di [Bab 10][traits]<!-- ignore -->). Jika sebuah tipe mengimplementasikan trait `Copy`, variabel yang menggunakannya tidak di-move, melainkan di-copy secara trivial, membuatnya tetap valid setelah assignment ke variabel lain.

Rust tidak akan membiarkan kita menganotasi sebuah tipe dengan `Copy` jika tipe tersebut, atau salah satu bagiannya, telah mengimplementasikan trait `Drop`. Jika tipe tersebut membutuhkan sesuatu yang khusus terjadi ketika nilainya keluar dari scope dan kita menambahkan anotasi `Copy` ke tipe tersebut, kita akan mendapatkan error compile-time. Untuk mempelajari cara menambahkan anotasi `Copy` ke tipe kamu untuk mengimplementasikan trait tersebut, lihat [“Derivable Traits”][derivable-traits]<!-- ignore --> di Lampiran C.

Jadi, tipe apa yang mengimplementasikan trait `Copy`? Kamu dapat memeriksa dokumentasi untuk tipe yang diberikan untuk memastikan, tetapi sebagai aturan umum, setiap kelompok nilai scalar sederhana dapat mengimplementasikan `Copy`, dan tidak ada yang membutuhkan alokasi atau merupakan semacam resource yang dapat mengimplementasikan `Copy`. Berikut adalah beberapa tipe yang mengimplementasikan `Copy`:

- Semua tipe integer, seperti `u32`.
- Tipe Boolean, `bool`, dengan nilai `true` dan `false`.
- Semua tipe floating-point, seperti `f64`.
- Tipe character, `char`.
- Tuple, jika hanya berisi tipe yang juga mengimplementasikan `Copy`. Misalnya, `(i32, i32)` mengimplementasikan `Copy`, tetapi `(i32, String)` tidak.

### Ownership dan Function

Mekanisme meneruskan nilai ke sebuah function mirip dengan saat menetapkan nilai ke sebuah variabel. Meneruskan variabel ke sebuah function akan memindahkan atau menyalin, sama seperti assignment. Listing 4-3 memiliki contoh dengan beberapa anotasi yang menunjukkan di mana variabel masuk dan keluar dari scope.

<Listing number="4-3" file-name="src/main.rs" caption="Function dengan ownership dan scope yang dianotasi">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-03/src/main.rs}}
```

</Listing>

Jika kita mencoba menggunakan `s` setelah pemanggilan ke `takes_ownership`, Rust akan melempar error compile-time. Pemeriksaan statis ini melindungi kita dari kesalahan. Coba tambahkan kode ke `main` yang menggunakan `s` dan `x` untuk melihat di mana kamu dapat menggunakannya dan di mana aturan ownership mencegahmu melakukannya.

### Return Value dan Scope

Mengembalikan nilai juga dapat mentransfer ownership. Listing 4-4 menunjukkan contoh function yang mengembalikan beberapa nilai, dengan anotasi serupa seperti pada Listing 4-3.

<Listing number="4-4" file-name="src/main.rs" caption="Mentransfer ownership dari return value">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-04/src/main.rs}}
```

</Listing>

Ownership dari sebuah variabel mengikuti pola yang sama setiap kali: Menetapkan nilai ke variabel lain akan memindahkannya. Ketika variabel yang mencakup data di heap keluar dari scope, nilai tersebut akan dibersihkan oleh `drop` kecuali ownership dari data tersebut telah dipindahkan ke variabel lain.

Meskipun ini berhasil, mengambil ownership dan kemudian mengembalikan ownership dengan setiap function agak merepotkan. Bagaimana jika kita ingin membiarkan sebuah function menggunakan nilai tetapi tidak mengambil ownership? Cukup menjengkelkan bahwa apa pun yang kita lewatkan juga perlu dikembalikan jika kita ingin menggunakannya lagi, selain data apa pun yang dihasilkan dari body function yang mungkin juga ingin kita kembalikan.

Rust memang membiarkan kita mengembalikan beberapa nilai menggunakan tuple, seperti yang ditunjukkan pada Listing 4-5.

<Listing number="4-5" file-name="src/main.rs" caption="Mengembalikan ownership dari parameter">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-05/src/main.rs}}
```

</Listing>

Tapi ini terlalu banyak seremoni dan banyak kerja untuk konsep yang seharusnya umum. Untungnya bagi kita, Rust memiliki fitur untuk menggunakan nilai tanpa mentransfer ownership: reference.

[data-types]: ch03-02-data-types.html#data-types
[ch8]: ch08-02-strings.html
[traits]: ch10-02-traits.html
[derivable-traits]: appendix-03-derivable-traits.html
[methods]: ch05-03-method-syntax.html#methods
[paths-module-tree]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
