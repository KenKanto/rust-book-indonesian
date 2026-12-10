<!-- Old headings. Do not remove or links may break. -->

<a id="writing-error-messages-to-standard-error-instead-of-standard-output"></a>

## Mengalihkan Error ke Standard Error

Saat ini, kita menulis semua output ke terminal menggunakan macro `println!`. Di sebagian besar terminal, ada dua jenis output: _standard output_ (`stdout`) untuk informasi umum dan _standard error_ (`stderr`) untuk pesan error. Perbedaan ini memungkinkan pengguna untuk memilih mengarahkan output program yang berhasil ke sebuah file tetapi tetap mencetak pesan error ke layar.

Macro `println!` hanya bisa mencetak ke standard output, jadi kita harus menggunakan sesuatu yang lain untuk mencetak ke standard error.

### Memeriksa Di Mana Error Ditulis

Pertama, mari kita amati bagaimana konten yang dicetak oleh `minigrep` saat ini ditulis ke standard output, termasuk pesan error apa pun yang seharusnya kita tulis ke standard error. Kita akan melakukannya dengan mengalihkan aliran standard output ke sebuah file sambil sengaja memicu error. Kita tidak akan mengalihkan aliran standard error, jadi konten apa pun yang dikirim ke standard error akan tetap tampil di layar.

Program command line diharapkan mengirim pesan error ke aliran standard error agar kita tetap bisa melihat pesan error di layar meskipun kita mengalihkan aliran standard output ke sebuah file. Program kita saat ini belum berperilaku baik: kita akan segera melihat bahwa program ini menyimpan output pesan error ke sebuah file!

Untuk mendemonstrasikan perilaku ini, kita akan menjalankan program dengan `>` dan path file, _output.txt_, tempat kita ingin mengalihkan aliran standard output. Kita tidak akan memberikan argumen apa pun, yang seharusnya memicu error:

```console
$ cargo run > output.txt
```

Sintaks `>` memberi tahu shell untuk menulis isi standard output ke _output.txt_ alih-alih ke layar. Kita tidak melihat pesan error yang kita harapkan tercetak di layar, jadi itu berarti pesan tersebut pasti berakhir di file. Inilah isi _output.txt_:

```text
Problem parsing arguments: not enough arguments
```

Yup, pesan error kita tercetak ke standard output. Akan jauh lebih berguna jika pesan error seperti ini dicetak ke standard error sehingga hanya data dari eksekusi yang berhasil yang berakhir di file. Kita akan mengubahnya.

### Mencetak Error ke Standard Error

Kita akan menggunakan kode di Listing 12-24 untuk mengubah cara pesan error dicetak. Karena refactoring yang kita lakukan sebelumnya di bab ini, semua kode yang mencetak pesan error ada dalam satu function, `main`. Standard library menyediakan macro `eprintln!` yang mencetak ke aliran standard error, jadi mari kita ubah dua tempat di mana kita memanggil `println!` untuk mencetak error agar menggunakan `eprintln!` sebagai gantinya.

<Listing number="12-24" file-name="src/main.rs" caption="Menulis pesan error ke standard error alih-alih standard output menggunakan `eprintln!`">

```rust,ignore
{{#rustdoc_include ../listings/ch12-an-io-project/listing-12-24/src/main.rs:here}}
```

</Listing>

Sekarang mari kita jalankan programnya lagi dengan cara yang sama, tanpa argumen apa pun dan mengalihkan standard output dengan `>`:

```console
$ cargo run > output.txt
Problem parsing arguments: not enough arguments
```

Sekarang kita melihat error di layar dan _output.txt_ tidak berisi apa pun, yang merupakan perilaku yang kita harapkan dari program command line.

Mari kita jalankan programnya lagi dengan argumen yang tidak memicu error tetapi tetap mengalihkan standard output ke sebuah file, seperti ini:

```console
$ cargo run -- to poem.txt > output.txt
```

Kita tidak akan melihat output apa pun di terminal, dan _output.txt_ akan berisi hasil kita:

<span class="filename">Filename: output.txt</span>

```text
Are you nobody, too?
How dreary to be somebody!
```

Ini menunjukkan bahwa kita sekarang menggunakan standard output untuk output yang berhasil dan standard error untuk output error sebagaimana mestinya.

## Ringkasan

Bab ini merangkum beberapa konsep utama yang telah kamu pelajari sejauh ini dan membahas cara melakukan operasi I/O umum di Rust. Dengan menggunakan argumen command line, file, environment variable, dan macro `eprintln!` untuk mencetak error, kamu sekarang siap menulis aplikasi command line. Dikombinasikan dengan konsep-konsep di bab-bab sebelumnya, kodemu akan terorganisasi dengan baik, menyimpan data secara efektif dalam struktur data yang sesuai, menangani error dengan baik, dan teruji dengan baik.

Selanjutnya, kita akan menjelajahi beberapa fitur Rust yang dipengaruhi oleh bahasa fungsional: closure dan iterator.
