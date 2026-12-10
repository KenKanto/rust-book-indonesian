## Karakteristik Bahasa Berorientasi Objek

Tidak ada kesepakatan di komunitas pemrograman tentang fitur apa saja yang harus dimiliki sebuah bahasa agar dianggap berorientasi objek. Rust dipengaruhi oleh banyak paradigma pemrograman, termasuk OOP; misalnya, kita sudah menjelajahi fitur-fitur yang berasal dari pemrograman fungsional di Bab 13. Bisa dibilang, bahasa OOP berbagi karakteristik umum tertentu—yaitu objek, enkapsulasi, dan inheritance. Mari kita lihat apa arti masing-masing karakteristik tersebut dan apakah Rust mendukungnya.

### Objek Berisi Data dan Perilaku

Buku _Design Patterns: Elements of Reusable Object-Oriented Software_ karya Erich Gamma, Richard Helm, Ralph Johnson, dan John Vlissides (Addison-Wesley, 1994), yang sehari-hari disebut buku _The Gang of Four_, adalah katalog design pattern berorientasi objek. Buku itu mendefinisikan OOP seperti ini:

> Program berorientasi objek tersusun dari objek. Sebuah **objek** mengemas data sekaligus prosedur yang mengoperasikan data tersebut. Prosedur tersebut biasanya disebut **method** atau **operation**.

Dengan definisi ini, Rust adalah bahasa berorientasi objek: Struct dan enum punya data, dan blok `impl` menyediakan method pada struct dan enum. Meskipun struct dan enum yang punya method tidak _disebut_ objek, keduanya menyediakan fungsionalitas yang sama, menurut definisi objek dari Gang of Four.

### Enkapsulasi yang Menyembunyikan Detail Implementasi

Aspek lain yang sering dikaitkan dengan OOP adalah gagasan _enkapsulasi_, yang berarti detail implementasi sebuah objek tidak dapat diakses oleh kode yang menggunakan objek tersebut. Jadi, satu-satunya cara berinteraksi dengan sebuah objek adalah melalui API publiknya; kode yang menggunakan objek itu seharusnya tidak bisa menjangkau bagian dalam objek dan mengubah data atau perilakunya secara langsung. Ini memungkinkan programmer mengubah dan me-refactor bagian dalam sebuah objek tanpa perlu mengubah kode yang menggunakan objek tersebut.

Kita sudah membahas cara mengontrol enkapsulasi di Bab 7: Kita bisa menggunakan keyword `pub` untuk menentukan module, tipe, function, dan method mana dalam kode kita yang sebaiknya publik, dan secara default semua yang lain bersifat privat. Sebagai contoh, kita bisa mendefinisikan struct `AveragedCollection` yang memiliki field berisi vector nilai `i32`. Struct itu juga bisa memiliki field yang berisi rata-rata nilai-nilai di vector tersebut, artinya rata-ratanya tidak perlu dihitung ulang setiap kali ada yang membutuhkannya. Dengan kata lain, `AveragedCollection` akan meng-cache rata-rata yang sudah dihitung untuk kita. Listing 18-1 berisi definisi struct `AveragedCollection`.

<Listing number="18-1" file-name="src/lib.rs" caption="Struct `AveragedCollection` yang menyimpan daftar integer dan rata-rata item di dalam koleksi tersebut">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-01/src/lib.rs}}
```

</Listing>

Struct tersebut ditandai `pub` supaya kode lain bisa menggunakannya, tetapi field-field di dalam struct tetap privat. Ini penting dalam kasus ini karena kita ingin memastikan bahwa setiap kali sebuah nilai ditambahkan atau dihapus dari daftar, rata-ratanya juga ikut diperbarui. Kita melakukan ini dengan mengimplementasikan method `add`, `remove`, dan `average` pada struct tersebut, seperti yang ditunjukkan di Listing 18-2.

<Listing number="18-2" file-name="src/lib.rs" caption="Implementasi method publik `add`, `remove`, dan `average` pada `AveragedCollection`">

```rust,noplayground
{{#rustdoc_include ../listings/ch18-oop/listing-18-02/src/lib.rs:here}}
```

</Listing>

Method publik `add`, `remove`, dan `average` adalah satu-satunya cara untuk mengakses atau memodifikasi data dalam sebuah instance `AveragedCollection`. Ketika sebuah item ditambahkan ke `list` menggunakan method `add` atau dihapus menggunakan method `remove`, implementasi masing-masing akan memanggil method privat `update_average` yang juga menangani pembaruan field `average`.

Kita membiarkan field `list` dan `average` tetap privat supaya tidak ada cara bagi kode eksternal untuk menambah atau menghapus item ke atau dari field `list` secara langsung; kalau tidak, field `average` bisa jadi tidak sinkron ketika `list` berubah. Method `average` mengembalikan nilai di field `average`, sehingga kode eksternal bisa membaca `average` tetapi tidak bisa mengubahnya.

Karena kita sudah mengenkapsulasi detail implementasi struct `AveragedCollection`, kita bisa dengan mudah mengubah aspek-aspeknya, seperti struktur datanya, di masa depan. Misalnya, kita bisa menggunakan `HashSet<i32>` alih-alih `Vec<i32>` untuk field `list`. Selama signature method publik `add`, `remove`, dan `average` tetap sama, kode yang menggunakan `AveragedCollection` tidak perlu diubah. Kalau kita membuat `list` menjadi publik, hal itu belum tentu berlaku: `HashSet<i32>` dan `Vec<i32>` punya method yang berbeda untuk menambah dan menghapus item, jadi kode eksternal kemungkinan besar harus diubah kalau ia memodifikasi `list` secara langsung.

Kalau enkapsulasi adalah aspek wajib agar sebuah bahasa dianggap berorientasi objek, maka Rust memenuhi persyaratan itu. Pilihan untuk menggunakan `pub` atau tidak pada berbagai bagian kode memungkinkan enkapsulasi detail implementasi.

### Inheritance sebagai Sistem Tipe dan sebagai Berbagi Kode

_Inheritance_ adalah mekanisme di mana sebuah objek dapat mewarisi elemen dari definisi objek lain, sehingga memperoleh data dan perilaku objek induknya tanpa kamu harus mendefinisikannya lagi.

Kalau sebuah bahasa harus punya inheritance agar berorientasi objek, maka Rust bukan bahasa seperti itu. Tidak ada cara untuk mendefinisikan struct yang mewarisi field dan implementasi method struct induknya tanpa menggunakan macro.

Namun, kalau kamu terbiasa memiliki inheritance di kotak perkakas pemrogramanmu, kamu bisa menggunakan solusi lain di Rust, tergantung alasanmu memakai inheritance sejak awal.

Kamu akan memilih inheritance untuk dua alasan utama. Pertama untuk penggunaan ulang kode: Kamu bisa mengimplementasikan perilaku tertentu untuk satu tipe, dan inheritance memungkinkanmu menggunakan ulang implementasi itu untuk tipe lain. Kamu bisa melakukan ini secara terbatas dalam kode Rust menggunakan implementasi default method trait, yang sudah kamu lihat di Listing 10-14 ketika kita menambahkan implementasi default method `summarize` pada trait `Summary`. Tipe apa pun yang mengimplementasikan trait `Summary` akan memiliki method `summarize` yang tersedia padanya tanpa kode tambahan. Ini mirip dengan kelas induk yang punya implementasi sebuah method dan kelas anak yang mewarisinya juga memiliki implementasi method tersebut. Kita juga bisa menimpa implementasi default method `summarize` ketika kita mengimplementasikan trait `Summary`, yang mirip dengan kelas anak yang menimpa implementasi method yang diwarisi dari kelas induk.

Alasan lain menggunakan inheritance berkaitan dengan sistem tipe: untuk memungkinkan tipe anak digunakan di tempat yang sama dengan tipe induk. Ini juga disebut _polimorfisme_, yang berarti kamu bisa saling menukar beberapa objek satu sama lain saat runtime jika mereka berbagi karakteristik tertentu.

> ### Polimorfisme
>
> Bagi banyak orang, polimorfisme identik dengan inheritance. Tetapi sebenarnya ini konsep yang lebih umum yang merujuk pada kode yang bisa bekerja dengan data dari berbagai tipe. Pada inheritance, tipe-tipe itu umumnya adalah subclass.
>
> Rust sebaliknya menggunakan generic untuk mengabstraksi berbagai tipe yang mungkin dan trait bound untuk memberlakukan batasan pada apa yang harus disediakan tipe-tipe tersebut. Ini kadang disebut _bounded parametric polymorphism_.

Rust memilih serangkaian trade-off yang berbeda dengan tidak menawarkan inheritance. Inheritance sering berisiko berbagi lebih banyak kode daripada yang diperlukan. Subclass seharusnya tidak selalu berbagi semua karakteristik kelas induknya, tetapi dengan inheritance hal itu terjadi. Ini bisa membuat desain program kurang fleksibel. Ini juga memunculkan kemungkinan memanggil method pada subclass yang tidak masuk akal atau yang menyebabkan error karena method tersebut tidak berlaku untuk subclass. Selain itu, beberapa bahasa hanya mengizinkan _single inheritance_ (artinya sebuah subclass hanya bisa mewarisi dari satu kelas), yang semakin membatasi fleksibilitas desain program.

Karena alasan-alasan ini, Rust mengambil pendekatan berbeda dengan menggunakan trait object alih-alih inheritance untuk mencapai polimorfisme saat runtime. Mari kita lihat bagaimana trait object bekerja.
