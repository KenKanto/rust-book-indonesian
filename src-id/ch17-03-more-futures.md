<!-- Old headings. Do not remove or links may break. -->

<a id="yielding"></a>

### Menyerahkan Kontrol ke Runtime

Ingat dari bagian [“Program Async Pertama Kita”][async-program]<!-- ignore -->
bahwa di setiap await point, Rust memberi runtime kesempatan untuk menjeda
task dan beralih ke task lain jika future yang sedang di-await belum siap.
Kebalikannya juga berlaku: Rust _hanya_ menjeda async block dan mengembalikan
kontrol ke runtime di await point. Segala sesuatu di antara await point bersifat
sinkron.

Artinya, jika kamu melakukan banyak pekerjaan dalam sebuah async block tanpa
await point, future tersebut akan menghalangi future lain untuk membuat
kemajuan. Kamu mungkin kadang mendengar ini disebut sebagai satu future
_membuat kelaparan_ (starving) future lain. Dalam beberapa kasus, itu mungkin
bukan masalah besar. Namun, jika kamu melakukan semacam setup yang mahal atau
pekerjaan yang berjalan lama, atau jika kamu punya future yang akan terus
melakukan tugas tertentu tanpa henti, kamu perlu memikirkan kapan dan di mana
menyerahkan kontrol kembali ke runtime.

Mari kita simulasikan operasi yang berjalan lama untuk mengilustrasikan masalah
starvation ini, lalu jelajahi cara mengatasinya. Listing 17-14 memperkenalkan
fungsi `slow`.

<Listing number="17-14" caption="Menggunakan `thread::sleep` untuk mensimulasikan operasi yang lambat" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-14/src/main.rs:slow}}
```

</Listing>

Kode ini menggunakan `std::thread::sleep` alih-alih `trpl::sleep` sehingga
memanggil `slow` akan memblokir thread saat ini selama beberapa milidetik. Kita
bisa menggunakan `slow` untuk mewakili operasi dunia nyata yang berjalan lama
sekaligus memblokir.

Di Listing 17-15, kita menggunakan `slow` untuk meniru melakukan pekerjaan
terikat CPU (CPU-bound) semacam ini dalam sepasang future.

<Listing number="17-15" caption="Memanggil fungsi `slow` untuk mensimulasikan operasi yang lambat" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-15/src/main.rs:slow-futures}}
```

</Listing>

Setiap future menyerahkan kontrol kembali ke runtime hanya _setelah_ menjalankan
banyak operasi lambat. Jika kamu menjalankan kode ini, kamu akan melihat output
berikut:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-15/
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'a' ran for 10ms
'a' ran for 20ms
'b' started.
'b' ran for 75ms
'b' ran for 10ms
'b' ran for 15ms
'b' ran for 350ms
'a' finished.
```

Seperti pada Listing 17-5 di mana kita menggunakan `trpl::select` untuk
membalapkan future yang mengambil dua URL, `select` tetap selesai begitu `a`
selesai. Namun, tidak ada interleaving antara pemanggilan `slow` di kedua
future tersebut. Future `a` melakukan semua pekerjaannya sampai pemanggilan
`trpl::sleep` di-await, lalu future `b` melakukan semua pekerjaannya sampai
pemanggilan `trpl::sleep` miliknya sendiri di-await, dan akhirnya future `a`
selesai. Untuk memungkinkan kedua future membuat kemajuan di antara tugas-tugas
lambatnya, kita perlu await point agar bisa menyerahkan kontrol kembali ke
runtime. Itu berarti kita perlu sesuatu yang bisa kita await!

Kita sudah bisa melihat penyerahan semacam ini terjadi di Listing 17-15: jika
kita menghapus `trpl::sleep` di akhir future `a`, future itu akan selesai tanpa
future `b` berjalan _sama sekali_. Mari kita coba menggunakan fungsi
`trpl::sleep` sebagai titik awal untuk membiarkan operasi bergantian membuat
kemajuan, seperti yang ditunjukkan di Listing 17-16.

<Listing number="17-16" caption="Menggunakan `trpl::sleep` untuk membiarkan operasi bergantian membuat kemajuan" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-16/src/main.rs:here}}
```

</Listing>

Kita telah menambahkan pemanggilan `trpl::sleep` dengan await point di antara
setiap pemanggilan `slow`. Sekarang pekerjaan kedua future tersebut
terinterleaving:

<!-- manual-regeneration
cd listings/ch17-async-await/listing-17-16
cargo run
copy just the output
-->

```text
'a' started.
'a' ran for 30ms
'b' started.
'b' ran for 75ms
'a' ran for 10ms
'b' ran for 10ms
'a' ran for 20ms
'b' ran for 15ms
'a' finished.
```

Future `a` masih berjalan sebentar sebelum menyerahkan kontrol ke `b`, karena
ia memanggil `slow` sebelum pernah memanggil `trpl::sleep`, tetapi setelah itu
kedua future bergantian setiap kali salah satunya mencapai await point. Dalam
kasus ini, kita melakukannya setelah setiap pemanggilan `slow`, tetapi kita
bisa memecah pekerjaannya dengan cara apa pun yang paling masuk akal bagi kita.

Namun, kita sebenarnya tidak ingin _tidur_ di sini: kita ingin membuat kemajuan
secepat mungkin. Kita hanya perlu menyerahkan kontrol kembali ke runtime. Kita
bisa melakukannya secara langsung, menggunakan fungsi `trpl::yield_now`. Di
Listing 17-17, kita mengganti semua pemanggilan `trpl::sleep` tersebut dengan
`trpl::yield_now`.

<Listing number="17-17" caption="Menggunakan `yield_now` untuk membiarkan operasi bergantian membuat kemajuan" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-17/src/main.rs:yields}}
```

</Listing>

Kode ini lebih jelas tentang maksud sebenarnya dan bisa jauh lebih cepat
daripada menggunakan `sleep`, karena timer seperti yang digunakan oleh `sleep`
sering kali memiliki batasan seberapa granular mereka bisa. Versi `sleep` yang
kita gunakan, misalnya, akan selalu tidur setidaknya satu milidetik, bahkan
jika kita memberinya `Duration` satu nanodetik. Sekali lagi, komputer modern itu
_cepat_: mereka bisa melakukan banyak hal dalam satu milidetik!

Ini berarti async bisa berguna bahkan untuk task yang terikat komputasi,
tergantung pada apa lagi yang dilakukan programmu, karena ia menyediakan alat
yang berguna untuk menyusun hubungan antara berbagai bagian program (tetapi
dengan biaya overhead dari async state machine). Ini adalah bentuk
_cooperative multitasking_, di mana setiap future memiliki kuasa untuk
menentukan kapan ia menyerahkan kontrol melalui await point. Setiap future
karena itu juga memiliki tanggung jawab untuk menghindari pemblokiran terlalu
lama. Di beberapa sistem operasi embedded berbasis Rust, ini adalah _satu-satunya_
jenis multitasking!

Dalam kode dunia nyata, tentu saja kamu biasanya tidak akan bergantian
pemanggilan fungsi dengan await point di setiap baris. Meskipun menyerahkan
kontrol dengan cara ini relatif murah, itu tidak gratis. Dalam banyak kasus,
mencoba memecah task yang terikat komputasi bisa membuatnya jauh lebih lambat,
jadi kadang lebih baik untuk performa _keseluruhan_ membiarkan operasi memblokir
sebentar. Selalu ukur untuk melihat apa bottleneck performa sebenarnya dari
kodemu. Namun, dinamika yang mendasarinya penting untuk diingat, jika kamu
_melihat_ banyak pekerjaan terjadi secara serial yang kamu harapkan terjadi
secara bersamaan!

### Membangun Abstraksi Async Kita Sendiri

Kita juga bisa menyusun future bersama-sama untuk membuat pola baru. Misalnya,
kita bisa membangun fungsi `timeout` dengan building block async yang sudah kita
miliki. Setelah selesai, hasilnya akan menjadi building block lain yang bisa
kita gunakan untuk membuat lebih banyak lagi abstraksi async.

Listing 17-18 menunjukkan bagaimana kita mengharapkan `timeout` ini bekerja
dengan future yang lambat.

<Listing number="17-18" caption="Menggunakan `timeout` yang kita bayangkan untuk menjalankan operasi lambat dengan batas waktu" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-18/src/main.rs:here}}
```

</Listing>

Mari kita implementasikan ini! Untuk memulai, mari kita pikirkan tentang API
untuk `timeout`:

- Ia harus berupa fungsi async itu sendiri agar kita bisa meng-await-nya.
- Parameter pertamanya harus berupa future yang akan dijalankan. Kita bisa
  membuatnya generic agar bisa bekerja dengan future apa pun.
- Parameter keduanya adalah waktu maksimum untuk menunggu. Jika kita menggunakan
  `Duration`, itu akan memudahkan untuk meneruskannya ke `trpl::sleep`.
- Ia harus mengembalikan `Result`. Jika future selesai dengan sukses, `Result`
  akan berupa `Ok` dengan nilai yang dihasilkan oleh future tersebut. Jika
  timeout habis lebih dulu, `Result` akan berupa `Err` dengan durasi yang
  ditunggu oleh timeout.

Listing 17-19 menunjukkan deklarasi ini.

<!-- This is not tested because it intentionally does not compile. -->

<Listing number="17-19" caption="Mendefinisikan signature dari `timeout`" file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch17-async-await/listing-17-19/src/main.rs:declaration}}
```

</Listing>

Itu memenuhi tujuan kita untuk tipe-tipenya. Sekarang mari kita pikirkan
_perilaku_ yang kita butuhkan: kita ingin membalapkan future yang diteruskan
dengan durasi. Kita bisa menggunakan `trpl::sleep` untuk membuat future timer
dari durasi tersebut, dan menggunakan `trpl::select` untuk menjalankan timer itu
dengan future yang diteruskan pemanggil.

Di Listing 17-20, kita mengimplementasikan `timeout` dengan melakukan match pada
hasil dari meng-await `trpl::select`.

<Listing number="17-20" caption="Mendefinisikan `timeout` dengan `select` dan `sleep`" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-20/src/main.rs:implementation}}
```

</Listing>

Implementasi `trpl::select` tidak adil: ia selalu melakukan poll argumen sesuai
urutan yang diteruskan (implementasi `select` lain akan memilih secara acak
argumen mana yang di-poll lebih dulu). Jadi, kita meneruskan `future_to_try` ke
`select` lebih dulu agar ia mendapat kesempatan untuk selesai bahkan jika
`max_time` adalah durasi yang sangat singkat. Jika `future_to_try` selesai lebih
dulu, `select` akan mengembalikan `Left` dengan output dari `future_to_try`.
Jika `timer` selesai lebih dulu, `select` akan mengembalikan `Right` dengan
output timer berupa `()`.

Jika `future_to_try` berhasil dan kita mendapat `Left(output)`, kita
mengembalikan `Ok(output)`. Jika timer sleep habis sebagai gantinya dan kita
mendapat `Right(())`, kita mengabaikan `()` dengan `_` dan mengembalikan
`Err(max_time)` sebagai gantinya.

Dengan itu, kita memiliki `timeout` yang berfungsi, dibangun dari dua helper
async lainnya. Jika kita menjalankan kode kita, ia akan mencetak mode kegagalan
setelah timeout:

```text
Failed after 2 seconds
```

Karena future bisa disusun dengan future lain, kamu bisa membangun alat yang
benar-benar kuat menggunakan building block async yang lebih kecil. Misalnya,
kamu bisa menggunakan pendekatan yang sama untuk menggabungkan timeout dengan
retry, dan pada gilirannya menggunakannya dengan operasi seperti pemanggilan
jaringan (seperti yang ada di Listing 17-5).

Dalam praktiknya, kamu biasanya akan bekerja langsung dengan `async` dan
`await`, dan secara sekunder dengan fungsi seperti `select` dan macro seperti
macro `join!` untuk mengontrol bagaimana future paling luar dieksekusi.

Kita sekarang telah melihat sejumlah cara untuk bekerja dengan beberapa future
pada saat yang sama. Selanjutnya, kita akan melihat bagaimana kita bisa bekerja
dengan beberapa future dalam sebuah urutan seiring waktu dengan _streams_.

[async-program]: ch17-01-futures-and-syntax.html#our-first-async-program
