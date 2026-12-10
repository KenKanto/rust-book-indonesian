## Reference dan Borrowing

Masalah dengan kode tuple di Listing 4-5 adalah kita harus mengembalikan `String` ke fungsi pemanggil supaya kita masih bisa menggunakan `String` itu setelah pemanggilan `calculate_length`, karena `String` tersebut sudah di-*move* ke dalam `calculate_length`. Sebagai gantinya, kita bisa memberikan sebuah reference ke nilai `String` tersebut. Reference itu mirip seperti pointer, yaitu sebuah alamat yang bisa kita ikuti untuk mengakses data yang tersimpan di alamat tersebut; data itu dimiliki oleh variabel lain. Berbeda dengan pointer, sebuah reference dijamin menunjuk ke nilai yang valid dengan tipe tertentu selama reference itu hidup.

Berikut cara mendefinisikan dan menggunakan fungsi `calculate_length` yang menerima reference ke sebuah objek sebagai parameter, bukan mengambil ownership dari nilai tersebut:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:all}}
```

</Listing>

Pertama, perhatikan bahwa semua kode tuple di deklarasi variabel dan di return value fungsi sudah hilang. Kedua, perhatikan bahwa kita mengoper `&s1` ke `calculate_length` dan, di definisinya, kita menerima `&String` bukan `String`. Tanda ampersand ini merepresentasikan reference, dan memungkinkan kamu merujuk ke suatu nilai tanpa mengambil ownership-nya. Figure 4-6 menggambarkan konsep ini.

<img alt="Three tables: the table for s contains only a pointer to the table
for s1. The table for s1 contains the stack data for s1 and points to the
string data on the heap." src="img/trpl04-06.svg" class="center" />

<span class="caption">Figure 4-6: Diagram `&String` `s` yang menunjuk ke
`String` `s1`</span>

> Catatan: Kebalikan dari referencing dengan `&` adalah _dereferencing_, yang
> dilakukan dengan operator dereference, `*`. Kita akan melihat beberapa penggunaan
> operator dereference di Bab 8 dan membahas detail dereferencing di
> Bab 15.

Mari kita lihat lebih dekat pemanggilan fungsi di sini:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-07-reference/src/main.rs:here}}
```

Sintaks `&s1` memungkinkan kita membuat sebuah reference yang _merujuk_ ke nilai `s1` tapi tidak memilikinya. Karena reference tidak memilikinya, nilai yang ditunjuknya tidak akan di-drop ketika reference tersebut berhenti digunakan.

Begitu juga, signature fungsi menggunakan `&` untuk menandakan bahwa tipe parameter `s` adalah sebuah reference. Mari kita tambahkan beberapa anotasi penjelas:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-08-reference-with-annotations/src/main.rs:here}}
```

Scope di mana variabel `s` valid sama seperti scope parameter fungsi mana pun, tapi nilai yang ditunjuk oleh reference tidak di-drop ketika `s` berhenti digunakan, karena `s` tidak memiliki ownership. Ketika fungsi menerima reference sebagai parameter alih-alih nilai sebenarnya, kita tidak perlu mengembalikan nilai tersebut untuk mengembalikan ownership, karena kita memang tidak pernah memilikinya.

Kita menyebut tindakan membuat sebuah reference sebagai _borrowing_. Seperti di kehidupan nyata, jika seseorang memiliki sesuatu, kamu bisa meminjamnya dari mereka. Ketika sudah selesai, kamu harus mengembalikannya. Kamu tidak memilikinya.

Jadi, apa yang terjadi jika kita mencoba memodifikasi sesuatu yang sedang kita pinjam? Coba kode di Listing 4-6. Spoiler: Ini tidak berhasil!

<Listing number="4-6" file-name="src/main.rs" caption="Mencoba memodifikasi nilai yang dipinjam">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/listing-04-06/src/main.rs}}
```

</Listing>

Berikut error-nya:

```console
{{#include ../listings/ch04-understanding-ownership/listing-04-06/output.txt}}
```

Sama seperti variabel yang secara default immutable, reference juga demikian. Kita tidak diizinkan memodifikasi sesuatu yang kita punya reference-nya.

### Mutable Reference

Kita bisa memperbaiki kode dari Listing 4-6 supaya kita bisa memodifikasi nilai yang dipinjam hanya dengan sedikit perubahan kecil yang menggunakan _mutable reference_:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-09-fixes-listing-04-06/src/main.rs}}
```

</Listing>

Pertama, kita ubah `s` menjadi `mut`. Lalu, kita membuat mutable reference dengan `&mut s` saat memanggil fungsi `change` dan memperbarui signature fungsi agar menerima mutable reference dengan `some_string: &mut String`. Ini membuat sangat jelas bahwa fungsi `change` akan memutasi nilai yang dipinjamnya.

Mutable reference punya satu batasan besar: Jika kamu punya mutable reference ke suatu nilai, kamu tidak boleh punya reference lain ke nilai tersebut. Kode yang mencoba membuat dua mutable reference ke `s` ini akan gagal:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/src/main.rs:here}}
```

</Listing>

Berikut error-nya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-10-multiple-mut-not-allowed/output.txt}}
```

Error ini mengatakan bahwa kode tersebut tidak valid karena kita tidak bisa meminjam `s` sebagai mutable lebih dari sekali dalam satu waktu. Borrow mutable pertama ada di `r1` dan harus bertahan sampai ia digunakan di `println!`, tapi di antara pembuatan reference mutable itu dan penggunaannya, kita mencoba membuat reference mutable lain di `r2` yang meminjam data yang sama dengan `r1`.

Batasan yang mencegah adanya beberapa mutable reference ke data yang sama dalam waktu bersamaan memungkinkan mutasi tapi dengan cara yang sangat terkontrol. Hal ini sering membuat para Rustacean baru kesulitan karena sebagian besar bahasa lain membiarkan kamu memutasi kapan pun kamu mau. Manfaat dari batasan ini adalah Rust bisa mencegah data race saat compile time. Sebuah _data race_ mirip dengan race condition dan terjadi ketika tiga perilaku ini muncul:

- Dua atau lebih pointer mengakses data yang sama pada waktu yang sama.
- Setidaknya salah satu pointer digunakan untuk menulis ke data tersebut.
- Tidak ada mekanisme yang digunakan untuk menyinkronkan akses ke data tersebut.

Data race menyebabkan undefined behavior dan bisa sulit didiagnosis serta diperbaiki ketika kamu mencoba melacaknya saat runtime; Rust mencegah masalah ini dengan menolak meng-compile kode yang memiliki data race!

Seperti biasa, kita bisa menggunakan kurung kurawal untuk membuat scope baru, yang memungkinkan adanya beberapa mutable reference, hanya saja tidak yang _simultan_:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-11-muts-in-separate-scopes/src/main.rs:here}}
```

Rust memberlakukan aturan serupa untuk menggabungkan mutable dan immutable reference. Kode ini menghasilkan error:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/src/main.rs:here}}
```

Berikut error-nya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-12-immutable-and-mutable-not-allowed/output.txt}}
```

Wah! Kita _juga_ tidak boleh punya mutable reference selama kita punya immutable reference ke nilai yang sama.

Pengguna immutable reference tidak mengharapkan nilainya tiba-tiba berubah di bawah mereka! Namun, beberapa immutable reference diperbolehkan karena siapa pun yang hanya membaca data tidak punya kemampuan untuk memengaruhi pembacaan data oleh orang lain.

Perhatikan bahwa scope sebuah reference dimulai dari tempat ia diperkenalkan dan berlanjut sampai terakhir kali reference itu digunakan. Sebagai contoh, kode ini akan berhasil di-compile karena penggunaan terakhir immutable reference ada di `println!`, sebelum mutable reference diperkenalkan:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-13-reference-scope-ends/src/main.rs:here}}
```

Scope immutable reference `r1` dan `r2` berakhir setelah `println!` di mana keduanya terakhir digunakan, yaitu sebelum mutable reference `r3` dibuat. Scope-scope ini tidak tumpang tindih, jadi kode ini diperbolehkan: Compiler bisa tahu bahwa reference tersebut tidak lagi digunakan pada titik sebelum akhir scope.

Meskipun error borrowing kadang membuat frustrasi, ingatlah bahwa compiler Rust sedang menunjukkan potensi bug lebih awal (saat compile time bukan saat runtime) dan menunjukkan dengan tepat di mana masalahnya. Dengan begitu, kamu tidak perlu melacak kenapa datamu tidak seperti yang kamu kira.

### Dangling Reference

Dalam bahasa yang memiliki pointer, mudah untuk secara keliru membuat _dangling pointer_—pointer yang merujuk ke lokasi di memori yang mungkin sudah diberikan ke orang lain—dengan membebaskan sebagian memori sambil mempertahankan pointer ke memori tersebut. Sebaliknya di Rust, compiler menjamin bahwa reference tidak akan pernah menjadi dangling reference: Jika kamu punya reference ke suatu data, compiler akan memastikan bahwa data tersebut tidak akan keluar dari scope sebelum reference ke data tersebut keluar.

Mari kita coba membuat dangling reference untuk melihat bagaimana Rust mencegahnya dengan error saat compile time:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/src/main.rs}}
```

</Listing>

Berikut error-nya:

```console
{{#include ../listings/ch04-understanding-ownership/no-listing-14-dangling-reference/output.txt}}
```

Pesan error ini merujuk ke fitur yang belum kita bahas: lifetime. Kita akan membahas lifetime secara detail di Bab 10. Tapi, jika kamu mengabaikan bagian tentang lifetime, pesan tersebut tetap memuat kunci kenapa kode ini bermasalah:

```text
this function's return type contains a borrowed value, but there is no value
for it to be borrowed from
```

Mari kita lihat lebih dekat apa yang sebenarnya terjadi di setiap tahap kode `dangle` kita:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-15-dangling-reference-annotated/src/main.rs:here}}
```

</Listing>

Karena `s` dibuat di dalam `dangle`, ketika kode `dangle` selesai, `s` akan di-dealokasi. Tapi kita mencoba mengembalikan reference ke-nya. Itu berarti reference ini akan menunjuk ke `String` yang tidak valid. Itu tidak bagus! Rust tidak akan membiarkan kita melakukan ini.

Solusinya di sini adalah mengembalikan `String` secara langsung:

```rust
{{#rustdoc_include ../listings/ch04-understanding-ownership/no-listing-16-no-dangle/src/main.rs:here}}
```

Ini berjalan tanpa masalah apa pun. Ownership di-*move* keluar, dan tidak ada yang di-dealokasi.

### Aturan Reference

Mari kita rangkum apa yang sudah kita bahas tentang reference:

- Pada waktu tertentu, kamu bisa punya _baik_ satu mutable reference _atau_ berapa pun immutable reference.
- Reference harus selalu valid.

Selanjutnya, kita akan melihat jenis reference yang berbeda: slice.
