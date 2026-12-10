## Sintaks Pattern

Di bagian ini, kita kumpulkan semua sintaks yang valid dalam pattern dan bahas kenapa serta kapan kamu mungkin ingin memakai masing-masingnya.

### Mencocokkan Literal

Seperti yang kamu lihat di Bab 6, kamu bisa mencocokkan pattern terhadap literal secara langsung. Kode berikut memberikan beberapa contoh:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-01-literals/src/main.rs:here}}
```

Kode ini mencetak `one` karena nilai di `x` adalah `1`. Sintaks ini berguna ketika kamu ingin kode kamu melakukan suatu aksi jika mendapat nilai konkret tertentu.

### Mencocokkan Named Variable

Named variable adalah pattern irrefutable yang cocok dengan nilai apa pun, dan kita sudah memakainya berkali-kali di buku ini. Namun, ada komplikasi ketika kamu memakai named variable di ekspresi `match`, `if let`, atau `while let`. Karena setiap jenis ekspresi ini memulai scope baru, variabel yang dideklarasikan sebagai bagian dari pattern di dalam ekspresi tersebut akan men-shadow variabel dengan nama yang sama di luar konstruk tersebut, seperti halnya semua variabel. Di Listing 19-11, kita mendeklarasikan variabel bernama `x` dengan nilai `Some(5)` dan variabel `y` dengan nilai `10`. Lalu kita membuat ekspresi `match` pada nilai `x`. Perhatikan pattern di match arm dan `println!` di akhir, dan coba tebak apa yang akan dicetak kode ini sebelum menjalankannya atau membaca lebih lanjut.

<Listing number="19-11" file-name="src/main.rs" caption="Ekspresi `match` dengan arm yang memperkenalkan variabel baru yang men-shadow variabel `y` yang sudah ada">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-11/src/main.rs:here}}
```

</Listing>

Mari kita telusuri apa yang terjadi saat ekspresi `match` berjalan. Pattern di match arm pertama tidak cocok dengan nilai `x` yang didefinisikan, jadi kode berlanjut.

Pattern di match arm kedua memperkenalkan variabel baru bernama `y` yang akan cocok dengan nilai apa pun di dalam nilai `Some`. Karena kita berada di scope baru di dalam ekspresi `match`, ini adalah variabel `y` baru, bukan `y` yang kita deklarasikan di awal dengan nilai `10`. Binding `y` baru ini akan cocok dengan nilai apa pun di dalam `Some`, yang mana itulah yang kita punya di `x`. Oleh karena itu, `y` baru ini terikat ke nilai dalam dari `Some` di `x`. Nilai itu adalah `5`, jadi ekspresi untuk arm tersebut dieksekusi dan mencetak `Matched, y = 5`.

Jika `x` adalah nilai `None` alih-alih `Some(5)`, pattern di dua arm pertama tidak akan cocok, jadi nilainya akan cocok dengan underscore. Kita tidak memperkenalkan variabel `x` di pattern arm underscore, jadi `x` di ekspresi tersebut masih `x` luar yang belum di-shadow. Dalam kasus hipotetis ini, `match` akan mencetak `Default case, x = None`.

Ketika ekspresi `match` selesai, scope-nya berakhir, begitu juga scope `y` dalam. `println!` terakhir menghasilkan `at the end: x = Some(5), y = 10`.

Untuk membuat ekspresi `match` yang membandingkan nilai `x` dan `y` luar, alih-alih memperkenalkan variabel baru yang men-shadow variabel `y` yang ada, kita perlu memakai kondisional match guard sebagai gantinya. Kita akan membahas match guard nanti di bagian [“Menambahkan Kondisional dengan Match Guard”](#adding-conditionals-with-match-guards)<!-- ignore -->.

<!-- Old headings. Do not remove or links may break. -->
<a id="multiple-patterns"></a>

### Mencocokkan Beberapa Pattern

Di ekspresi `match`, kamu bisa mencocokkan beberapa pattern menggunakan sintaks `|`, yang merupakan operator pattern _or_. Sebagai contoh, dalam kode berikut, kita mencocokkan nilai `x` terhadap match arm, yang pertama memiliki opsi _or_, artinya jika nilai `x` cocok dengan salah satu nilai di arm tersebut, kode arm itu akan berjalan:


```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-02-multiple-patterns/src/main.rs:here}}
```

Kode ini mencetak `one or two`.

### Mencocokkan Rentang Nilai dengan `..=`

Sintaks `..=` memungkinkan kita mencocokkan ke rentang nilai inklusif. Dalam kode berikut, ketika sebuah pattern cocok dengan salah satu nilai dalam rentang yang diberikan, arm tersebut akan dieksekusi:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-03-ranges/src/main.rs:here}}
```

Jika `x` adalah `1`, `2`, `3`, `4`, atau `5`, arm pertama akan cocok. Sintaks ini lebih praktis untuk banyak nilai match daripada memakai operator `|` untuk mengekspresikan ide yang sama; jika kita memakai `|`, kita harus menentukan `1 | 2 | 3 | 4 | 5`. Menentukan rentang jauh lebih singkat, terutama jika kita ingin mencocokkan, misalnya, angka apa pun antara 1 dan 1.000!

Compiler memeriksa bahwa rentang tidak kosong saat compile time, dan karena satu-satunya tipe yang bisa Rust tentukan apakah rentang kosong atau tidak adalah `char` dan nilai numerik, rentang hanya diizinkan dengan nilai numerik atau `char`.

Berikut contoh menggunakan rentang nilai `char`:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-04-ranges-of-char/src/main.rs:here}}
```

Rust bisa tahu bahwa `'c'` berada dalam rentang pattern pertama dan mencetak `early ASCII letter`.

### Destructuring untuk Memecah Nilai

Kita juga bisa memakai pattern untuk destructure struct, enum, dan tuple untuk memakai bagian-bagian berbeda dari nilai-nilai tersebut. Mari kita telusuri masing-masing nilai.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs"></a>

#### Struct

Listing 19-12 menunjukkan struct `Point` dengan dua field, `x` dan `y`, yang bisa kita pecah menggunakan pattern dengan statement `let`.

<Listing number="19-12" file-name="src/main.rs" caption="Destructuring field struct ke variabel terpisah">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-12/src/main.rs}}
```

</Listing>

Kode ini membuat variabel `a` dan `b` yang cocok dengan nilai field `x` dan `y` dari struct `p`. Contoh ini menunjukkan bahwa nama variabel di pattern tidak harus sama dengan nama field struct. Namun, umum untuk mencocokkan nama variabel dengan nama field agar lebih mudah mengingat variabel mana berasal dari field mana. Karena penggunaan umum ini, dan karena menulis `let Point { x: x, y: y } = p;` mengandung banyak duplikasi, Rust memiliki shorthand untuk pattern yang mencocokkan field struct: Kamu hanya perlu mencantumkan nama field struct, dan variabel yang dibuat dari pattern akan memiliki nama yang sama. Listing 19-13 berperilaku sama dengan kode di Listing 19-12, tetapi variabel yang dibuat di pattern `let` adalah `x` dan `y` alih-alih `a` dan `b`.

<Listing number="19-13" file-name="src/main.rs" caption="Destructuring field struct menggunakan shorthand field struct">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-13/src/main.rs}}
```

</Listing>

Kode ini membuat variabel `x` dan `y` yang cocok dengan field `x` dan `y` dari variabel `p`. Hasilnya, variabel `x` dan `y` berisi nilai dari struct `p`.

Kita juga bisa destructure dengan nilai literal sebagai bagian dari pattern struct alih-alih membuat variabel untuk semua field. Melakukan hal ini memungkinkan kita menguji beberapa field untuk nilai tertentu sambil membuat variabel untuk destructure field lainnya.

Di Listing 19-14, kita punya ekspresi `match` yang memisahkan nilai `Point` menjadi tiga kasus: titik yang terletak langsung pada sumbu `x` (yang benar ketika `y = 0`), pada sumbu `y` (`x = 0`), atau pada keduanya.

<Listing number="19-14" file-name="src/main.rs" caption="Destructuring dan mencocokkan nilai literal dalam satu pattern">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-14/src/main.rs:here}}
```

</Listing>

Arm pertama akan cocok dengan titik apa pun yang terletak pada sumbu `x` dengan menentukan bahwa field `y` cocok jika nilainya cocok dengan literal `0`. Pattern tetap membuat variabel `x` yang bisa kita pakai di kode untuk arm ini.

Serupa, arm kedua mencocokkan titik apa pun pada sumbu `y` dengan menentukan bahwa field `x` cocok jika nilainya `0` dan membuat variabel `y` untuk nilai field `y`. Arm ketiga tidak menentukan literal apa pun, jadi ia mencocokkan `Point` lainnya dan membuat variabel untuk kedua field `x` dan `y`.

Dalam contoh ini, nilai `p` cocok dengan arm kedua karena `x` berisi `0`, jadi kode ini akan mencetak `On the y axis at 7`.

Ingat bahwa ekspresi `match` berhenti memeriksa arm setelah menemukan pattern pertama yang cocok, jadi meskipun `Point { x: 0, y: 0 }` berada pada sumbu `x` dan sumbu `y`, kode ini hanya akan mencetak `On the x axis at 0`.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-enums"></a>

#### Enum

Kita sudah destructure enum di buku ini (misalnya, Listing 6-5 di Bab 6), tetapi kita belum secara eksplisit membahas bahwa pattern untuk destructure enum sesuai dengan cara data yang disimpan di dalam enum didefinisikan. Sebagai contoh, di Listing 19-15, kita memakai enum `Message` dari Listing 6-2 dan menulis `match` dengan pattern yang akan destructure setiap nilai dalam.

<Listing number="19-15" file-name="src/main.rs" caption="Destructuring varian enum yang menyimpan berbagai jenis nilai">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-15/src/main.rs}}
```

</Listing>

Kode ini akan mencetak `Change color to red 0, green 160, and blue 255`. Coba ubah nilai `msg` untuk melihat kode dari arm lain berjalan.

Untuk varian enum tanpa data, seperti `Message::Quit`, kita tidak bisa destructure nilainya lebih jauh. Kita hanya bisa mencocokkan pada nilai literal `Message::Quit`, dan tidak ada variabel dalam pattern tersebut.

Untuk varian enum mirip struct, seperti `Message::Move`, kita bisa memakai pattern serupa dengan pattern yang kita tentukan untuk mencocokkan struct. Setelah nama varian, kita letakkan kurung kurawal lalu cantumkan field dengan variabel sehingga kita memecah bagian-bagiannya untuk dipakai di kode arm ini. Di sini kita memakai bentuk shorthand seperti yang kita lakukan di Listing 19-13.

Untuk varian enum mirip tuple, seperti `Message::Write` yang menyimpan tuple dengan satu elemen dan `Message::ChangeColor` yang menyimpan tuple dengan tiga elemen, pattern-nya serupa dengan pattern yang kita tentukan untuk mencocokkan tuple. Jumlah variabel di pattern harus cocok dengan jumlah elemen di varian yang kita cocokkan.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-nested-structs-and-enums"></a>

#### Struct dan Enum Bersarang

Sejauh ini, contoh kita semuanya mencocokkan struct atau enum satu level dalam, tetapi pencocokan juga bisa bekerja pada item bersarang! Sebagai contoh, kita bisa refactor kode di Listing 19-15 untuk mendukung warna RGB dan HSV di pesan `ChangeColor`, seperti yang ditunjukkan di Listing 19-16.

<Listing number="19-16" caption="Mencocokkan pada enum bersarang">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-16/src/main.rs}}
```

</Listing>

Pattern arm pertama di ekspresi `match` mencocokkan varian enum `Message::ChangeColor` yang berisi varian `Color::Rgb`; lalu, pattern terikat ke tiga nilai `i32` dalam. Pattern arm kedua juga mencocokkan varian enum `Message::ChangeColor`, tetapi enum dalamnya mencocokkan `Color::Hsv` sebagai gantinya. Kita bisa menentukan kondisi kompleks ini dalam satu ekspresi `match`, meskipun dua enum terlibat.

<!-- Old headings. Do not remove or links may break. -->

<a id="destructuring-structs-and-tuples"></a>

#### Struct dan Tuple

Kita bisa mencampur, mencocokkan, dan menyusun pattern destructuring dengan cara yang bahkan lebih kompleks. Contoh berikut menunjukkan destructure rumit di mana kita menyusun struct dan tuple di dalam tuple dan destructure semua nilai primitifnya:

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/no-listing-05-destructuring-structs-and-tuples/src/main.rs:here}}
```

Kode ini memungkinkan kita memecah tipe kompleks menjadi bagian-bagian komponennya sehingga kita bisa memakai nilai yang kita minati secara terpisah.

Destructuring dengan pattern adalah cara praktis untuk memakai bagian-bagian nilai, seperti nilai dari setiap field di struct, secara terpisah satu sama lain.

### Mengabaikan Nilai dalam Pattern

Kamu sudah melihat bahwa terkadang berguna untuk mengabaikan nilai dalam pattern, seperti di arm terakhir `match`, untuk mendapatkan catch-all yang sebenarnya tidak melakukan apa pun tetapi memperhitungkan semua nilai yang mungkin tersisa. Ada beberapa cara untuk mengabaikan seluruh nilai atau bagian dari nilai dalam pattern: memakai pattern `_` (yang sudah kamu lihat), memakai pattern `_` di dalam pattern lain, memakai nama yang dimulai dengan underscore, atau memakai `..` untuk mengabaikan bagian nilai yang tersisa. Mari kita jelajahi bagaimana dan kenapa memakai masing-masing pattern ini.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-entire-value-with-_"></a>

#### Seluruh Nilai dengan `_`

Kita sudah memakai underscore sebagai pattern wildcard yang akan cocok dengan nilai apa pun tetapi tidak terikat ke nilai tersebut. Ini sangat berguna sebagai arm terakhir di ekspresi `match`, tetapi kita juga bisa memakainya di pattern apa pun, termasuk parameter function, seperti yang ditunjukkan di Listing 19-17.

<Listing number="19-17" file-name="src/main.rs" caption="Memakai `_` di signature function">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-17/src/main.rs}}
```

</Listing>

Kode ini akan sepenuhnya mengabaikan nilai `3` yang diteruskan sebagai argumen pertama, dan akan mencetak `This code only uses the y parameter: 4`.

Dalam kebanyakan kasus ketika kamu tidak lagi membutuhkan parameter function tertentu, kamu akan mengubah signature sehingga tidak menyertakan parameter yang tidak dipakai. Mengabaikan parameter function bisa sangat berguna dalam kasus ketika, misalnya, kamu mengimplementasikan trait ketika kamu membutuhkan signature tipe tertentu tetapi body function di implementasimu tidak membutuhkan salah satu parameter. Kamu kemudian menghindari peringatan compiler tentang parameter function yang tidak dipakai, seperti yang akan kamu dapatkan jika memakai nama sebagai gantinya.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-parts-of-a-value-with-a-nested-_"></a>

#### Bagian dari Nilai dengan `_` Bersarang

Kita juga bisa memakai `_` di dalam pattern lain untuk mengabaikan hanya sebagian nilai, misalnya, ketika kita ingin menguji hanya sebagian nilai tetapi tidak memakai bagian lainnya di kode terkait yang ingin kita jalankan. Listing 19-18 menunjukkan kode yang bertanggung jawab mengelola nilai sebuah setting. Kebutuhan bisnisnya adalah pengguna tidak boleh menimpa kustomisasi setting yang sudah ada tetapi bisa meng-unset setting dan memberinya nilai jika saat ini belum di-set.

<Listing number="19-18" caption="Memakai underscore di dalam pattern yang mencocokkan varian `Some` ketika kita tidak perlu memakai nilai di dalam `Some`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-18/src/main.rs:here}}
```

</Listing>

Kode ini akan mencetak `Can't overwrite an existing customized value` lalu `setting is Some(5)`. Di match arm pertama, kita tidak perlu mencocokkan atau memakai nilai di dalam varian `Some` mana pun, tetapi kita perlu menguji kasus ketika `setting_value` dan `new_setting_value` adalah varian `Some`. Dalam kasus itu, kita mencetak alasan tidak mengubah `setting_value`, dan nilainya tidak berubah.

Dalam semua kasus lain (jika `setting_value` atau `new_setting_value` adalah `None`) yang diekspresikan oleh pattern `_` di arm kedua, kita ingin mengizinkan `new_setting_value` menjadi `setting_value`.

Kita juga bisa memakai underscore di beberapa tempat dalam satu pattern untuk mengabaikan nilai tertentu. Listing 19-19 menunjukkan contoh mengabaikan nilai kedua dan keempat dalam tuple berisi lima item.

<Listing number="19-19" caption="Mengabaikan beberapa bagian tuple">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-19/src/main.rs:here}}
```

</Listing>

Kode ini akan mencetak `Some numbers: 2, 8, 32`, dan nilai `4` dan `16` akan diabaikan.

<!-- Old headings. Do not remove or links may break. -->

<a id="ignoring-an-unused-variable-by-starting-its-name-with-_"></a>

#### Variabel yang Tidak Dipakai dengan Memulai Namanya dengan `_`

Jika kamu membuat variabel tetapi tidak memakainya di mana pun, Rust biasanya akan mengeluarkan peringatan karena variabel yang tidak dipakai bisa jadi bug. Namun, terkadang berguna untuk bisa membuat variabel yang belum akan kamu pakai, seperti saat kamu prototyping atau baru memulai proyek. Dalam situasi ini, kamu bisa memberi tahu Rust agar tidak memperingatkanmu tentang variabel yang tidak dipakai dengan memulai nama variabel dengan underscore. Di Listing 19-20, kita membuat dua variabel yang tidak dipakai, tetapi ketika kita meng-compile kode ini, kita seharusnya hanya mendapat peringatan tentang salah satunya.

<Listing number="19-20" file-name="src/main.rs" caption="Memulai nama variabel dengan underscore untuk menghindari peringatan variabel tidak dipakai">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-20/src/main.rs}}
```

</Listing>

Di sini, kita mendapat peringatan tentang tidak memakai variabel `y`, tetapi kita tidak mendapat peringatan tentang tidak memakai `_x`.

Perhatikan bahwa ada perbedaan halus antara memakai hanya `_` dan memakai nama yang dimulai dengan underscore. Sintaks `_x` tetap mengikat nilai ke variabel, sedangkan `_` tidak mengikat sama sekali. Untuk menunjukkan kasus di mana perbedaan ini penting, Listing 19-21 akan memberi kita error.

<Listing number="19-21" caption="Variabel tidak dipakai yang dimulai dengan underscore tetap mengikat nilai, yang mungkin mengambil ownership nilai tersebut.">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-21/src/main.rs:here}}
```

</Listing>

Kita akan menerima error karena nilai `s` tetap akan di-move ke `_s`, yang mencegah kita memakai `s` lagi. Namun, memakai underscore sendirian tidak pernah mengikat ke nilai. Listing 19-22 akan compile tanpa error karena `s` tidak di-move ke `_`.

<Listing number="19-22" caption="Memakai underscore tidak mengikat nilai.">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-22/src/main.rs:here}}
```

</Listing>

Kode ini berjalan dengan baik karena kita tidak pernah mengikat `s` ke apa pun; nilainya tidak di-move.

<a id="ignoring-remaining-parts-of-a-value-with-"></a>

#### Bagian Nilai yang Tersisa dengan `..`

Dengan nilai yang memiliki banyak bagian, kita bisa memakai sintaks `..` untuk memakai bagian tertentu dan mengabaikan sisanya, menghindari kebutuhan mencantumkan underscore untuk setiap nilai yang diabaikan. Pattern `..` mengabaikan bagian nilai apa pun yang belum kita cocokkan secara eksplisit di sisa pattern. Di Listing 19-23, kita punya struct `Point` yang menyimpan koordinat dalam ruang tiga dimensi. Di ekspresi `match`, kita ingin beroperasi hanya pada koordinat `x` dan mengabaikan nilai di field `y` dan `z`.

<Listing number="19-23" caption="Mengabaikan semua field `Point` kecuali `x` dengan memakai `..`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-23/src/main.rs:here}}
```

</Listing>

Kita mencantumkan nilai `x` lalu cukup menyertakan pattern `..`. Ini lebih cepat daripada harus mencantumkan `y: _` dan `z: _`, terutama ketika kita bekerja dengan struct yang memiliki banyak field dalam situasi di mana hanya satu atau dua field yang relevan.

Sintaks `..` akan diperluas ke sebanyak nilai yang dibutuhkan. Listing 19-24 menunjukkan cara memakai `..` dengan tuple.

<Listing number="19-24" file-name="src/main.rs" caption="Mencocokkan hanya nilai pertama dan terakhir dalam tuple dan mengabaikan semua nilai lainnya">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-24/src/main.rs}}
```

</Listing>

Dalam kode ini, nilai pertama dan terakhir dicocokkan dengan `first` dan `last`. `..` akan mencocokkan dan mengabaikan semua yang ada di tengah.

Namun, memakai `..` harus tidak ambigu. Jika tidak jelas nilai mana yang dimaksudkan untuk dicocokkan dan mana yang harus diabaikan, Rust akan memberi kita error. Listing 19-25 menunjukkan contoh memakai `..` secara ambigu, jadi tidak akan compile.

<Listing number="19-25" file-name="src/main.rs" caption="Upaya memakai `..` dengan cara yang ambigu">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-25/src/main.rs}}
```

</Listing>

Ketika kita meng-compile contoh ini, kita mendapat error ini:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-25/output.txt}}
```

Mustahil bagi Rust untuk menentukan berapa banyak nilai dalam tuple yang harus diabaikan sebelum mencocokkan nilai dengan `second` dan kemudian berapa banyak nilai selanjutnya yang harus diabaikan setelahnya. Kode ini bisa berarti kita ingin mengabaikan `2`, mengikat `second` ke `4`, lalu mengabaikan `8`, `16`, dan `32`; atau kita ingin mengabaikan `2` dan `4`, mengikat `second` ke `8`, lalu mengabaikan `16` dan `32`; dan seterusnya. Nama variabel `second` tidak berarti apa pun yang khusus bagi Rust, jadi kita mendapat error compiler karena memakai `..` di dua tempat seperti ini ambigu.

<!-- Old headings. Do not remove or links may break. -->

<a id="extra-conditionals-with-match-guards"></a>

### Menambahkan Kondisional dengan Match Guard

_Match guard_ adalah kondisi `if` tambahan, yang ditentukan setelah pattern di match arm, yang juga harus cocok agar arm tersebut dipilih. Match guard berguna untuk mengekspresikan ide yang lebih kompleks daripada yang bisa dilakukan pattern sendirian. Perhatikan, bagaimanapun, bahwa mereka hanya tersedia di ekspresi `match`, bukan ekspresi `if let` atau `while let`.

Kondisinya bisa memakai variabel yang dibuat di pattern. Listing 19-26 menunjukkan `match` di mana arm pertama memiliki pattern `Some(x)` dan juga memiliki match guard `if x % 2 == 0` (yang akan bernilai `true` jika angkanya genap).

<Listing number="19-26" caption="Menambahkan match guard ke pattern">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-26/src/main.rs:here}}
```

</Listing>

Contoh ini akan mencetak `The number 4 is even`. Ketika `num` dibandingkan dengan pattern di arm pertama, ia cocok karena `Some(4)` cocok dengan `Some(x)`. Lalu, match guard memeriksa apakah sisa pembagian `x` dengan 2 sama dengan 0, dan karena memang begitu, arm pertama dipilih.

Jika `num` adalah `Some(5)` sebagai gantinya, match guard di arm pertama akan bernilai `false` karena sisa pembagian 5 dengan 2 adalah 1, yang tidak sama dengan 0. Rust kemudian akan beralih ke arm kedua, yang akan cocok karena arm kedua tidak memiliki match guard dan karenanya cocok dengan varian `Some` apa pun.

Tidak ada cara untuk mengekspresikan kondisi `if x % 2 == 0` di dalam pattern, jadi match guard memberi kita kemampuan untuk mengekspresikan logika ini. Kekurangan dari ekspresivitas tambahan ini adalah compiler tidak mencoba memeriksa exhaustiveness ketika ekspresi match guard terlibat.

Saat membahas Listing 19-11, kita menyebutkan bahwa kita bisa memakai match guard untuk menyelesaikan masalah pattern-shadowing kita. Ingat bahwa kita membuat variabel baru di dalam pattern di ekspresi `match` alih-alih memakai variabel di luar `match`. Variabel baru itu berarti kita tidak bisa menguji terhadap nilai variabel luar. Listing 19-27 menunjukkan bagaimana kita bisa memakai match guard untuk memperbaiki masalah ini.

<Listing number="19-27" file-name="src/main.rs" caption="Memakai match guard untuk menguji kesetaraan dengan variabel luar">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-27/src/main.rs}}
```

</Listing>

Kode ini sekarang akan mencetak `Default case, x = Some(5)`. Pattern di match arm kedua tidak memperkenalkan variabel baru `y` yang akan men-shadow `y` luar, artinya kita bisa memakai `y` luar di match guard. Alih-alih menentukan pattern sebagai `Some(y)`, yang akan men-shadow `y` luar, kita menentukan `Some(n)`. Ini membuat variabel baru `n` yang tidak men-shadow apa pun karena tidak ada variabel `n` di luar `match`.

Match guard `if n == y` bukan pattern dan karenanya tidak memperkenalkan variabel baru. `y` ini _adalah_ `y` luar alih-alih `y` baru yang men-shadow-nya, dan kita bisa mencari nilai yang memiliki nilai sama dengan `y` luar dengan membandingkan `n` ke `y`.

Kamu juga bisa memakai operator _or_ `|` di match guard untuk menentukan beberapa pattern; kondisi match guard akan berlaku untuk semua pattern. Listing 19-28 menunjukkan presedensi ketika menggabungkan pattern yang memakai `|` dengan match guard. Bagian penting dari contoh ini adalah match guard `if y` berlaku untuk `4`, `5`, _dan_ `6`, meskipun mungkin terlihat seperti `if y` hanya berlaku untuk `6`.

<Listing number="19-28" caption="Menggabungkan beberapa pattern dengan match guard">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-28/src/main.rs:here}}
```

</Listing>

Kondisi match menyatakan bahwa arm hanya cocok jika nilai `x` sama dengan `4`, `5`, atau `6` _dan_ jika `y` bernilai `true`. Ketika kode ini berjalan, pattern arm pertama cocok karena `x` adalah `4`, tetapi match guard `if y` bernilai `false`, jadi arm pertama tidak dipilih. Kode berlanjut ke arm kedua, yang cocok, dan program ini mencetak `no`. Alasannya adalah kondisi `if` berlaku untuk seluruh pattern `4 | 5 | 6`, bukan hanya untuk nilai terakhir `6`. Dengan kata lain, presedensi match guard dalam kaitannya dengan pattern berperilaku seperti ini:

```text
(4 | 5 | 6) if y => ...
```

bukan seperti ini:

```text
4 | 5 | (6 if y) => ...
```

Setelah menjalankan kode, perilaku presedensi menjadi jelas: Jika match guard hanya diterapkan pada nilai terakhir dalam daftar nilai yang ditentukan menggunakan operator `|`, arm tersebut akan cocok, dan program akan mencetak `yes`.

<!-- Old headings. Do not remove or links may break. -->

<a id="-bindings"></a>

### Memakai Binding `@`

Operator _at_ `@` memungkinkan kita membuat variabel yang menyimpan nilai pada saat yang sama kita menguji nilai tersebut untuk kecocokan pattern. Di Listing 19-29, kita ingin menguji bahwa field `id` dari `Message::Hello` berada dalam rentang `3..=7`. Kita juga ingin mengikat nilai ke variabel `id` sehingga kita bisa memakainya di kode yang terkait dengan arm tersebut.

<Listing number="19-29" caption="Memakai `@` untuk mengikat ke nilai dalam pattern sekaligus mengujinya">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-29/src/main.rs:here}}
```

</Listing>

Contoh ini akan mencetak `Found an id in range: 5`. Dengan menentukan `id @` sebelum rentang `3..=7`, kita menangkap nilai apa pun yang cocok dengan rentang tersebut dalam variabel bernama `id` sekaligus menguji bahwa nilai tersebut cocok dengan pattern rentang.

Di arm kedua, di mana kita hanya menentukan rentang di pattern, kode yang terkait dengan arm tersebut tidak memiliki variabel yang berisi nilai aktual field `id`. Nilai field `id` bisa saja 10, 11, atau 12, tetapi kode yang menyertai pattern tersebut tidak tahu yang mana. Kode pattern tidak bisa memakai nilai dari field `id` karena kita belum menyimpan nilai `id` di variabel.

Di arm terakhir, di mana kita menentukan variabel tanpa rentang, kita memang memiliki nilai yang tersedia untuk dipakai di kode arm dalam variabel bernama `id`. Alasannya adalah kita memakai sintaks shorthand field struct. Tetapi kita belum menerapkan uji apa pun pada nilai di field `id` di arm ini, seperti yang kita lakukan dengan dua arm pertama: Nilai apa pun akan cocok dengan pattern ini.

Memakai `@` memungkinkan kita menguji nilai dan menyimpannya di variabel dalam satu pattern.

## Ringkasan

Pattern milik Rust sangat berguna untuk membedakan berbagai jenis data. Saat digunakan dalam ekspresi `match`, Rust memastikan bahwa pattern kamu mencakup setiap nilai yang mungkin, atau programmu tidak akan compile. Pattern dalam statement `let` dan parameter function membuat konstruksi tersebut lebih berguna, memungkinkan destructuring nilai menjadi bagian-bagian yang lebih kecil dan menetapkan bagian-bagian itu ke variable. Kita bisa membuat pattern sederhana atau kompleks sesuai kebutuhan kita.

Selanjutnya, untuk bab kedua dari terakhir buku ini, kita akan melihat beberapa aspek lanjutan dari berbagai fitur Rust.
