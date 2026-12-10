## Menyimpan Key dengan Value Terkait di Hash Map

Koleksi umum terakhir kita adalah hash map. Tipe `HashMap<K, V>` menyimpan pemetaan key bertipe `K` ke value bertipe `V` menggunakan sebuah _hashing function_, yang menentukan bagaimana ia menempatkan key dan value ini ke dalam memori. Banyak bahasa pemrograman mendukung struktur data seperti ini, tetapi mereka sering memakai nama yang berbeda, seperti _hash_, _map_, _object_, _hash table_, _dictionary_, atau _associative array_, untuk menyebut beberapa saja.

Hash map berguna ketika kamu ingin mencari data bukan dengan menggunakan indeks, seperti yang bisa kamu lakukan dengan vector, tetapi dengan menggunakan key yang bisa bertipe apa saja. Misalnya, dalam sebuah game, kamu bisa melacak skor setiap tim dalam sebuah hash map di mana setiap key adalah nama tim dan value-nya adalah skor masing-masing tim. Dengan diberikan nama tim, kamu bisa mengambil skornya.

Kita akan membahas API dasar hash map di bagian ini, tetapi masih banyak hal menarik yang tersembunyi di dalam function yang didefinisikan pada `HashMap<K, V>` oleh standard library. Seperti biasa, periksa dokumentasi standard library untuk informasi lebih lanjut.

### Membuat Hash Map Baru

Salah satu cara untuk membuat hash map kosong adalah dengan menggunakan `new` dan menambahkan elemen dengan `insert`. Di Listing 8-20, kita melacak skor dua tim yang bernama _Blue_ dan _Yellow_. Tim Blue mulai dengan 10 poin, dan tim Yellow mulai dengan 50.

<Listing number="8-20" caption="Membuat hash map baru dan menyisipkan beberapa key dan value">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-20/src/main.rs:here}}
```

</Listing>

Perhatikan bahwa kita perlu terlebih dahulu `use` `HashMap` dari bagian collections di standard library. Dari tiga koleksi umum kita, yang satu ini paling jarang digunakan, jadi ia tidak disertakan dalam fitur yang dibawa ke scope secara otomatis di prelude. Hash map juga mendapat dukungan lebih sedikit dari standard library; tidak ada macro bawaan untuk membangunnya, misalnya.

Sama seperti vector, hash map menyimpan datanya di heap. `HashMap` ini memiliki key bertipe `String` dan value bertipe `i32`. Seperti vector, hash map bersifat homogen: Semua key harus memiliki tipe yang sama, dan semua value harus memiliki tipe yang sama.

### Mengakses Value di Hash Map

Kita bisa mendapatkan sebuah value dari hash map dengan memberikan key-nya ke method `get`, seperti yang ditunjukkan di Listing 8-21.

<Listing number="8-21" caption="Mengakses skor untuk tim Blue yang tersimpan di hash map">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-21/src/main.rs:here}}
```

</Listing>

Di sini, `score` akan memiliki value yang terkait dengan tim Blue, dan hasilnya adalah `10`. Method `get` mengembalikan `Option<&V>`; jika tidak ada value untuk key tersebut di hash map, `get` akan mengembalikan `None`. Program ini menangani `Option` dengan memanggil `copied` untuk mendapatkan `Option<i32>` alih-alih `Option<&i32>`, lalu `unwrap_or` untuk menetapkan `score` ke nol jika `scores` tidak memiliki entri untuk key tersebut.

Kita bisa melakukan iterasi atas setiap pasangan key-value di sebuah hash map dengan cara yang mirip seperti yang kita lakukan pada vector, menggunakan loop `for`:

```rust
{{#rustdoc_include ../listings/ch08-common-collections/no-listing-03-iterate-over-hashmap/src/main.rs:here}}
```

Kode ini akan mencetak setiap pasangan dalam urutan yang arbitrer:

```text
Yellow: 50
Blue: 10
```

<!-- Old headings. Do not remove or links may break. -->

<a id="hash-maps-and-ownership"></a>

### Mengelola Ownership di Hash Map

Untuk tipe yang mengimplementasikan trait `Copy`, seperti `i32`, value-nya disalin ke dalam hash map. Untuk value yang dimiliki seperti `String`, value-nya akan dipindahkan dan hash map akan menjadi pemilik value tersebut, seperti yang ditunjukkan di Listing 8-22.

<Listing number="8-22" caption="Menunjukkan bahwa key dan value dimiliki oleh hash map setelah disisipkan">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-22/src/main.rs:here}}
```

</Listing>

Kita tidak bisa menggunakan variabel `field_name` dan `field_value` setelah keduanya dipindahkan ke hash map dengan pemanggilan `insert`.

Jika kita menyisipkan reference ke value ke dalam hash map, value-nya tidak akan dipindahkan ke dalam hash map. Value yang ditunjuk oleh reference tersebut harus valid setidaknya selama hash map tersebut valid. Kita akan membahas lebih lanjut tentang masalah ini di [“Validating References with
Lifetimes”][validating-references-with-lifetimes]<!-- ignore --> di Bab 10.

### Memperbarui Hash Map

Meskipun jumlah pasangan key dan value bisa bertambah, setiap key unik hanya bisa memiliki satu value yang terkait dengannya pada satu waktu (tetapi tidak sebaliknya: Misalnya, baik tim Blue maupun tim Yellow bisa memiliki value `10` yang tersimpan di hash map `scores`).

Ketika kamu ingin mengubah data di sebuah hash map, kamu harus memutuskan bagaimana menangani kasus ketika sebuah key sudah memiliki value yang ditetapkan. Kamu bisa mengganti value lama dengan value baru, mengabaikan sepenuhnya value lama. Kamu bisa mempertahankan value lama dan mengabaikan value baru, hanya menambahkan value baru jika key tersebut _tidak_ sudah memiliki value. Atau kamu bisa menggabungkan value lama dan value baru. Mari kita lihat bagaimana melakukan masing-masing ini!

#### Menimpa Sebuah Value

Jika kita menyisipkan sebuah key dan value ke dalam hash map lalu menyisipkan key yang sama dengan value yang berbeda, value yang terkait dengan key tersebut akan diganti. Meskipun kode di Listing 8-23 memanggil `insert` dua kali, hash map hanya akan berisi satu pasangan key-value karena kita menyisipkan value untuk key tim Blue pada kedua kalinya.

<Listing number="8-23" caption="Mengganti value yang tersimpan dengan key tertentu">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-23/src/main.rs:here}}
```

</Listing>

Kode ini akan mencetak `{"Blue": 25}`. Value asli `10` telah ditimpa.

<!-- Old headings. Do not remove or links may break. -->

<a id="only-inserting-a-value-if-the-key-has-no-value"></a>

#### Menambahkan Key dan Value Hanya Jika Key Belum Ada

Sering kali kita memeriksa apakah sebuah key tertentu sudah ada di hash map dengan sebuah value lalu mengambil tindakan berikut: Jika key tersebut memang ada di hash map, value yang ada harus tetap seperti apa adanya; jika key tersebut tidak ada, sisipkan key itu dan sebuah value untuknya.

Hash map memiliki API khusus untuk ini yang disebut `entry` yang mengambil key yang ingin kamu periksa sebagai parameter. Return value dari method `entry` adalah sebuah enum yang disebut `Entry` yang merepresentasikan sebuah value yang mungkin ada atau mungkin tidak ada. Katakanlah kita ingin memeriksa apakah key untuk tim Yellow memiliki value yang terkait dengannya. Jika tidak, kita ingin menyisipkan value `50`, dan hal yang sama untuk tim Blue. Menggunakan API `entry`, kodenya terlihat seperti Listing 8-24.

<Listing number="8-24" caption="Menggunakan method `entry` untuk hanya menyisipkan jika key belum memiliki value">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-24/src/main.rs:here}}
```

</Listing>

Method `or_insert` pada `Entry` didefinisikan untuk mengembalikan reference mutable ke value untuk key `Entry` yang sesuai jika key tersebut ada, dan jika tidak, ia menyisipkan parameter sebagai value baru untuk key ini dan mengembalikan reference mutable ke value baru tersebut. Teknik ini jauh lebih bersih daripada menulis logikanya sendiri dan, sebagai tambahan, lebih bersahabat dengan borrow checker.

Menjalankan kode di Listing 8-24 akan mencetak `{"Yellow": 50, "Blue": 10}`. Pemanggilan pertama `entry` akan menyisipkan key untuk tim Yellow dengan value `50` karena tim Yellow belum memiliki value. Pemanggilan kedua `entry` tidak akan mengubah hash map, karena tim Blue sudah memiliki value `10`.

#### Memperbarui Value Berdasarkan Value Lama

Kasus penggunaan umum lainnya untuk hash map adalah mencari value sebuah key lalu memperbaruinya berdasarkan value lama. Misalnya, Listing 8-25 menunjukkan kode yang menghitung berapa kali setiap kata muncul dalam suatu teks. Kita menggunakan hash map dengan kata-kata sebagai key dan menaikkan value-nya untuk melacak berapa kali kita telah melihat kata tersebut. Jika ini pertama kalinya kita melihat sebuah kata, kita akan terlebih dahulu menyisipkan value `0`.

<Listing number="8-25" caption="Menghitung kemunculan kata menggunakan hash map yang menyimpan kata dan jumlahnya">

```rust
{{#rustdoc_include ../listings/ch08-common-collections/listing-08-25/src/main.rs:here}}
```

</Listing>

Kode ini akan mencetak `{"world": 2, "hello": 1, "wonderful": 1}`. Kamu mungkin melihat pasangan key-value yang sama tercetak dalam urutan yang berbeda: Ingat dari [“Accessing
Values in a Hash Map”][access]<!-- ignore --> bahwa iterasi atas sebuah hash map terjadi dalam urutan yang arbitrer.

Method `split_whitespace` mengembalikan sebuah iterator atas subslice, dipisahkan oleh whitespace, dari value di `text`. Method `or_insert` mengembalikan reference mutable (`&mut V`) ke value untuk key yang ditentukan. Di sini, kita menyimpan reference mutable tersebut di variabel `count`, jadi untuk menetapkan ke value tersebut, kita harus terlebih dahulu melakukan dereference pada `count` menggunakan asterisk (`*`). Reference mutable keluar dari scope di akhir loop `for`, jadi semua perubahan ini aman dan diizinkan oleh aturan borrowing.

### Hashing Function

Secara default, `HashMap` menggunakan hashing function yang disebut _SipHash_ yang dapat memberikan ketahanan terhadap serangan denial-of-service (DoS) yang melibatkan hash table[^siphash]<!-- ignore -->. Ini bukan algoritma hashing tercepat yang tersedia, tetapi trade-off untuk keamanan yang lebih baik yang datang dengan penurunan performa sepadan. Jika kamu melakukan profiling pada kodemu dan menemukan bahwa hash function default terlalu lambat untuk keperluanmu, kamu bisa beralih ke function lain dengan menentukan hasher yang berbeda. Sebuah _hasher_ adalah tipe yang mengimplementasikan trait `BuildHasher`. Kita akan membahas trait dan cara mengimplementasikannya di [Bab 10][traits]<!-- ignore -->. Kamu tidak harus mengimplementasikan hasher-mu sendiri dari awal; [crates.io](https://crates.io/)<!-- ignore --> memiliki library yang dibagikan oleh pengguna Rust lain yang menyediakan hasher yang mengimplementasikan banyak algoritma hashing umum.

[^siphash]: [https://en.wikipedia.org/wiki/SipHash](https://en.wikipedia.org/wiki/SipHash)

## Ringkasan

Vector, string, dan hash map akan menyediakan banyak fungsionalitas yang diperlukan dalam program saat kamu perlu menyimpan, mengakses, dan memodifikasi data. Berikut beberapa latihan yang sekarang seharusnya sudah bisa kamu selesaikan:

1. Diberikan sebuah daftar integer, gunakan vector dan kembalikan median (saat diurutkan, nilai di posisi tengah) dan mode (nilai yang paling sering muncul; hash map akan membantu di sini) dari daftar tersebut.
1. Konversi string ke Pig Latin. Konsonan pertama dari setiap kata dipindahkan ke akhir kata dan _ay_ ditambahkan, sehingga _first_ menjadi _irst-fay_. Kata yang dimulai dengan vokal mendapat tambahan _hay_ di akhir (_apple_ menjadi _apple-hay_). Ingat detail tentang encoding UTF-8!
1. Menggunakan hash map dan vector, buat antarmuka teks yang memungkinkan pengguna menambahkan nama karyawan ke sebuah departemen di perusahaan; misalnya, "Add Sally to Engineering" atau "Add Amir to Sales." Lalu, biarkan pengguna mengambil daftar semua orang di sebuah departemen atau semua orang di perusahaan berdasarkan departemen, diurutkan secara alfabetis.

Dokumentasi API standard library menjelaskan method yang dimiliki vector, string, dan hash map yang akan membantu untuk latihan-latihan ini!

Kita mulai masuk ke program yang lebih kompleks di mana operasi bisa gagal, jadi ini waktu yang tepat untuk membahas error handling. Kita akan bahas itu selanjutnya!

[validating-references-with-lifetimes]: ch10-03-lifetime-syntax.html#validating-references-with-lifetimes
[access]: #accessing-values-in-a-hash-map
[traits]: ch10-02-traits.html
