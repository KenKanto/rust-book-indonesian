<!-- Old headings. Do not remove or links may break. -->

<a id="the-match-control-flow-operator"></a>

## Konstruk Control Flow `match`

Rust punya konstruk control flow yang sangat kuat bernama `match` yang memungkinkanmu membandingkan sebuah nilai dengan serangkaian pattern lalu mengeksekusi kode berdasarkan pattern mana yang cocok. Pattern bisa tersusun dari nilai literal, nama variable, wildcard, dan banyak hal lainnya; [Bab 19][ch19-00-patterns]<!-- ignore --> membahas semua jenis pattern yang berbeda dan apa fungsinya. Kekuatan `match` berasal dari ekspresivitas pattern-nya dan fakta bahwa compiler memastikan semua kemungkinan kasus sudah ditangani.

Bayangkan ekspresi `match` seperti mesin penyortir koin: Koin meluncur di sepanjang lintasan dengan lubang-lubang berukuran beragam, dan setiap koin jatuh melalui lubang pertama yang ditemuinya yang muat untuknya. Dengan cara yang sama, nilai melewati setiap pattern dalam sebuah `match`, dan pada pattern pertama yang "cocok" dengan nilai tersebut, nilai itu jatuh ke code block terkait untuk digunakan selama eksekusi.

Ngomong-ngomong soal koin, mari kita pakai koin sebagai contoh menggunakan `match`! Kita bisa menulis sebuah function yang menerima koin US yang tidak diketahui dan, dengan cara yang mirip mesin penghitung tadi, menentukan koin apa itu dan mengembalikan nilainya dalam satuan sen, seperti yang ditunjukkan pada Listing 6-3.

<Listing number="6-3" caption="Sebuah enum dan ekspresi `match` yang memiliki varian-varian enum sebagai pattern-nya">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-03/src/main.rs:here}}
```

</Listing>

Mari kita uraikan `match` di dalam function `value_in_cents`. Pertama, kita tuliskan keyword `match` diikuti dengan sebuah ekspresi, yang dalam kasus ini adalah nilai `coin`. Ini terlihat sangat mirip dengan ekspresi kondisional yang dipakai bersama `if`, tapi ada perbedaan besar: Dengan `if`, kondisinya harus dievaluasi menjadi nilai Boolean, tapi di sini bisa bertipe apa pun. Tipe `coin` dalam contoh ini adalah enum `Coin` yang kita definisikan di baris pertama.

Berikutnya adalah arm-arm `match`. Sebuah arm punya dua bagian: sebuah pattern dan sejumlah kode. Arm pertama di sini punya pattern berupa nilai `Coin::Penny` lalu operator `=>` yang memisahkan pattern dan kode yang akan dijalankan. Kode dalam kasus ini hanyalah nilai `1`. Setiap arm dipisahkan dari arm berikutnya dengan koma.

Ketika ekspresi `match` dieksekusi, ia membandingkan nilai hasilnya dengan pattern setiap arm, secara berurutan. Jika sebuah pattern cocok dengan nilai tersebut, kode yang terkait dengan pattern itu dieksekusi. Jika pattern itu tidak cocok dengan nilai tersebut, eksekusi berlanjut ke arm berikutnya, mirip seperti pada mesin penyortir koin. Kita bisa punya arm sebanyak yang kita butuhkan: Dalam Listing 6-3, `match` kita punya empat arm.

Kode yang terkait dengan setiap arm adalah sebuah ekspresi, dan nilai hasil dari ekspresi pada arm yang cocok adalah nilai yang dikembalikan untuk keseluruhan ekspresi `match`.

Kita biasanya tidak memakai kurung kurawal jika kode arm match-nya pendek, seperti pada Listing 6-3 di mana setiap arm hanya mengembalikan sebuah nilai. Jika kamu ingin menjalankan beberapa baris kode dalam sebuah arm match, kamu harus memakai kurung kurawal, dan koma setelah arm tersebut menjadi opsional. Sebagai contoh, kode berikut mencetak "Lucky penny!" setiap kali method tersebut dipanggil dengan `Coin::Penny`, tapi tetap mengembalikan nilai terakhir dari block tersebut, yaitu `1`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-08-match-arm-multiple-lines/src/main.rs:here}}
```

### Pattern yang Mengikat ke Nilai

Fitur berguna lainnya dari arm match adalah mereka bisa mengikat ke bagian-bagian dari nilai yang cocok dengan pattern. Beginilah cara kita mengekstrak nilai dari varian enum.

Sebagai contoh, mari kita ubah salah satu varian enum kita agar menyimpan data di dalamnya. Dari tahun 1999 hingga 2008, Amerika Serikat mencetak quarter dengan desain berbeda untuk masing-masing dari 50 negara bagian di salah satu sisinya. Tidak ada koin lain yang mendapat desain negara bagian, jadi hanya quarter yang punya nilai tambahan ini. Kita bisa menambahkan informasi ini ke `enum` kita dengan mengubah varian `Quarter` agar menyertakan nilai `UsState` yang disimpan di dalamnya, yang sudah kita lakukan pada Listing 6-4.

<Listing number="6-4" caption="Sebuah enum `Coin` di mana varian `Quarter` juga menyimpan nilai `UsState`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-04/src/main.rs:here}}
```

</Listing>

Mari kita bayangkan seorang teman sedang mencoba mengoleksi semua 50 quarter negara bagian. Sambil kita menyortir uang receh berdasarkan jenis koin, kita juga akan menyebutkan nama negara bagian yang terkait dengan setiap quarter sehingga jika itu salah satu yang belum dimiliki teman kita, mereka bisa menambahkannya ke koleksi mereka.

Dalam ekspresi match untuk kode ini, kita menambahkan sebuah variable bernama `state` ke pattern yang cocok dengan nilai varian `Coin::Quarter`. Ketika sebuah `Coin::Quarter` cocok, variable `state` akan mengikat ke nilai negara bagian quarter tersebut. Lalu, kita bisa memakai `state` dalam kode untuk arm itu, seperti ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-09-variable-in-pattern/src/main.rs:here}}
```

Jika kita memanggil `value_in_cents(Coin::Quarter(UsState::Alaska))`, `coin` akan bernilai `Coin::Quarter(UsState::Alaska)`. Ketika kita membandingkan nilai itu dengan setiap arm match, tidak ada yang cocok sampai kita mencapai `Coin::Quarter(state)`. Pada titik itu, binding untuk `state` akan bernilai `UsState::Alaska`. Kita kemudian bisa memakai binding itu dalam ekspresi `println!`, sehingga mendapatkan nilai state bagian dalam dari varian enum `Coin` untuk `Quarter`.

<!-- Old headings. Do not remove or links may break. -->

<a id="matching-with-optiont"></a>

### Pattern `match` untuk `Option<T>`


Di bagian sebelumnya, kita ingin mendapatkan nilai `T` bagian dalam dari kasus `Some` saat menggunakan `Option<T>`; kita juga bisa menangani `Option<T>` menggunakan `match`, seperti yang kita lakukan dengan enum `Coin`! Alih-alih membandingkan koin, kita akan membandingkan varian-varian `Option<T>`, tapi cara kerja ekspresi `match` tetap sama.

Katakanlah kita ingin menulis sebuah function yang menerima `Option<i32>` dan, jika ada nilai di dalamnya, menambahkan 1 ke nilai tersebut. Jika tidak ada nilai di dalamnya, function tersebut harus mengembalikan nilai `None` dan tidak mencoba melakukan operasi apa pun.

Function ini sangat mudah ditulis, berkat `match`, dan akan terlihat seperti Listing 6-5.

<Listing number="6-5" caption="Sebuah function yang menggunakan ekspresi `match` pada `Option<i32>`">

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:here}}
```

</Listing>

Mari kita periksa eksekusi pertama `plus_one` lebih detail. Ketika kita memanggil `plus_one(five)`, variable `x` di dalam body `plus_one` akan bernilai `Some(5)`. Kita kemudian membandingkannya dengan setiap arm match:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

Nilai `Some(5)` tidak cocok dengan pattern `None`, jadi kita lanjut ke arm berikutnya:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:second_arm}}
```

Apakah `Some(5)` cocok dengan `Some(i)`? Cocok! Kita punya varian yang sama. `i` mengikat ke nilai yang terkandung dalam `Some`, jadi `i` bernilai `5`. Kode dalam arm match itu kemudian dieksekusi, jadi kita menambahkan 1 ke nilai `i` dan membuat nilai `Some` baru dengan total kita `6` di dalamnya.

Sekarang mari kita pertimbangkan pemanggilan kedua `plus_one` pada Listing 6-5, di mana `x` bernilai `None`. Kita masuk ke `match` dan membandingkan dengan arm pertama:

```rust,ignore
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/listing-06-05/src/main.rs:first_arm}}
```

Cocok! Tidak ada nilai untuk ditambahkan, jadi program berhenti dan mengembalikan nilai `None` di sisi kanan `=>`. Karena arm pertama cocok, tidak ada arm lain yang dibandingkan.

Menggabungkan `match` dan enum berguna dalam banyak situasi. Kamu akan sering melihat pola ini dalam kode Rust: `match` terhadap sebuah enum, mengikat sebuah variable ke data di dalamnya, lalu mengeksekusi kode berdasarkan itu. Ini agak rumit pada awalnya, tapi begitu kamu terbiasa, kamu akan berharap fitur ini ada di semua bahasa. Ini secara konsisten menjadi favorit para pengguna.

### Match Bersifat Exhaustive

Ada satu aspek lain dari `match` yang perlu kita bahas: Pattern dari arm-arm-nya harus mencakup semua kemungkinan. Pertimbangkan versi function `plus_one` kita ini, yang punya bug dan tidak akan compile:

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/src/main.rs:here}}
```

Kita tidak menangani kasus `None`, jadi kode ini akan menyebabkan bug. Untungnya, ini adalah bug yang diketahui cara menangkapnya oleh Rust. Jika kita mencoba meng-compile kode ini, kita akan mendapatkan error ini:

```console
{{#include ../listings/ch06-enums-and-pattern-matching/no-listing-10-non-exhaustive-match/output.txt}}
```

Rust tahu bahwa kita tidak mencakup setiap kemungkinan kasus dan bahkan tahu pattern mana yang kita lupakan! Match di Rust bersifat _exhaustive_: Kita harus menghabiskan setiap kemungkinan terakhir agar kode tersebut valid. Terutama dalam kasus `Option<T>`, ketika Rust mencegah kita melupakan untuk menangani kasus `None` secara eksplisit, ia melindungi kita dari mengasumsikan bahwa kita punya sebuah nilai padahal kita mungkin punya null, sehingga membuat kesalahan bernilai miliaran dolar yang dibahas sebelumnya menjadi mustahil.

### Pattern Catch-All dan Placeholder `_`

Menggunakan enum, kita juga bisa mengambil aksi khusus untuk beberapa nilai tertentu, tapi untuk semua nilai lainnya mengambil satu aksi default. Bayangkan kita sedang mengimplementasikan sebuah game di mana, jika kamu melempar dadu dan mendapat angka 3, pemainmu tidak bergerak tapi malah mendapat topi baru yang keren. Jika kamu mendapat angka 7, pemainmu kehilangan topi keren. Untuk semua nilai lainnya, pemainmu bergerak sejumlah langkah itu di papan permainan. Berikut adalah `match` yang mengimplementasikan logika tersebut, dengan hasil lemparan dadu di-hardcode alih-alih nilai acak, dan semua logika lainnya direpresentasikan oleh function tanpa body karena mengimplementasikannya secara nyata di luar cakupan contoh ini:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-15-binding-catchall/src/main.rs:here}}
```

Untuk dua arm pertama, pattern-nya adalah nilai literal `3` dan `7`. Untuk arm terakhir yang mencakup setiap nilai lain yang mungkin, pattern-nya adalah variable yang kita pilih untuk dinamai `other`. Kode yang dijalankan untuk arm `other` menggunakan variable tersebut dengan meneruskannya ke function `move_player`.

Kode ini compile, meskipun kita belum mendaftar semua nilai yang mungkin dimiliki sebuah `u8`, karena pattern terakhir akan cocok dengan semua nilai yang tidak didaftarkan secara spesifik. Pattern catch-all ini memenuhi persyaratan bahwa `match` harus exhaustive. Perhatikan bahwa kita harus menaruh arm catch-all di akhir karena pattern dievaluasi secara berurutan. Jika kita menaruh arm catch-all lebih awal, arm lainnya tidak akan pernah dijalankan, jadi Rust akan memperingatkan kita jika kita menambahkan arm setelah catch-all!

Rust juga punya pattern yang bisa kita pakai ketika kita ingin catch-all tapi tidak ingin _menggunakan_ nilai dalam pattern catch-all tersebut: `_` adalah pattern khusus yang cocok dengan nilai apa pun dan tidak mengikat ke nilai tersebut. Ini memberi tahu Rust bahwa kita tidak akan menggunakan nilai itu, jadi Rust tidak akan memperingatkan kita tentang variable yang tidak terpakai.

Mari kita ubah aturan game-nya: Sekarang, jika kamu mendapat angka selain 3 atau 7, kamu harus melempar lagi. Kita tidak lagi perlu menggunakan nilai catch-all, jadi kita bisa mengubah kode kita untuk memakai `_` alih-alih variable bernama `other`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-16-underscore-catchall/src/main.rs:here}}
```

Contoh ini juga memenuhi persyaratan exhaustiveness karena kita secara eksplisit mengabaikan semua nilai lain di arm terakhir; kita tidak melupakan apa pun.

Terakhir, kita akan mengubah aturan game sekali lagi sehingga tidak ada hal lain yang terjadi pada giliranmu jika kamu mendapat angka selain 3 atau 7. Kita bisa mengekspresikannya dengan menggunakan unit value (tipe tuple kosong yang kita sebutkan di bagian [“The Tuple Type”][tuples]<!-- ignore -->) sebagai kode yang menyertai arm `_`:

```rust
{{#rustdoc_include ../listings/ch06-enums-and-pattern-matching/no-listing-17-underscore-unit/src/main.rs:here}}
```

Di sini, kita memberi tahu Rust secara eksplisit bahwa kita tidak akan menggunakan nilai lain apa pun yang tidak cocok dengan pattern di arm sebelumnya, dan kita tidak ingin menjalankan kode apa pun dalam kasus ini.

Ada lebih banyak tentang pattern dan matching yang akan kita bahas di [Bab 19][ch19-00-patterns]<!-- ignore -->. Untuk sekarang, kita akan beralih ke sintaks `if let`, yang bisa berguna dalam situasi di mana ekspresi `match` agak terlalu bertele-tele.

[tuples]: ch03-02-data-types.html#the-tuple-type
[ch19-00-patterns]: ch19-00-patterns.html
