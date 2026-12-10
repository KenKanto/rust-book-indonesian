## Memisahkan Module ke File Berbeda

Sejauh ini, semua contoh di bab ini mendefinisikan beberapa module dalam satu file. Ketika module menjadi besar, kamu mungkin ingin memindahkan definisinya ke file terpisah agar kode lebih mudah ditelusuri.

Sebagai contoh, mari kita mulai dari kode di Listing 7-17 yang memiliki beberapa module restaurant. Kita akan mengekstrak module ke dalam file alih-alih mendefinisikan semua module di crate root file. Dalam kasus ini, crate root file adalah _src/lib.rs_, tetapi prosedur ini juga berlaku untuk binary crate yang crate root file-nya adalah _src/main.rs_.

Pertama, kita akan mengekstrak module `front_of_house` ke file-nya sendiri. Hapus kode di dalam kurung kurawal untuk module `front_of_house`, sisakan hanya deklarasi `mod front_of_house;`, sehingga _src/lib.rs_ berisi kode seperti yang ditunjukkan di Listing 7-21. Perhatikan bahwa ini tidak akan compile sampai kita membuat file _src/front_of_house.rs_ di Listing 7-22.

<Listing number="7-21" file-name="src/lib.rs" caption="Mendeklarasikan module `front_of_house` yang body-nya akan berada di *src/front_of_house.rs*">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/lib.rs}}
```

</Listing>

Selanjutnya, letakkan kode yang tadinya ada di dalam kurung kurawal ke file baru bernama _src/front_of_house.rs_, seperti yang ditunjukkan di Listing 7-22. Compiler tahu untuk mencari di file ini karena ia menemukan deklarasi module di crate root dengan nama `front_of_house`.

<Listing number="7-22" file-name="src/front_of_house.rs" caption="Definisi di dalam module `front_of_house` di *src/front_of_house.rs*">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/listing-07-21-and-22/src/front_of_house.rs}}
```

</Listing>

Perhatikan bahwa kamu hanya perlu memuat sebuah file menggunakan deklarasi `mod` _sekali_ saja di module tree-mu. Setelah compiler tahu file tersebut adalah bagian dari proyek (dan tahu di mana kode itu berada di module tree karena di mana kamu meletakkan statement `mod`), file lain di proyekmu seharusnya merujuk ke kode file yang dimuat tersebut menggunakan path ke tempat ia dideklarasikan, seperti yang dibahas di bagian [“Paths for Referring to an Item in the Module Tree”][paths]<!-- ignore -->. Dengan kata lain, `mod` _bukan_ operasi “include” yang mungkin pernah kamu lihat di bahasa pemrograman lain.

Selanjutnya, kita akan mengekstrak module `hosting` ke file-nya sendiri. Prosesnya sedikit berbeda karena `hosting` adalah child module dari `front_of_house`, bukan dari root module. Kita akan meletakkan file untuk `hosting` di direktori baru yang akan dinamai sesuai ancestor-nya di module tree, dalam kasus ini _src/front_of_house_.

Untuk mulai memindahkan `hosting`, kita ubah _src/front_of_house.rs_ agar hanya berisi deklarasi module `hosting`:

<Listing file-name="src/front_of_house.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house.rs}}
```

</Listing>

Kemudian, kita buat direktori _src/front_of_house_ dan file _hosting.rs_ untuk menampung definisi yang dibuat di module `hosting`:

<Listing file-name="src/front_of_house/hosting.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch07-managing-growing-projects/no-listing-02-extracting-hosting/src/front_of_house/hosting.rs}}
```

</Listing>

Jika kita malah meletakkan _hosting.rs_ di direktori _src_, compiler akan mengharapkan kode _hosting.rs_ berada di module `hosting` yang dideklarasikan di crate root dan bukan dideklarasikan sebagai child dari module `front_of_house`. Aturan compiler tentang file mana yang dicek untuk kode module mana membuat direktori dan file lebih cocok dengan module tree.

> ### Path File Alternatif
>
> Sejauh ini kita telah membahas path file paling idiomatik yang digunakan compiler Rust, tetapi Rust juga mendukung gaya path file yang lebih lama. Untuk module bernama `front_of_house` yang dideklarasikan di crate root, compiler akan mencari kode module tersebut di:
>
> - _src/front_of_house.rs_ (yang telah kita bahas)
> - _src/front_of_house/mod.rs_ (gaya lama, path yang masih didukung)
>
> Untuk module bernama `hosting` yang merupakan submodule dari `front_of_house`, compiler akan mencari kode module tersebut di:
>
> - _src/front_of_house/hosting.rs_ (yang telah kita bahas)
> - _src/front_of_house/hosting/mod.rs_ (gaya lama, path yang masih didukung)
>
> Jika kamu menggunakan kedua gaya untuk module yang sama, kamu akan mendapat compiler error. Menggunakan campuran kedua gaya untuk module yang berbeda di proyek yang sama diperbolehkan tetapi mungkin membingungkan bagi orang yang menelusuri proyekmu.
>
> Kekurangan utama dari gaya yang menggunakan file bernama _mod.rs_ adalah proyekmu bisa berakhir dengan banyak file bernama _mod.rs_, yang bisa membingungkan ketika kamu membukanya bersamaan di editor.

Kita telah memindahkan kode setiap module ke file terpisah, dan module tree tetap sama. Pemanggilan function di `eat_at_restaurant` akan berfungsi tanpa modifikasi apa pun, meskipun definisinya berada di file yang berbeda. Teknik ini memungkinkanmu memindahkan module ke file baru seiring bertambahnya ukuran.

Perhatikan bahwa statement `pub use crate::front_of_house::hosting` di _src/lib.rs_ juga tidak berubah, dan `use` tidak memiliki dampak apa pun pada file mana yang di-compile sebagai bagian dari crate. Keyword `mod` mendeklarasikan module, dan Rust mencari di file dengan nama yang sama dengan module untuk kode yang masuk ke module tersebut.

## Ringkasan

Rust memungkinkanmu memecah sebuah package menjadi beberapa crate dan sebuah crate menjadi module-module sehingga kamu bisa merujuk item yang didefinisikan di satu module dari module lain. Kamu bisa melakukannya dengan menentukan path absolut atau relatif. Path-path ini bisa dibawa ke scope dengan statement `use` sehingga kamu bisa memakai path yang lebih pendek untuk penggunaan item berkali-kali di scope tersebut. Kode module secara default bersifat privat, tapi kamu bisa membuat definisi menjadi publik dengan menambahkan keyword `pub`.

Di bab berikutnya, kita akan melihat beberapa struktur data collection di standard library yang bisa kamu gunakan dalam kodemu yang sudah tertata rapi.

[paths]: ch07-03-paths-for-referring-to-an-item-in-the-module-tree.html
