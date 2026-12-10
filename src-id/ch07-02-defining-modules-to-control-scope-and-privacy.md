<!-- Old headings. Do not remove or links may break. -->

<a id="defining-modules-to-control-scope-and-privacy"></a>

## Mengontrol Scope dan Privacy dengan Module

Di bagian ini, kita akan membahas module dan bagian lain dari sistem module, yaitu _path_, yang memungkinkan kamu memberi nama item; keyword `use` yang membawa sebuah path ke dalam scope; dan keyword `pub` untuk membuat item menjadi publik. Kita juga akan membahas keyword `as`, package eksternal, dan operator glob.

### Cheat Sheet Module

Sebelum masuk ke detail module dan path, di sini kami sediakan referensi singkat tentang bagaimana module, path, keyword `use`, dan keyword `pub` bekerja di compiler, serta bagaimana sebagian besar developer mengorganisasi kode mereka. Kita akan membahas contoh dari masing-masing aturan ini sepanjang bab ini, tapi ini tempat yang bagus untuk dirujuk sebagai pengingat tentang cara kerja module.

- **Mulai dari crate root**: Saat meng-compile sebuah crate, compiler pertama-tama mencari di file crate root (biasanya _src/lib.rs_ untuk library crate dan _src/main.rs_ untuk binary crate) untuk kode yang akan di-compile.
- **Mendeklarasikan module**: Di file crate root, kamu bisa mendeklarasikan module baru; misalnya kamu mendeklarasikan module "garden" dengan `mod garden;`. Compiler akan mencari kode module tersebut di tempat-tempat berikut:
  - Inline, di dalam kurung kurawal yang menggantikan titik koma setelah `mod
    garden`
  - Di file _src/garden.rs_
  - Di file _src/garden/mod.rs_
- **Mendeklarasikan submodule**: Di file mana pun selain crate root, kamu bisa mendeklarasikan submodule. Sebagai contoh, kamu mungkin mendeklarasikan `mod vegetables;` di _src/garden.rs_. Compiler akan mencari kode submodule tersebut di dalam direktori yang dinamai sesuai parent module di tempat-tempat berikut:
  - Inline, tepat setelah `mod vegetables`, di dalam kurung kurawal alih-alih titik koma
  - Di file _src/garden/vegetables.rs_
  - Di file _src/garden/vegetables/mod.rs_
- **Path ke kode di dalam module**: Setelah sebuah module menjadi bagian dari crate-mu, kamu bisa merujuk kode di module tersebut dari mana saja di crate yang sama, selama aturan privacy mengizinkannya, dengan menggunakan path ke kode tersebut. Sebagai contoh, tipe `Asparagus` di module garden vegetables akan ditemukan di `crate::garden::vegetables::Asparagus`.
- **Private vs. public**: Kode di dalam sebuah module bersifat private dari parent module-nya secara default. Untuk membuat sebuah module menjadi publik, deklarasikan dengan `pub mod` alih-alih `mod`. Untuk membuat item di dalam module publik juga menjadi publik, gunakan `pub` sebelum deklarasinya.
- **Keyword `use`**: Di dalam sebuah scope, keyword `use` membuat shortcut ke item untuk mengurangi pengulangan path yang panjang. Di scope mana pun yang bisa merujuk `crate::garden::vegetables::Asparagus`, kamu bisa membuat shortcut dengan `use
  crate::garden::vegetables::Asparagus;`, dan sejak saat itu kamu hanya perlu menulis `Asparagus` untuk memakai tipe tersebut di dalam scope.

Di sini, kita membuat sebuah binary crate bernama `backyard` yang mengilustrasikan aturan-aturan ini. Direktori crate tersebut, yang juga bernama _backyard_, berisi file dan direktori berikut:

```text
backyard
├── Cargo.lock
├── Cargo.toml
└── src
    ├── garden
    │   └── vegetables.rs
    ├── garden.rs
    └── main.rs
```

File crate root dalam kasus ini adalah _src/main.rs_, dan isinya:

<Listing file-name="src/main.rs">

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/main.rs}}
```

</Listing>

Baris `pub mod garden;` memberi tahu compiler untuk menyertakan kode yang ditemukannya di _src/garden.rs_, yaitu:

<Listing file-name="src/garden.rs">

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden.rs}}
```

</Listing>

Di sini, `pub mod vegetables;` berarti kode di _src/garden/vegetables.rs_ juga disertakan. Kode tersebut adalah:

```rust,noplayground,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/quick-reference-example/src/garden/vegetables.rs}}
```

Sekarang mari kita masuk ke detail aturan-aturan ini dan mendemonstrasikannya dalam aksi!

### Mengelompokkan Kode Terkait dalam Module

_Module_ memungkinkan kita mengorganisasi kode di dalam sebuah crate agar mudah dibaca dan digunakan kembali. Module juga memungkinkan kita mengontrol _privacy_ item karena kode di dalam sebuah module bersifat private secara default. Item private adalah detail implementasi internal yang tidak tersedia untuk penggunaan dari luar. Kita bisa memilih untuk membuat module dan item di dalamnya menjadi publik, yang mengeksposnya agar kode eksternal bisa menggunakannya dan bergantung padanya.

Sebagai contoh, mari kita tulis sebuah library crate yang menyediakan fungsionalitas sebuah restoran. Kita akan mendefinisikan signature function tapi membiarkan body-nya kosong untuk berkonsentrasi pada organisasi kode alih-alih implementasi restoran.

Dalam industri restoran, beberapa bagian restoran disebut front of house dan lainnya back of house. _Front of house_ adalah tempat pelanggan berada; ini mencakup tempat host mendudukkan pelanggan, server mengambil pesanan dan pembayaran, dan bartender membuat minuman. _Back of house_ adalah tempat chef dan juru masak bekerja di dapur, dishwasher membersihkan, dan manajer melakukan pekerjaan administratif.

Untuk menyusun crate kita dengan cara ini, kita bisa mengorganisasi function-nya ke dalam module bersarang. Buat library baru bernama `restaurant` dengan menjalankan `cargo new
restaurant --lib`. Lalu, masukkan kode di Listing 7-1 ke _src/lib.rs_ untuk mendefinisikan beberapa module dan signature function; kode ini adalah bagian front of house.

<Listing number="7-1" file-name="src/lib.rs" caption="Sebuah module `front_of_house` yang berisi module lain yang kemudian berisi function">

```rust,noplayground
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-01/src/lib.rs}}
```

</Listing>

Kita mendefinisikan sebuah module dengan keyword `mod` diikuti nama module (dalam kasus ini, `front_of_house`). Body module kemudian berada di dalam kurung kurawal. Di dalam module, kita bisa menempatkan module lain, seperti dalam kasus ini dengan module `hosting` dan `serving`. Module juga bisa menampung definisi untuk item lain, seperti struct, enum, constant, trait, dan seperti di Listing 7-1, function.

Dengan menggunakan module, kita bisa mengelompokkan definisi terkait bersama-sama dan memberi nama mengapa mereka terkait. Programmer yang menggunakan kode ini bisa menavigasi kode berdasarkan kelompoknya alih-alih harus membaca semua definisi, sehingga lebih mudah menemukan definisi yang relevan bagi mereka. Programmer yang menambahkan fungsionalitas baru ke kode ini akan tahu di mana harus menempatkan kode untuk menjaga program tetap terorganisasi.

Sebelumnya, kita menyebutkan bahwa _src/main.rs_ dan _src/lib.rs_ disebut _crate root_. Alasan namanya adalah karena isi dari salah satu dari dua file ini membentuk sebuah module bernama `crate` di akar struktur module crate, yang dikenal sebagai _module tree_.

Listing 7-2 menunjukkan module tree untuk struktur di Listing 7-1.

<Listing number="7-2" caption="Module tree untuk kode di Listing 7-1">

```text
crate
 └── front_of_house
     ├── hosting
     │   ├── add_to_waitlist
     │   └── seat_at_table
     └── serving
         ├── take_order
         ├── serve_order
         └── take_payment
```

</Listing>

Tree ini menunjukkan bagaimana beberapa module bersarang di dalam module lain; sebagai contoh, `hosting` bersarang di dalam `front_of_house`. Tree ini juga menunjukkan bahwa beberapa module adalah _sibling_, artinya mereka didefinisikan di module yang sama; `hosting` dan `serving` adalah sibling yang didefinisikan di dalam `front_of_house`. Jika module A berada di dalam module B, kita katakan module A adalah _child_ dari module B dan module B adalah _parent_ dari module A. Perhatikan bahwa seluruh module tree berakar di bawah module implisit bernama `crate`.

Module tree mungkin mengingatkanmu pada directory tree di filesystem komputermu; ini perbandingan yang sangat tepat! Sama seperti direktori di filesystem, kamu menggunakan module untuk mengorganisasi kode. Dan sama seperti file di dalam direktori, kita memerlukan cara untuk menemukan module kita.
