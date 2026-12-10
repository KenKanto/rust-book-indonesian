# Generic Types, Traits, dan Lifetime

Setiap bahasa pemrograman punya alat untuk menangani duplikasi konsep secara efektif. Di Rust, salah satu alat tersebut adalah _generics_: pengganti abstrak untuk tipe konkret atau properti lainnya. Kita bisa mengekspresikan perilaku generics atau bagaimana mereka berhubungan dengan generics lain tanpa perlu tahu apa yang akan mengisinya saat meng-compile dan menjalankan kode.

Function bisa menerima parameter bertipe generic, alih-alih tipe konkret seperti `i32` atau `String`, dengan cara yang sama seperti mereka menerima parameter dengan nilai yang belum diketahui untuk menjalankan kode yang sama pada berbagai nilai konkret. Sebenarnya, kita sudah menggunakan generics di Bab 6 dengan `Option<T>`, di Bab 8 dengan `Vec<T>` dan `HashMap<K, V>`, dan di Bab 9 dengan `Result<T, E>`. Di bab ini, kamu akan menjelajahi cara mendefinisikan tipe, function, dan method milikmu sendiri dengan generics!

Pertama, kita akan mengulas cara mengekstrak sebuah function untuk mengurangi duplikasi kode. Lalu kita akan menggunakan teknik yang sama untuk membuat function generic dari dua function yang hanya berbeda pada tipe parameternya. Kita juga akan menjelaskan cara menggunakan tipe generic dalam definisi struct dan enum.

Selanjutnya, kamu akan mempelajari cara menggunakan trait untuk mendefinisikan perilaku secara generic. Kamu bisa menggabungkan trait dengan tipe generic untuk membatasi tipe generic agar hanya menerima tipe-tipe yang memiliki perilaku tertentu, bukan sembarang tipe.

Terakhir, kita akan membahas _lifetime_: salah satu ragam generics yang memberi compiler informasi tentang bagaimana reference saling berhubungan. Lifetime memungkinkan kita memberi compiler cukup informasi tentang nilai yang di-borrow sehingga ia bisa memastikan bahwa reference akan valid di lebih banyak situasi daripada yang bisa ia lakukan tanpa bantuan kita.

## Menghilangkan Duplikasi dengan Mengekstrak Function

Generics memungkinkan kita mengganti tipe spesifik dengan placeholder yang mewakili banyak tipe untuk menghilangkan duplikasi kode. Sebelum menyelami sintaks generics, mari kita lihat dulu cara menghilangkan duplikasi tanpa melibatkan tipe generic dengan mengekstrak sebuah function yang menggantikan nilai spesifik dengan placeholder yang mewakili banyak nilai. Kemudian, kita akan menerapkan teknik yang sama untuk mengekstrak function generic! Dengan melihat cara mengenali kode duplikat yang bisa kamu ekstrak menjadi sebuah function, kamu akan mulai mengenali kode duplikat yang bisa menggunakan generics.

Kita mulai dengan program singkat di Listing 10-1 yang mencari angka terbesar dalam sebuah list.

<Listing number="10-1" file-name="src/main.rs" caption="Mencari angka terbesar dalam sebuah list angka">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-01/src/main.rs:here}}
```

</Listing>

Kita menyimpan sebuah list integer di variabel `number_list` dan menaruh reference ke angka pertama dalam list di variabel bernama `largest`. Lalu kita mengiterasi semua angka dalam list, dan jika angka saat ini lebih besar dari angka yang tersimpan di `largest`, kita mengganti reference di variabel tersebut. Namun, jika angka saat ini kurang dari atau sama dengan angka terbesar yang sudah dilihat sejauh ini, variabelnya tidak berubah, dan kode berlanjut ke angka berikutnya dalam list. Setelah mempertimbangkan semua angka dalam list, `largest` seharusnya merujuk ke angka terbesar, yang dalam kasus ini adalah 100.

Sekarang kita diberi tugas mencari angka terbesar dalam dua list angka yang berbeda. Untuk melakukannya, kita bisa memilih menduplikasi kode di Listing 10-1 dan menggunakan logika yang sama di dua tempat berbeda dalam program, seperti yang ditunjukkan di Listing 10-2.

<Listing number="10-2" file-name="src/main.rs" caption="Kode untuk mencari angka terbesar dalam *dua* list angka">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-02/src/main.rs}}
```

</Listing>

Meskipun kode ini berfungsi, menduplikasi kode itu melelahkan dan rawan error. Kita juga harus ingat untuk memperbarui kode di beberapa tempat saat kita ingin mengubahnya.

Untuk menghilangkan duplikasi ini, kita akan membuat sebuah abstraksi dengan mendefinisikan function yang beroperasi pada list integer apa pun yang diberikan sebagai parameter. Solusi ini membuat kode kita lebih jelas dan memungkinkan kita mengekspresikan konsep mencari angka terbesar dalam sebuah list secara abstrak.

Di Listing 10-3, kita mengekstrak kode yang mencari angka terbesar ke dalam function bernama `largest`. Lalu kita memanggil function tersebut untuk mencari angka terbesar di dua list dari Listing 10-2. Kita juga bisa menggunakan function itu pada list nilai `i32` lain yang mungkin kita miliki di masa depan.

<Listing number="10-3" file-name="src/main.rs" caption="Kode yang diabstraksi untuk mencari angka terbesar di dua list">

```rust
{{#rustdoc_include ../listings/ch10-generic-types-traits-and-lifetimes/listing-10-03/src/main.rs:here}}
```

</Listing>

Function `largest` memiliki parameter bernama `list`, yang mewakili slice nilai `i32` konkret apa pun yang mungkin kita berikan ke function tersebut. Hasilnya, saat kita memanggil function itu, kode berjalan pada nilai spesifik yang kita berikan.

Sebagai ringkasan, berikut langkah-langkah yang kita ambil untuk mengubah kode dari Listing 10-2 menjadi Listing 10-3:

1. Identifikasi kode duplikat.
1. Ekstrak kode duplikat ke dalam body function, dan tentukan input serta return value dari kode tersebut di signature function.
1. Perbarui dua kemunculan kode duplikat agar memanggil function tersebut sebagai gantinya.

Selanjutnya, kita akan menggunakan langkah-langkah yang sama dengan generics untuk mengurangi duplikasi kode. Dengan cara yang sama seperti body function bisa beroperasi pada `list` abstrak alih-alih nilai spesifik, generics memungkinkan kode beroperasi pada tipe abstrak.

Sebagai contoh, misalkan kita punya dua function: satu mencari item terbesar dalam slice nilai `i32` dan satu lagi mencari item terbesar dalam slice nilai `char`. Bagaimana kita menghilangkan duplikasi itu? Mari kita cari tahu!
