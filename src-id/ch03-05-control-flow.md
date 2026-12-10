## Control Flow

Kemampuan untuk menjalankan sebagian kode tergantung apakah sebuah kondisi bernilai `true` dan kemampuan untuk menjalankan sebagian kode berulang kali selama sebuah kondisi bernilai `true` adalah blok bangunan dasar di sebagian besar bahasa pemrograman. Konstruksi paling umum yang memungkinkan kamu mengontrol alur eksekusi kode Rust adalah ekspresi `if` dan loop.

### Ekspresi `if`

Ekspresi `if` memungkinkan kamu bercabang pada kode tergantung kondisi. Kamu memberikan sebuah kondisi lalu menyatakan, "Jika kondisi ini terpenuhi, jalankan blok kode ini. Jika kondisi tidak terpenuhi, jangan jalankan blok kode ini."

Buat proyek baru bernama _branches_ di direktori _projects_ kamu untuk menjelajahi ekspresi `if`. Di file _src/main.rs_, masukkan kode berikut:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/src/main.rs}}
```

Semua ekspresi `if` dimulai dengan keyword `if`, diikuti sebuah kondisi. Dalam kasus ini, kondisi memeriksa apakah variabel `number` memiliki nilai kurang dari 5. Kita menempatkan blok kode yang akan dieksekusi jika kondisi bernilai `true` tepat setelah kondisi di dalam kurung kurawal. Blok kode yang terkait dengan kondisi dalam ekspresi `if` kadang disebut _arms_, sama seperti arms dalam ekspresi `match` yang kita bahas di bagian [“Comparing the Guess to the Secret Number”][comparing-the-guess-to-the-secret-number]<!-- ignore --> pada Bab 2.

Secara opsional, kita juga bisa menyertakan ekspresi `else`, yang kita pilih di sini, untuk memberikan program blok kode alternatif yang akan dieksekusi jika kondisi bernilai `false`. Jika kamu tidak menyediakan ekspresi `else` dan kondisi bernilai `false`, program akan melewati blok `if` dan lanjut ke bagian kode berikutnya.

Coba jalankan kode ini; kamu seharusnya melihat output berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-26-if-true/output.txt}}
```

Mari kita coba mengubah nilai `number` menjadi nilai yang membuat kondisi bernilai `false` untuk melihat apa yang terjadi:

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/src/main.rs:here}}
```

Jalankan program lagi, dan lihat outputnya:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-27-if-false/output.txt}}
```

Perlu dicatat juga bahwa kondisi dalam kode ini _harus_ bertipe `bool`. Jika kondisi bukan `bool`, kita akan mendapat error. Sebagai contoh, coba jalankan kode berikut:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/src/main.rs}}
```

Kondisi `if` kali ini bernilai `3`, dan Rust melempar error:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-28-if-condition-must-be-bool/output.txt}}
```

Error tersebut menunjukkan bahwa Rust mengharapkan `bool` tetapi mendapat integer. Berbeda dengan bahasa seperti Ruby dan JavaScript, Rust tidak akan otomatis mencoba mengonversi tipe non-Boolean menjadi Boolean. Kamu harus eksplisit dan selalu memberikan `if` dengan Boolean sebagai kondisinya. Jika kita ingin blok kode `if` hanya berjalan ketika sebuah angka tidak sama dengan `0`, misalnya, kita bisa mengubah ekspresi `if` menjadi seperti berikut:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-29-if-not-equal-0/src/main.rs}}
```

Menjalankan kode ini akan mencetak `number was something other than zero`.

#### Menangani Banyak Kondisi dengan `else if`

Kamu bisa menggunakan banyak kondisi dengan menggabungkan `if` dan `else` dalam ekspresi `else if`. Sebagai contoh:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/src/main.rs}}
```

Program ini memiliki empat kemungkinan jalur yang bisa diambil. Setelah menjalankannya, kamu seharusnya melihat output berikut:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-30-else-if/output.txt}}
```

Ketika program ini dieksekusi, ia memeriksa setiap ekspresi `if` secara bergantian dan mengeksekusi body pertama yang kondisinya bernilai `true`. Perhatikan bahwa meskipun 6 habis dibagi 2, kita tidak melihat output `number is divisible by 2`, juga tidak melihat teks `number is not divisible by 4, 3, or 2` dari blok `else`. Itu karena Rust hanya mengeksekusi blok untuk kondisi `true` pertama, dan setelah menemukannya, ia bahkan tidak memeriksa sisanya.

Menggunakan terlalu banyak ekspresi `else if` bisa membuat kode kamu berantakan, jadi jika kamu punya lebih dari satu, kamu mungkin ingin me-refactor kode kamu. Bab 6 menjelaskan konstruksi percabangan Rust yang kuat bernama `match` untuk kasus-kasus seperti ini.

#### Menggunakan `if` dalam Statement `let`

Karena `if` adalah sebuah ekspresi, kita bisa menggunakannya di sisi kanan statement `let` untuk menetapkan hasilnya ke sebuah variabel, seperti pada Listing 3-2.

<Listing number="3-2" file-name="src/main.rs" caption="Menetapkan hasil ekspresi `if` ke sebuah variabel">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-02/src/main.rs}}
```

</Listing>

Variabel `number` akan diikat ke sebuah nilai berdasarkan hasil ekspresi `if`. Jalankan kode ini untuk melihat apa yang terjadi:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-02/output.txt}}
```

Ingat bahwa blok kode mengevaluasi ke ekspresi terakhir di dalamnya, dan angka itu sendiri juga merupakan ekspresi. Dalam kasus ini, nilai dari keseluruhan ekspresi `if` tergantung pada blok kode mana yang dieksekusi. Ini berarti nilai-nilai yang berpotensi menjadi hasil dari setiap arm `if` harus bertipe sama; pada Listing 3-2, hasil dari arm `if` dan arm `else` keduanya adalah integer `i32`. Jika tipenya tidak cocok, seperti pada contoh berikut, kita akan mendapat error:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/src/main.rs}}
```

Ketika kita mencoba mengompilasi kode ini, kita akan mendapat error. Arm `if` dan `else` memiliki tipe nilai yang tidak kompatibel, dan Rust menunjukkan dengan tepat di mana masalahnya dalam program:

```console
{{#include ../listings/ch03-common-programming-concepts/no-listing-31-arms-must-return-same-type/output.txt}}
```

Ekspresi dalam blok `if` mengevaluasi ke integer, dan ekspresi dalam blok `else` mengevaluasi ke string. Ini tidak akan berhasil, karena variabel harus memiliki satu tipe, dan Rust perlu tahu secara pasti pada waktu compile tipe variabel `number`. Mengetahui tipe `number` memungkinkan compiler memverifikasi bahwa tipe tersebut valid di mana pun kita menggunakan `number`. Rust tidak akan bisa melakukan itu jika tipe `number` hanya ditentukan pada runtime; compiler akan lebih kompleks dan akan memberikan lebih sedikit jaminan tentang kode jika harus melacak beberapa tipe hipotetis untuk setiap variabel.

### Pengulangan dengan Loop

Seringkali berguna untuk mengeksekusi blok kode lebih dari sekali. Untuk tugas ini, Rust menyediakan beberapa _loops_, yang akan menjalankan kode di dalam body loop sampai akhir lalu segera mulai lagi dari awal. Untuk bereksperimen dengan loop, mari kita buat proyek baru bernama _loops_.

Rust memiliki tiga jenis loop: `loop`, `while`, dan `for`. Mari kita coba masing-masing.

#### Mengulang Kode dengan `loop`

Keyword `loop` memberitahu Rust untuk mengeksekusi blok kode berulang kali, baik selamanya atau sampai kamu secara eksplisit memberitahunya untuk berhenti.

Sebagai contoh, ubah file _src/main.rs_ di direktori _loops_ kamu menjadi seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-loop/src/main.rs}}
```

Ketika kita menjalankan program ini, kita akan melihat `again!` dicetak berulang kali terus-menerus sampai kita menghentikan program secara manual. Sebagian besar terminal mendukung pintasan keyboard <kbd>ctrl</kbd>-<kbd>C</kbd> untuk menginterupsi program yang terjebak dalam loop terus-menerus. Coba saja:

<!-- manual-regeneration
cd listings/ch03-common-programming-concepts/no-listing-32-loop
cargo run
CTRL-C
-->

```console
$ cargo run
   Compiling loops v0.1.0 (file:///projects/loops)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.08s
     Running `target/debug/loops`
again!
again!
again!
again!
^Cagain!
```

Simbol `^C` mewakili tempat kamu menekan <kbd>ctrl</kbd>-<kbd>C</kbd>.

Kamu mungkin atau mungkin tidak melihat kata `again!` dicetak setelah `^C`, tergantung di mana kode berada dalam loop ketika menerima sinyal interupsi.

Untungnya, Rust juga menyediakan cara untuk keluar dari loop menggunakan kode. Kamu bisa menempatkan keyword `break` di dalam loop untuk memberitahu program kapan harus berhenti mengeksekusi loop. Ingat bahwa kita melakukan ini dalam permainan tebak angka di bagian [“Quitting After a Correct Guess”][quitting-after-a-correct-guess]<!-- ignore --> pada Bab 2 untuk keluar dari program ketika pengguna memenangkan permainan dengan menebak angka yang benar.

Kita juga menggunakan `continue` dalam permainan tebak angka, yang dalam sebuah loop memberitahu program untuk melewati sisa kode dalam iterasi loop ini dan lanjut ke iterasi berikutnya.

#### Mengembalikan Nilai dari Loop

Salah satu kegunaan `loop` adalah untuk mencoba ulang operasi yang kamu tahu mungkin gagal, seperti memeriksa apakah sebuah thread telah menyelesaikan tugasnya. Kamu mungkin juga perlu meneruskan hasil operasi tersebut keluar dari loop ke sisa kode kamu. Untuk melakukan ini, kamu bisa menambahkan nilai yang ingin kamu kembalikan setelah ekspresi `break` yang kamu gunakan untuk menghentikan loop; nilai tersebut akan dikembalikan keluar dari loop sehingga kamu bisa menggunakannya, seperti yang ditunjukkan di sini:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-33-return-value-from-loop/src/main.rs}}
```

Sebelum loop, kita mendeklarasikan variabel bernama `counter` dan menginisialisasinya ke `0`. Kemudian, kita mendeklarasikan variabel bernama `result` untuk menampung nilai yang dikembalikan dari loop. Pada setiap iterasi loop, kita menambahkan `1` ke variabel `counter`, lalu memeriksa apakah `counter` sama dengan `10`. Ketika sama, kita menggunakan keyword `break` dengan nilai `counter * 2`. Setelah loop, kita menggunakan titik koma untuk mengakhiri statement yang menetapkan nilai ke `result`. Akhirnya, kita mencetak nilai dalam `result`, yang dalam kasus ini adalah `20`.

Kamu juga bisa `return` dari dalam loop. Meskipun `break` hanya keluar dari loop saat ini, `return` selalu keluar dari function saat ini.

<!-- Old headings. Do not remove or links may break. -->
<a id="loop-labels-to-disambiguate-between-multiple-loops"></a>

#### Menghilangkan Ambiguitas dengan Label Loop

Jika kamu memiliki loop di dalam loop, `break` dan `continue` berlaku untuk loop paling dalam pada titik tersebut. Kamu bisa secara opsional menentukan _loop label_ pada sebuah loop yang kemudian bisa kamu gunakan dengan `break` atau `continue` untuk menentukan bahwa keyword tersebut berlaku untuk loop yang diberi label alih-alih loop paling dalam. Label loop harus dimulai dengan tanda kutip tunggal. Berikut contoh dengan dua loop bersarang:

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/src/main.rs}}
```

Loop luar memiliki label `'counting_up`, dan akan menghitung naik dari 0 sampai 2. Loop dalam tanpa label menghitung mundur dari 10 sampai 9. `break` pertama yang tidak menentukan label hanya akan keluar dari loop dalam. Statement `break 'counting_up;` akan keluar dari loop luar. Kode ini mencetak:

```console
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-32-5-loop-labels/output.txt}}
```

<!-- Old headings. Do not remove or links may break. -->
<a id="conditional-loops-with-while"></a>

#### Merampingkan Loop Kondisional dengan while

Sebuah program seringkali perlu mengevaluasi kondisi di dalam loop. Selama kondisi bernilai `true`, loop berjalan. Ketika kondisi tidak lagi `true`, program memanggil `break`, menghentikan loop. Sangat mungkin untuk mengimplementasikan perilaku seperti ini menggunakan kombinasi `loop`, `if`, `else`, dan `break`; kamu bisa mencobanya sekarang dalam sebuah program, jika kamu mau. Namun, pola ini sangat umum sehingga Rust memiliki konstruksi bahasa bawaan untuknya, yang disebut loop `while`. Pada Listing 3-3, kita menggunakan `while` untuk mengulang program tiga kali, menghitung mundur setiap kali, lalu, setelah loop, mencetak pesan dan keluar.

<Listing number="3-3" file-name="src/main.rs" caption="Menggunakan loop `while` untuk menjalankan kode selama kondisi bernilai `true`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-03/src/main.rs}}
```

</Listing>

Konstruksi ini menghilangkan banyak nesting yang akan diperlukan jika kamu menggunakan `loop`, `if`, `else`, dan `break`, dan lebih jelas. Selama kondisi bernilai `true`, kode berjalan; jika tidak, ia keluar dari loop.

#### Mengulang Melalui Koleksi dengan `for`

Kamu bisa memilih untuk menggunakan konstruksi `while` untuk mengulang elemen-elemen sebuah koleksi, seperti array. Sebagai contoh, loop pada Listing 3-4 mencetak setiap elemen dalam array `a`.

<Listing number="3-4" file-name="src/main.rs" caption="Mengulang setiap elemen koleksi menggunakan loop `while`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-04/src/main.rs}}
```

</Listing>

Di sini, kode menghitung naik melalui elemen-elemen dalam array. Ia mulai dari indeks `0` lalu berulang sampai mencapai indeks terakhir dalam array (yaitu, ketika `index < 5` tidak lagi `true`). Menjalankan kode ini akan mencetak setiap elemen dalam array:

```console
{{#include ../listings/ch03-common-programming-concepts/listing-03-04/output.txt}}
```

Kelima nilai array muncul di terminal, seperti yang diharapkan. Meskipun `index` akan mencapai nilai `5` pada suatu titik, loop berhenti mengeksekusi sebelum mencoba mengambil nilai keenam dari array.

Namun, pendekatan ini rawan error; kita bisa menyebabkan program panic jika nilai indeks atau kondisi uji tidak benar. Sebagai contoh, jika kamu mengubah definisi array `a` menjadi memiliki empat elemen tetapi lupa memperbarui kondisi menjadi `while index < 4`, kode akan panic. Ini juga lambat, karena compiler menambahkan kode runtime untuk melakukan pemeriksaan kondisional apakah indeks berada dalam batas array pada setiap iterasi loop.

Sebagai alternatif yang lebih ringkas, kamu bisa menggunakan loop `for` dan mengeksekusi sebagian kode untuk setiap item dalam sebuah koleksi. Loop `for` terlihat seperti kode pada Listing 3-5.

<Listing number="3-5" file-name="src/main.rs" caption="Mengulang setiap elemen koleksi menggunakan loop `for`">

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/listing-03-05/src/main.rs}}
```

</Listing>

Ketika kita menjalankan kode ini, kita akan melihat output yang sama seperti pada Listing 3-4. Yang lebih penting, kita sekarang telah meningkatkan keamanan kode dan menghilangkan kemungkinan bug yang mungkin timbul dari melampaui akhir array atau tidak cukup jauh dan melewatkan beberapa item. Kode mesin yang dihasilkan dari loop `for` juga bisa lebih efisien karena indeks tidak perlu dibandingkan dengan panjang array pada setiap iterasi.

Menggunakan loop `for`, kamu tidak perlu mengingat untuk mengubah kode lain jika kamu mengubah jumlah nilai dalam array, seperti yang harus kamu lakukan dengan metode yang digunakan pada Listing 3-4.

Keamanan dan keringkasan loop `for` menjadikannya konstruksi loop yang paling umum digunakan di Rust. Bahkan dalam situasi di mana kamu ingin menjalankan sebagian kode sejumlah tertentu, seperti pada contoh hitung mundur yang menggunakan loop `while` pada Listing 3-3, sebagian besar Rustacean akan menggunakan loop `for`. Cara melakukannya adalah dengan menggunakan `Range`, yang disediakan oleh standard library, yang menghasilkan semua angka secara berurutan mulai dari satu angka dan berakhir sebelum angka lain.

Berikut tampilan hitung mundur menggunakan loop `for` dan method lain yang belum kita bahas, `rev`, untuk membalik range:

<span class="filename">Filename: src/main.rs</span>

```rust
{{#rustdoc_include ../listings/ch03-common-programming-concepts/no-listing-34-for-range/src/main.rs}}
```

Kode ini sedikit lebih bagus, bukan?

## Ringkasan

Kamu berhasil! Ini adalah bab yang cukup besar: Kamu belajar tentang variabel, tipe data scalar dan compound, function, komentar, ekspresi `if`, dan loop! Untuk berlatih dengan konsep-konsep yang dibahas dalam bab ini, coba bangun program untuk melakukan hal berikut:

- Mengonversi suhu antara Fahrenheit dan Celsius.
- Menghasilkan bilangan Fibonacci ke-*n*.
- Mencetak lirik lagu Natal "The Twelve Days of Christmas," memanfaatkan pengulangan dalam lagu tersebut.

Ketika kamu siap untuk melanjutkan, kita akan membahas sebuah konsep di Rust yang _tidak_ umum ada di bahasa pemrograman lain: ownership.

[comparing-the-guess-to-the-secret-number]: ch02-00-guessing-game-tutorial.html#comparing-the-guess-to-the-secret-number
[quitting-after-a-correct-guess]: ch02-00-guessing-game-tutorial.html#quitting-after-a-correct-guess
