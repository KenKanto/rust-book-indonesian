<!-- Heading lama. Jangan dihapus atau link bisa rusak. -->
<a id="developing-the-librarys-functionality-with-test-driven-development"></a>

## Menambahkan Fungsionalitas dengan Test-Driven Development

Sekarang setelah kita punya logika pencarian di _src/lib.rs_ yang terpisah dari fungsi `main`, jauh lebih mudah untuk menulis test untuk fungsionalitas inti kode kita. Kita bisa memanggil fungsi secara langsung dengan berbagai argumen dan memeriksa return value tanpa harus memanggil binary kita dari command line.

Di bagian ini, kita akan menambahkan logika pencarian ke program `minigrep` menggunakan proses test-driven development (TDD) dengan langkah-langkah berikut:

1. Tulis test yang gagal dan jalankan untuk memastikan test itu gagal karena alasan yang kamu harapkan.
2. Tulis atau ubah kode secukupnya agar test baru tersebut lulus.
3. Refactor kode yang baru saja kamu tambahkan atau ubah dan pastikan test-nya tetap lulus.
4. Ulangi dari langkah 1!

Meskipun ini hanya salah satu dari banyak cara untuk menulis software, TDD bisa membantu mengarahkan desain kode. Menulis test sebelum kamu menulis kode yang membuat test tersebut lulus membantu menjaga test coverage yang tinggi sepanjang proses.

Kita akan test-drive implementasi fungsionalitas yang benar-benar akan melakukan pencarian query string di dalam isi file dan menghasilkan daftar baris yang cocok dengan query tersebut. Kita akan menambahkan fungsionalitas ini dalam sebuah fungsi bernama `search`.

### Menulis Test yang Gagal

Di _src/lib.rs_, kita akan menambahkan module `tests` dengan sebuah fungsi test, seperti yang kita lakukan di [Bab 11][ch11-anatomy]<!-- ignore -->. Fungsi test tersebut menentukan perilaku yang kita inginkan dari fungsi `search`: Fungsi ini akan menerima sebuah query dan teks yang akan dicari, lalu mengembalikan hanya baris-baris dari teks tersebut yang mengandung query. Listing 12-15 menunjukkan test ini.

<Listing number="12-15" file-name="src/lib.rs" caption="Membuat test yang gagal untuk fungsi `search` dengan fungsionalitas yang kita harapkan">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-15/src/lib.rs:here}}
```

</Listing>

Test ini mencari string `"duct"`. Teks yang kita cari terdiri dari tiga baris, dan hanya satu yang mengandung `"duct"` (perhatikan bahwa backslash setelah tanda kutip ganda pembuka memberi tahu Rust untuk tidak menaruh karakter newline di awal isi string literal ini). Kita melakukan assert bahwa nilai yang dikembalikan dari fungsi `search` hanya mengandung baris yang kita harapkan.

Jika kita menjalankan test ini, saat ini test akan gagal karena macro `unimplemented!` panic dengan pesan "not implemented". Sesuai dengan prinsip TDD, kita akan mengambil langkah kecil dengan menambahkan kode secukupnya agar test tidak panic saat memanggil fungsi tersebut, yaitu dengan mendefinisikan fungsi `search` agar selalu mengembalikan vector kosong, seperti yang ditunjukkan pada Listing 12-16. Kemudian, test seharusnya bisa compile dan gagal karena vector kosong tidak cocok dengan vector yang berisi baris `"safe, fast, productive."`.

<Listing number="12-16" file-name="src/lib.rs" caption="Mendefinisikan `search` secukupnya agar pemanggilannya tidak panic">

```rust,noplayground
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-16/src/lib.rs:here}}
```

</Listing>

Sekarang mari kita bahas mengapa kita perlu mendefinisikan lifetime eksplisit `'a` di signature `search` dan menggunakan lifetime tersebut pada argumen `contents` serta return value-nya. Ingat di [Bab 10][ch10-lifetimes]<!-- ignore --> bahwa parameter lifetime menentukan lifetime argumen mana yang terhubung dengan lifetime return value. Dalam kasus ini, kita menunjukkan bahwa vector yang dikembalikan harus berisi string slice yang mereferensikan slice dari argumen `contents` (bukan argumen `query`).

Dengan kata lain, kita memberi tahu Rust bahwa data yang dikembalikan oleh fungsi `search` akan hidup selama data yang diteruskan ke fungsi `search` pada argumen `contents`. Ini penting! Data yang direferensikan _oleh_ sebuah slice harus valid agar reference-nya juga valid; jika compiler mengasumsikan kita membuat string slice dari `query` bukan `contents`, compiler akan melakukan pemeriksaan keamanan dengan cara yang salah.

Jika kita lupa anotasi lifetime dan mencoba meng-compile fungsi ini, kita akan mendapatkan error berikut:

```console
{{#include ../listings/ch12-an-io-project/output-only-02-missing-lifetimes/output.txt}}
```

Rust tidak bisa tahu parameter mana dari kedua parameter tersebut yang kita butuhkan untuk output, jadi kita perlu memberitahunya secara eksplisit. Perhatikan bahwa teks bantuan menyarankan untuk menentukan parameter lifetime yang sama untuk semua parameter dan tipe output, yang mana itu salah! Karena `contents` adalah parameter yang berisi seluruh teks kita dan kita ingin mengembalikan bagian-bagian dari teks tersebut yang cocok, kita tahu `contents` adalah satu-satunya parameter yang seharusnya terhubung dengan return value menggunakan sintaks lifetime.

Bahasa pemrograman lain tidak mewajibkan kamu menghubungkan argumen dengan return value di signature, tetapi praktik ini akan semakin mudah seiring waktu. Kamu mungkin ingin membandingkan contoh ini dengan contoh-contoh di bagian [“Validating References with Lifetimes”][validating-references-with-lifetimes]<!-- ignore --> di Bab 10.

### Menulis Kode agar Test Lulus

Saat ini, test kita gagal karena kita selalu mengembalikan vector kosong. Untuk memperbaikinya dan mengimplementasikan `search`, program kita perlu mengikuti langkah-langkah berikut:

1. Iterasi melalui setiap baris dari contents.
2. Periksa apakah baris tersebut mengandung query string kita.
3. Jika ya, tambahkan ke daftar nilai yang kita kembalikan.
4. Jika tidak, tidak melakukan apa-apa.
5. Kembalikan daftar hasil yang cocok.

Mari kita kerjakan setiap langkah, dimulai dengan iterasi melalui baris-baris.

#### Iterasi Melalui Baris dengan Method `lines`

Rust punya method yang berguna untuk menangani iterasi string baris demi baris, yang namanya cukup pas yaitu `lines`, yang bekerja seperti yang ditunjukkan pada Listing 12-17. Perhatikan bahwa ini belum akan compile.

<Listing number="12-17" file-name="src/lib.rs" caption="Iterasi melalui setiap baris di `contents`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-17/src/lib.rs:here}}
```

</Listing>

Method `lines` mengembalikan sebuah iterator. Kita akan membahas iterator secara mendalam di [Bab 13][ch13-iterators]<!-- ignore -->. Tapi ingat bahwa kamu sudah melihat cara menggunakan iterator ini di [Listing 3-5][ch3-iter]<!-- ignore -->, di mana kita menggunakan `for` loop dengan iterator untuk menjalankan beberapa kode pada setiap item dalam sebuah collection.

#### Mencari Query di Setiap Baris

Selanjutnya, kita akan memeriksa apakah baris saat ini mengandung query string kita. Untungnya, string punya method berguna bernama `contains` yang melakukan ini untuk kita! Tambahkan pemanggilan method `contains` di fungsi `search`, seperti yang ditunjukkan pada Listing 12-18. Perhatikan bahwa ini masih belum akan compile.

<Listing number="12-18" file-name="src/lib.rs" caption="Menambahkan fungsionalitas untuk melihat apakah baris mengandung string di `query`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-18/src/lib.rs:here}}
```

</Listing>

Saat ini, kita sedang membangun fungsionalitas. Agar kode bisa compile, kita perlu mengembalikan sebuah nilai dari body seperti yang kita indikasikan di signature fungsi.

#### Menyimpan Baris yang Cocok

Untuk menyelesaikan fungsi ini, kita perlu cara untuk menyimpan baris-baris yang cocok yang ingin kita kembalikan. Untuk itu, kita bisa membuat vector mutable sebelum `for` loop dan memanggil method `push` untuk menyimpan sebuah `line` ke dalam vector. Setelah `for` loop, kita mengembalikan vector tersebut, seperti yang ditunjukkan pada Listing 12-19.

<Listing number="12-19" file-name="src/lib.rs" caption="Menyimpan baris yang cocok agar bisa kita kembalikan">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-19/src/lib.rs:here}}
```

</Listing>

Sekarang fungsi `search` seharusnya hanya mengembalikan baris-baris yang mengandung `query`, dan test kita seharusnya lulus. Mari kita jalankan test-nya:

```console
{{#include ../listings/ch12-an-io-project/listing-12-19/output.txt}}
```

Test kita lulus, jadi kita tahu ini berfungsi!

Pada titik ini, kita bisa mempertimbangkan peluang untuk me-refactor implementasi fungsi search sambil menjaga test tetap lulus untuk mempertahankan fungsionalitas yang sama. Kode di fungsi search tidak terlalu buruk, tetapi belum memanfaatkan beberapa fitur iterator yang berguna. Kita akan kembali ke contoh ini di [Bab 13][ch13-iterators]<!-- ignore -->, di mana kita akan menjelajahi iterator secara detail, dan melihat bagaimana cara memperbaikinya.

Sekarang seluruh program seharusnya berfungsi! Mari kita coba, pertama dengan kata yang seharusnya mengembalikan tepat satu baris dari puisi Emily Dickinson: _frog_.

```console
{{#include ../listings/ch12-an-io-project/no-listing-02-using-search-in-run/output.txt}}
```

Keren! Sekarang mari kita coba kata yang akan cocok dengan beberapa baris, seperti _body_:

```console
{{#include ../listings/ch12-an-io-project/output-only-03-multiple-matches/output.txt}}
```

Dan akhirnya, mari kita pastikan bahwa kita tidak mendapatkan baris apa pun saat mencari kata yang tidak ada di mana pun dalam puisi tersebut, seperti _monomorphization_:

```console
{{#include ../listings/ch12-an-io-project/output-only-04-no-matches/output.txt}}
```

Luar biasa! Kita telah membangun versi mini kita sendiri dari sebuah tool klasik dan belajar banyak tentang cara menyusun aplikasi. Kita juga telah belajar sedikit tentang input dan output file, lifetime, testing, dan command line parsing.

Untuk melengkapi proyek ini, kita akan mendemonstrasikan secara singkat cara bekerja dengan environment variable dan cara mencetak ke standard error, yang keduanya berguna saat kamu menulis program command line.

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[ch11-anatomy]: ch11-01-writing-tests.html#the-anatomy-of-a-test-function
[ch10-lifetimes]: ch10-03-lifetime-syntax.html
[ch3-iter]: ch03-05-control-flow.html#looping-through-a-collection-with-for
[ch13-iterators]: ch13-02-iterators.html
