## Mengatur Cara Test Dijalankan

Sama seperti `cargo run` yang meng-compile kode kita lalu menjalankan binary hasilnya, `cargo test` meng-compile kode kita dalam mode test dan menjalankan binary test yang dihasilkan. Perilaku default dari binary yang dihasilkan `cargo test` adalah menjalankan semua test secara paralel dan menangkap output yang dihasilkan selama test berjalan, sehingga output tersebut tidak ditampilkan dan membuat output terkait hasil test lebih mudah dibaca. Namun, kita bisa menentukan opsi command line untuk mengubah perilaku default ini.

Beberapa opsi command line ditujukan ke `cargo test`, dan sebagian lagi ditujukan ke binary test yang dihasilkan. Untuk memisahkan kedua jenis argumen ini, kita daftarkan argumen yang ditujukan ke `cargo test` diikuti oleh pemisah `--` lalu argumen yang ditujukan ke binary test. Menjalankan `cargo test --help` menampilkan opsi yang bisa kita gunakan dengan `cargo test`, dan menjalankan `cargo test -- --help` menampilkan opsi yang bisa kita gunakan setelah pemisah. Opsi-opsi ini juga didokumentasikan di [bagian “Tests” pada _The `rustc` Book_][tests].

[tests]: https://doc.rust-lang.org/rustc/tests/index.html

### Menjalankan Test Secara Paralel atau Berurutan

Saat kita menjalankan beberapa test, secara default test-test tersebut berjalan paralel menggunakan thread, artinya test selesai lebih cepat dan kita mendapat feedback lebih awal. Karena test-test berjalan pada waktu yang sama, kita harus memastikan test kita tidak saling bergantung atau bergantung pada state bersama apa pun, termasuk environment bersama, seperti direktori kerja saat ini atau environment variable.

Sebagai contoh, misalkan setiap test kita menjalankan kode yang membuat file di disk bernama _test-output.txt_ dan menuliskan sejumlah data ke file tersebut. Lalu, setiap test membaca data di file itu dan memastikan bahwa file tersebut berisi nilai tertentu, yang berbeda di setiap test. Karena test-test berjalan pada waktu yang sama, satu test mungkin menimpa file tersebut di antara waktu ketika test lain sedang menulis dan membaca file. Test kedua kemudian akan gagal, bukan karena kodenya salah tetapi karena test-test tersebut saling mengganggu saat berjalan paralel. Salah satu solusinya adalah memastikan setiap test menulis ke file yang berbeda; solusi lain adalah menjalankan test satu per satu.

Jika kita tidak ingin menjalankan test secara paralel atau jika kita ingin kontrol yang lebih detail atas jumlah thread yang digunakan, kita bisa mengirim flag `--test-threads` dan jumlah thread yang ingin kita gunakan ke binary test. Perhatikan contoh berikut:

```console
$ cargo test -- --test-threads=1
```

Kita mengatur jumlah thread test menjadi `1`, memberi tahu program untuk tidak menggunakan paralelisme apa pun. Menjalankan test menggunakan satu thread akan memakan waktu lebih lama daripada menjalankannya secara paralel, tetapi test-test tidak akan saling mengganggu jika mereka berbagi state.

### Menampilkan Output Function

Secara default, jika sebuah test lulus, library test Rust menangkap apa pun yang dicetak ke standard output. Sebagai contoh, jika kita memanggil `println!` di dalam test dan test tersebut lulus, kita tidak akan melihat output `println!` di terminal; kita hanya akan melihat baris yang menandakan bahwa test lulus. Jika sebuah test gagal, kita akan melihat apa pun yang dicetak ke standard output bersama sisa pesan kegagalan.

Sebagai contoh, Listing 11-10 memiliki function konyol yang mencetak nilai parameternya dan mengembalikan 10, serta sebuah test yang lulus dan sebuah test yang gagal.

<Listing number="11-10" file-name="src/lib.rs" caption="Test untuk sebuah function yang memanggil `println!`">

```rust,panics,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-10/src/lib.rs}}
```

</Listing>

Saat kita menjalankan test-test ini dengan `cargo test`, kita akan melihat output berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-10/output.txt}}
```

Perhatikan bahwa di mana pun dalam output ini kita tidak melihat `I got the value 4`, yang dicetak saat test yang lulus berjalan. Output tersebut telah ditangkap. Output dari test yang gagal, `I got the value 8`, muncul di bagian output ringkasan test, yang juga menunjukkan penyebab kegagalan test.

Jika kita ingin melihat nilai yang dicetak untuk test yang lulus juga, kita bisa memberi tahu Rust untuk juga menampilkan output dari test yang berhasil dengan `--show-output`:

```console
$ cargo test -- --show-output
```

Saat kita menjalankan test di Listing 11-10 lagi dengan flag `--show-output`, kita melihat output berikut:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-01-show-output/output.txt}}
```

### Menjalankan Sebagian Test Berdasarkan Nama

Menjalankan seluruh test suite terkadang bisa memakan waktu lama. Jika kita sedang mengerjakan kode di area tertentu, kita mungkin ingin menjalankan hanya test yang berkaitan dengan kode tersebut. Kita bisa memilih test mana yang akan dijalankan dengan memberikan nama test yang ingin dijalankan sebagai argumen ke `cargo test`.

Untuk mendemonstrasikan cara menjalankan sebagian test, pertama-tama kita akan membuat tiga test untuk function `add_two` kita, seperti yang ditunjukkan pada Listing 11-11, dan memilih mana yang akan dijalankan.

<Listing number="11-11" file-name="src/lib.rs" caption="Tiga test dengan tiga nama berbeda">

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/listing-11-11/src/lib.rs}}
```

</Listing>

Jika kita menjalankan test tanpa memberikan argumen apa pun, seperti yang kita lihat sebelumnya, semua test akan berjalan secara paralel:

```console
{{#include ../listings/ch11-writing-automated-tests/listing-11-11/output.txt}}
```

#### Menjalankan Satu Test

Kita bisa memberikan nama function test mana pun ke `cargo test` untuk menjalankan hanya test tersebut:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-02-single-test/output.txt}}
```

Hanya test dengan nama `one_hundred` yang berjalan; dua test lainnya tidak cocok dengan nama tersebut. Output test memberi tahu kita bahwa ada lebih banyak test yang tidak berjalan dengan menampilkan `2 filtered out` di bagian akhir.

Kita tidak bisa menentukan nama beberapa test dengan cara ini; hanya nilai pertama yang diberikan ke `cargo test` yang akan digunakan. Tetapi ada cara untuk menjalankan beberapa test.

#### Memfilter untuk Menjalankan Beberapa Test

Kita bisa menentukan sebagian dari nama test, dan test mana pun yang namanya cocok dengan nilai tersebut akan dijalankan. Sebagai contoh, karena dua dari nama test kita mengandung `add`, kita bisa menjalankan keduanya dengan menjalankan `cargo test add`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-03-multiple-tests/output.txt}}
```

Perintah ini menjalankan semua test yang namanya mengandung `add` dan memfilter test bernama `one_hundred`. Perhatikan juga bahwa module tempat sebuah test berada menjadi bagian dari nama test tersebut, jadi kita bisa menjalankan semua test dalam sebuah module dengan memfilter berdasarkan nama module tersebut.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-some-tests-unless-specifically-requested"></a>

### Mengabaikan Test Kecuali Diminta Secara Khusus

Terkadang beberapa test tertentu bisa sangat memakan waktu untuk dijalankan, jadi kita mungkin ingin mengecualikannya selama sebagian besar eksekusi `cargo test`. Daripada mendaftarkan semua test yang ingin kita jalankan sebagai argumen, kita bisa memberi anotasi pada test yang memakan waktu menggunakan atribut `ignore` untuk mengecualikannya, seperti yang ditunjukkan di sini:

<span class="filename">Filename: src/lib.rs</span>

```rust,noplayground
{{#rustdoc_include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/src/lib.rs:here}}
```

Setelah `#[test]`, kita menambahkan baris `#[ignore]` ke test yang ingin kita kecualikan. Sekarang saat kita menjalankan test kita, `it_works` berjalan, tetapi `expensive_test` tidak:

```console
{{#include ../listings/ch11-writing-automated-tests/no-listing-11-ignore-a-test/output.txt}}
```

Function `expensive_test` terdaftar sebagai `ignored`. Jika kita ingin menjalankan hanya test yang di-ignore, kita bisa menggunakan `cargo test -- --ignored`:

```console
{{#include ../listings/ch11-writing-automated-tests/output-only-04-running-ignored/output.txt}}
```

Dengan mengatur test mana yang berjalan, kita bisa memastikan hasil `cargo test` kita akan dikembalikan dengan cepat. Saat kita berada di titik di mana masuk akal untuk memeriksa hasil test yang `ignored` dan kita punya waktu untuk menunggu hasilnya, kita bisa menjalankan `cargo test -- --ignored` sebagai gantinya. Jika kita ingin menjalankan semua test baik yang di-ignore maupun tidak, kita bisa menjalankan `cargo test -- --include-ignored`.
