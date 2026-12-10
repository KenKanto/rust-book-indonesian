## Bekerja dengan Environment Variable

Kita akan meningkatkan binary `minigrep` dengan menambahkan fitur tambahan: opsi untuk pencarian yang tidak membedakan huruf besar-kecil (case-insensitive) yang bisa diaktifkan pengguna lewat environment variable. Kita bisa saja menjadikan fitur ini sebagai opsi command line dan mengharuskan pengguna memasukkannya setiap kali ingin menggunakannya, tetapi dengan menjadikannya environment variable, kita membiarkan pengguna mengatur environment variable sekali saja dan semua pencarian mereka menjadi case-insensitive di sesi terminal tersebut.

<!-- Old headings. Do not remove or links may break. -->
<a id="writing-a-failing-test-for-the-case-insensitive-search-function"></a>

### Menulis Test yang Gagal untuk Pencarian Case-Insensitive

Pertama-tama kita menambahkan function baru `search_case_insensitive` ke library `minigrep` yang akan dipanggil ketika environment variable memiliki nilai. Kita akan tetap mengikuti proses TDD, jadi langkah pertama lagi-lagi adalah menulis test yang gagal. Kita akan menambahkan test baru untuk function `search_case_insensitive` yang baru dan mengganti nama test lama kita dari `one_result` menjadi `case_sensitive` untuk memperjelas perbedaan antara kedua test tersebut, seperti yang ditunjukkan pada Listing 12-20.

<Listing number="12-20" file-name="src/lib.rs" caption="Menambahkan test baru yang gagal untuk function case-insensitive yang akan kita tambahkan">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-20/src/lib.rs:here}}
```

</Listing>

Perhatikan bahwa kita juga telah mengubah `contents` pada test lama. Kita telah menambahkan baris baru dengan teks `"Duct tape."` menggunakan huruf _D_ kapital yang seharusnya tidak cocok dengan query `"duct"` ketika kita mencari secara case-sensitive. Mengubah test lama dengan cara ini membantu memastikan bahwa kita tidak secara tidak sengaja merusak fungsionalitas pencarian case-sensitive yang sudah kita implementasikan. Test ini seharusnya lulus sekarang dan harus tetap lulus saat kita mengerjakan pencarian case-insensitive.

Test baru untuk pencarian case-_insensitive_ menggunakan `"rUsT"` sebagai query-nya. Pada function `search_case_insensitive` yang akan kita tambahkan, query `"rUsT"` seharusnya cocok dengan baris yang berisi `"Rust:"` dengan huruf _R_ kapital dan cocok dengan baris `"Trust me."` meskipun keduanya memiliki kapitalisasi yang berbeda dari query. Inilah test yang gagal kita, dan test ini akan gagal di-compile karena kita belum mendefinisikan function `search_case_insensitive`. Silakan tambahkan implementasi kerangka yang selalu mengembalikan vector kosong, mirip dengan cara yang kita lakukan untuk function `search` pada Listing 12-16 untuk melihat test tersebut compile dan gagal.

### Mengimplementasikan Function `search_case_insensitive`

Function `search_case_insensitive`, yang ditunjukkan pada Listing 12-21, akan hampir sama dengan function `search`. Satu-satunya perbedaan adalah kita akan mengubah `query` dan setiap `line` menjadi huruf kecil sehingga apa pun kapitalisasi argumen input, keduanya akan memiliki kapitalisasi yang sama ketika kita memeriksa apakah baris tersebut berisi query.

<Listing number="12-21" file-name="src/lib.rs" caption="Mendefinisikan function `search_case_insensitive` untuk mengubah query dan line menjadi huruf kecil sebelum membandingkannya">

```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-21/src/lib.rs:here}}
```

</Listing>

Pertama, kita mengubah string `query` menjadi huruf kecil dan menyimpannya dalam variable baru dengan nama yang sama, men-shadow `query` yang asli. Memanggil `to_lowercase` pada query diperlukan agar tidak peduli apakah query pengguna adalah `"rust"`, `"RUST"`, `"Rust"`, atau `"rUsT"`, kita akan memperlakukan query tersebut seolah-olah `"rust"` dan tidak membedakan huruf besar-kecil. Meskipun `to_lowercase` akan menangani Unicode dasar, ia tidak akan 100 persen akurat. Jika kita menulis aplikasi sungguhan, kita ingin melakukan sedikit lebih banyak pekerjaan di sini, tetapi bagian ini tentang environment variable, bukan Unicode, jadi kita biarkan saja di sini.

Perhatikan bahwa `query` sekarang adalah `String` bukan string slice karena memanggil `to_lowercase` membuat data baru alih-alih mereferensikan data yang sudah ada. Misalnya, query adalah `"rUsT"`: string slice tersebut tidak berisi huruf `u` atau `t` kecil untuk kita gunakan, jadi kita harus mengalokasikan `String` baru yang berisi `"rust"`. Ketika kita meneruskan `query` sebagai argumen ke method `contains` sekarang, kita perlu menambahkan ampersand karena signature `contains` didefinisikan untuk menerima string slice.

Selanjutnya, kita menambahkan panggilan ke `to_lowercase` pada setiap `line` untuk mengubah semua karakter menjadi huruf kecil. Sekarang setelah kita mengonversi `line` dan `query` menjadi huruf kecil, kita akan menemukan kecocokan tidak peduli apa pun kapitalisasi query-nya.

Mari kita lihat apakah implementasi ini lulus test:

```console
{{#include ../listings/ch12-an-io-project/listing-12-21/output.txt}}
```

Bagus! Test-nya lulus. Sekarang mari kita panggil function `search_case_insensitive` yang baru dari function `run`. Pertama, kita akan menambahkan opsi konfigurasi ke struct `Config` untuk beralih antara pencarian case-sensitive dan case-insensitive. Menambahkan field ini akan menyebabkan error compiler karena kita belum menginisialisasi field ini di mana pun:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:here}}
```

Kita menambahkan field `ignore_case` yang menyimpan Boolean. Selanjutnya, kita membutuhkan function `run` untuk memeriksa nilai field `ignore_case` dan menggunakannya untuk memutuskan apakah akan memanggil function `search` atau function `search_case_insensitive`, seperti yang ditunjukkan pada Listing 12-22. Ini masih belum akan compile.

<Listing number="12-22" file-name="src/main.rs" caption="Memanggil `search` atau `search_case_insensitive` berdasarkan nilai pada `config.ignore_case`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-22/src/main.rs:there}}
```

</Listing>

Terakhir, kita perlu memeriksa environment variable. Function untuk bekerja dengan environment variable ada di module `env` pada standard library, yang sudah ada dalam scope di bagian atas _src/main.rs_. Kita akan menggunakan function `var` dari module `env` untuk memeriksa apakah ada nilai yang telah diatur untuk environment variable bernama `IGNORE_CASE`, seperti yang ditunjukkan pada Listing 12-23.

<Listing number="12-23" file-name="src/main.rs" caption="Memeriksa apakah ada nilai pada environment variable bernama `IGNORE_CASE`">

```rust,ignore,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-23/src/main.rs:here}}
```

</Listing>

Di sini, kita membuat variable baru, `ignore_case`. Untuk mengatur nilainya, kita memanggil function `env::var` dan meneruskannya nama environment variable `IGNORE_CASE`. Function `env::var` mengembalikan `Result` yang akan berupa varian `Ok` yang berhasil berisi nilai environment variable jika environment variable diatur ke nilai apa pun. Ia akan mengembalikan varian `Err` jika environment variable tidak diatur.

Kita menggunakan method `is_ok` pada `Result` untuk memeriksa apakah environment variable diatur, yang berarti program harus melakukan pencarian case-insensitive. Jika environment variable `IGNORE_CASE` tidak diatur ke apa pun, `is_ok` akan mengembalikan `false` dan program akan melakukan pencarian case-sensitive. Kita tidak peduli dengan _nilai_ environment variable, hanya apakah ia diatur atau tidak, jadi kita memeriksa `is_ok` alih-alih menggunakan `unwrap`, `expect`, atau method lain yang telah kita lihat pada `Result`.

Kita meneruskan nilai pada variable `ignore_case` ke instance `Config` sehingga function `run` dapat membaca nilai tersebut dan memutuskan apakah akan memanggil `search_case_insensitive` atau `search`, seperti yang kita implementasikan pada Listing 12-22.

Mari kita coba! Pertama, kita akan menjalankan program kita tanpa environment variable diatur dan dengan query `to`, yang seharusnya cocok dengan baris apa pun yang berisi kata _to_ dalam huruf kecil semua:

```console
{{#include ../listings/ch12-an-io-project/listing-12-23/output.txt}}
```

Sepertinya itu masih berfungsi! Sekarang mari kita jalankan program dengan `IGNORE_CASE` diatur ke `1` tetapi dengan query yang sama `to`:

```console
$ IGNORE_CASE=1 cargo run -- to poem.txt
```

Jika kamu menggunakan PowerShell, kamu perlu mengatur environment variable dan menjalankan program sebagai perintah terpisah:

```console
PS> $Env:IGNORE_CASE=1; cargo run -- to poem.txt
```

Ini akan membuat `IGNORE_CASE` tetap ada selama sisa sesi shell kamu. Ia dapat di-unset dengan cmdlet `Remove-Item`:

```console
PS> Remove-Item Env:IGNORE_CASE
```

Kita seharusnya mendapatkan baris yang berisi _to_ yang mungkin memiliki huruf kapital:

<!-- manual-regeneration
cd listings/ch12-an-io-project/listing-12-23
IGNORE_CASE=1 cargo run -- to poem.txt
can't extract because of the environment variable
-->

```console
Are you nobody, too?
How dreary to be somebody!
To tell your name the livelong day
To an admiring bog!
```

Luar biasa, kita juga mendapatkan baris yang berisi _To_! Program `minigrep` kita sekarang dapat melakukan pencarian case-insensitive yang dikendalikan oleh environment variable. Sekarang kamu tahu cara mengelola opsi yang diatur menggunakan argumen command line atau environment variable.

Beberapa program mengizinkan argumen _dan_ environment variable untuk konfigurasi yang sama. Dalam kasus tersebut, program memutuskan bahwa salah satunya yang diutamakan. Untuk latihan lain atas inisiatifmu sendiri, coba kendalikan case sensitivity melalui argumen command line atau environment variable. Putuskan apakah argumen command line atau environment variable yang harus diutamakan jika program dijalankan dengan salah satunya diatur ke case sensitive dan yang lainnya diatur ke ignore case.

Module `std::env` berisi banyak fitur berguna lainnya untuk menangani environment variable: Lihat dokumentasinya untuk melihat apa saja yang tersedia.
