<!-- Old headings. Do not remove or links may break. -->

<a id="concurrency-with-async"></a>

## Menerapkan Konkurensi dengan Async

Di bagian ini, kita akan menerapkan async pada beberapa tantangan konkurensi yang sama yang kita hadapi dengan thread di Bab 16. Karena kita sudah membahas banyak ide kunci di sana, di bagian ini kita akan fokus pada apa yang berbeda antara thread dan future.

Dalam banyak kasus, API untuk bekerja dengan konkurensi menggunakan async sangat mirip dengan yang digunakan untuk thread. Dalam kasus lain, hasilnya bisa cukup berbeda. Bahkan ketika API _terlihat_ mirip antara thread dan async, mereka sering memiliki perilaku yang berbeda—dan hampir selalu memiliki karakteristik performa yang berbeda.

<!-- Old headings. Do not remove or links may break. -->

<a id="counting"></a>

### Membuat Task Baru dengan `spawn_task`

Operasi pertama yang kita bahas di bagian [“Creating a New Thread with `spawn`”][thread-spawn]<!-- ignore --> di Bab 16 adalah menghitung naik pada dua thread terpisah. Mari kita lakukan hal yang sama menggunakan async. Crate `trpl` menyediakan fungsi `spawn_task` yang terlihat sangat mirip dengan API `thread::spawn`, dan fungsi `sleep` yang merupakan versi async dari API `thread::sleep`. Kita bisa menggunakan keduanya bersama-sama untuk mengimplementasikan contoh penghitungan, seperti yang ditunjukkan pada Listing 17-6.

<Listing number="17-6" caption="Creating a new task to print one thing while the main task prints something else" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-06/src/main.rs:all}}
```

</Listing>

Sebagai titik awal, kita menyiapkan fungsi `main` dengan `trpl::block_on` agar fungsi tingkat atas kita bisa async.

> Catatan: Mulai titik ini di bab ini, setiap contoh akan menyertakan kode pembungkus yang persis sama dengan `trpl::block_on` di `main`, jadi kita akan sering melewatinya seperti yang kita lakukan dengan `main`. Ingat untuk menyertakannya dalam kodemu!

Kemudian kita menulis dua loop di dalam blok tersebut, masing-masing berisi pemanggilan `trpl::sleep`, yang menunggu setengah detik (500 milidetik) sebelum mengirim pesan berikutnya. Kita menempatkan satu loop di body `trpl::spawn_task` dan yang lainnya di loop `for` tingkat atas. Kita juga menambahkan `await` setelah pemanggilan `sleep`.

Kode ini berperilaku mirip dengan implementasi berbasis thread—termasuk fakta bahwa kamu mungkin melihat pesan muncul dalam urutan yang berbeda di terminalmu saat menjalankannya:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
```

Versi ini berhenti begitu loop `for` di body blok async utama selesai, karena task yang di-spawn oleh `spawn_task` dimatikan saat fungsi `main` berakhir. Jika kamu ingin task tersebut berjalan sampai selesai, kamu perlu menggunakan join handle untuk menunggu task pertama selesai. Dengan thread, kita menggunakan method `join` untuk “memblokir” sampai thread selesai berjalan. Di Listing 17-7, kita bisa menggunakan `await` untuk melakukan hal yang sama, karena handle task itu sendiri adalah sebuah future. Tipe `Output`-nya adalah `Result`, jadi kita juga perlu meng-unwrap-nya setelah meng-await-nya.

<Listing number="17-7" caption="Using `await` with a join handle to run a task to completion" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-07/src/main.rs:handle}}
```

</Listing>

Versi yang diperbarui ini berjalan sampai _kedua_ loop selesai:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the second task!
hi number 1 from the first task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Sejauh ini, tampaknya async dan thread memberi kita hasil yang serupa, hanya dengan sintaks yang berbeda: menggunakan `await` alih-alih memanggil `join` pada join handle, dan meng-await pemanggilan `sleep`.

Perbedaan yang lebih besar adalah kita tidak perlu men-spawn thread sistem operasi lain untuk melakukan ini. Bahkan, kita tidak perlu men-spawn task di sini. Karena blok async dikompilasi menjadi future anonim, kita bisa menempatkan setiap loop dalam blok async dan membiarkan runtime menjalankan keduanya sampai selesai menggunakan fungsi `trpl::join`.

Di bagian [“Waiting for All Threads to Finish”][join-handles]<!-- ignore --> di Bab 16, kita menunjukkan cara menggunakan method `join` pada tipe `JoinHandle` yang dikembalikan saat kamu memanggil `std::thread::spawn`. Fungsi `trpl::join` serupa, tetapi untuk future. Ketika kamu memberinya dua future, ia menghasilkan satu future baru yang output-nya adalah tuple berisi output dari masing-masing future yang kamu berikan setelah keduanya _selesai_. Jadi, di Listing 17-8, kita menggunakan `trpl::join` untuk menunggu `fut1` dan `fut2` selesai. Kita _tidak_ meng-await `fut1` dan `fut2`, melainkan future baru yang dihasilkan oleh `trpl::join`. Kita mengabaikan output-nya, karena itu hanya tuple berisi dua nilai unit.

<Listing number="17-8" caption="Using `trpl::join` to await two anonymous futures" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-08/src/main.rs:join}}
```

</Listing>

Ketika kita menjalankannya, kita melihat kedua future berjalan sampai selesai:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
hi number 1 from the first task!
hi number 1 from the second task!
hi number 2 from the first task!
hi number 2 from the second task!
hi number 3 from the first task!
hi number 3 from the second task!
hi number 4 from the first task!
hi number 4 from the second task!
hi number 5 from the first task!
hi number 6 from the first task!
hi number 7 from the first task!
hi number 8 from the first task!
hi number 9 from the first task!
```

Sekarang, kamu akan melihat urutan yang persis sama setiap kali, yang sangat berbeda dari apa yang kita lihat dengan thread dan dengan `trpl::spawn_task` di Listing 17-7. Itu karena fungsi `trpl::join` bersifat _fair_, artinya ia memeriksa setiap future dengan frekuensi yang sama, bergantian di antara keduanya, dan tidak pernah membiarkan satu future berlari mendahului jika yang lain sudah siap. Dengan thread, sistem operasi yang memutuskan thread mana yang diperiksa dan berapa lama dibiarkan berjalan. Dengan async Rust, runtime yang memutuskan task mana yang diperiksa. (Dalam praktiknya, detailnya menjadi rumit karena runtime async mungkin menggunakan thread sistem operasi di balik layar sebagai bagian dari cara ia mengelola konkurensi, jadi menjamin keadilan bisa lebih banyak kerja bagi runtime—tapi itu tetap mungkin!) Runtime tidak harus menjamin keadilan untuk operasi tertentu, dan mereka sering menawarkan API yang berbeda untuk membiarkanmu memilih apakah kamu ingin keadilan atau tidak.

Coba beberapa variasi dalam meng-await future ini dan lihat apa yang mereka lakukan:

- Hapus blok async di sekitar salah satu atau kedua loop.
- Await setiap blok async segera setelah mendefinisikannya.
- Bungkus hanya loop pertama dalam blok async, dan await future yang dihasilkan setelah body loop kedua.

Untuk tantangan tambahan, lihat apakah kamu bisa menebak apa output-nya di setiap kasus _sebelum_ menjalankan kode!

<!-- Old headings. Do not remove or links may break. -->

<a id="message-passing"></a>
<a id="counting-up-on-two-tasks-using-message-passing"></a>

### Mengirim Data Antara Dua Task Menggunakan Message Passing

Berbagi data antara future juga akan terasa familiar: kita akan menggunakan message passing lagi, tetapi kali ini dengan versi async dari tipe dan fungsi tersebut. Kita akan mengambil jalur yang sedikit berbeda dari yang kita lakukan di bagian [“Transfer Data Between Threads with Message Passing”][message-passing-threads]<!-- ignore --> di Bab 16 untuk mengilustrasikan beberapa perbedaan kunci antara konkurensi berbasis thread dan berbasis future. Di Listing 17-9, kita akan mulai dengan hanya satu blok async—_tidak_ men-spawn task terpisah seperti kita men-spawn thread terpisah.

<Listing number="17-9" caption="Creating an async channel and assigning the two halves to `tx` and `rx`" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-09/src/main.rs:channel}}
```

</Listing>

Di sini, kita menggunakan `trpl::channel`, versi async dari API channel multiple-producer, single-consumer yang kita gunakan dengan thread di Bab 16. Versi async dari API ini hanya sedikit berbeda dari versi berbasis thread: ia menggunakan receiver `rx` yang mutable alih-alih immutable, dan method `recv`-nya menghasilkan future yang perlu kita await alih-alih menghasilkan nilai secara langsung. Sekarang kita bisa mengirim pesan dari sender ke receiver. Perhatikan bahwa kita tidak perlu men-spawn thread terpisah atau bahkan task; kita hanya perlu meng-await pemanggilan `rx.recv`.

Method sinkron `Receiver::recv` di `std::mpsc::channel` memblokir sampai ia menerima pesan. Method `trpl::Receiver::recv` tidak demikian, karena ia async. Alih-alih memblokir, ia mengembalikan kontrol ke runtime sampai pesan diterima atau sisi pengirim channel ditutup. Sebaliknya, kita tidak meng-await pemanggilan `send`, karena ia tidak memblokir. Ia tidak perlu, karena channel yang kita kirimi pesan bersifat unbounded.

> Catatan: Karena semua kode async ini berjalan dalam blok async di pemanggilan `trpl::block_on`, semua yang ada di dalamnya bisa menghindari pemblokiran. Namun, kode di _luar_ blok tersebut akan memblokir sampai fungsi `block_on` kembali. Itulah inti dari fungsi `trpl::block_on`: ia membiarkanmu _memilih_ di mana memblokir pada sekumpulan kode async, dan dengan demikian di mana bertransisi antara kode sinkron dan async.

Perhatikan dua hal tentang contoh ini. Pertama, pesan akan tiba segera. Kedua, meskipun kita menggunakan future di sini, belum ada konkurensi. Semua yang ada di listing terjadi secara berurutan, sama seperti jika tidak ada future yang terlibat.

Mari kita atasi bagian pertama dengan mengirim serangkaian pesan dan tidur di antaranya, seperti yang ditunjukkan pada Listing 17-10.

<!-- We cannot test this one because it never stops! -->

<Listing number="17-10" caption="Sending and receiving multiple messages over the async channel and sleeping with an `await` between each message" file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-10/src/main.rs:many-messages}}
```

</Listing>

Selain mengirim pesan, kita perlu menerimanya. Dalam kasus ini, karena kita tahu berapa banyak pesan yang akan datang, kita bisa melakukannya secara manual dengan memanggil `rx.recv().await` empat kali. Namun di dunia nyata, kita umumnya akan menunggu sejumlah pesan yang _tidak diketahui_, jadi kita perlu terus menunggu sampai kita menentukan bahwa tidak ada lagi pesan.

Di Listing 16-10, kita menggunakan loop `for` untuk memproses semua item yang diterima dari channel sinkron. Namun, Rust belum memiliki cara untuk menggunakan loop `for` dengan rangkaian item yang _dihasilkan secara asinkron_, jadi kita perlu menggunakan loop yang belum pernah kita lihat sebelumnya: loop kondisional `while let`. Ini adalah versi loop dari konstruksi `if let` yang kita lihat di bagian [“Concise Control Flow with `if let` and `let...else`”][if-let]<!-- ignore --> di Bab 6. Loop akan terus berjalan selama pola yang ditentukannya terus cocok dengan nilainya.

Pemanggilan `rx.recv` menghasilkan future, yang kita await. Runtime akan menjeda future sampai ia siap. Setelah pesan tiba, future akan resolve menjadi `Some(message)` sebanyak berapa kali pesan tiba. Ketika channel ditutup, terlepas dari apakah _ada_ pesan yang tiba, future akan resolve menjadi `None` untuk menunjukkan bahwa tidak ada lagi nilai dan dengan demikian kita harus berhenti polling—yaitu, berhenti meng-await.

Loop `while let` menyatukan semua ini. Jika hasil dari pemanggilan `rx.recv().await` adalah `Some(message)`, kita mendapatkan akses ke pesan tersebut dan kita bisa menggunakannya di body loop, sama seperti yang bisa kita lakukan dengan `if let`. Jika hasilnya adalah `None`, loop berakhir. Setiap kali loop selesai, ia mencapai titik await lagi, jadi runtime menjedanya lagi sampai pesan lain tiba.

Kode sekarang berhasil mengirim dan menerima semua pesan. Sayangnya, masih ada beberapa masalah. Pertama, pesan tidak tiba dengan interval setengah detik. Mereka tiba sekaligus, 2 detik (2.000 milidetik) setelah kita memulai program. Kedua, program ini juga tidak pernah keluar! Sebaliknya, ia menunggu selamanya untuk pesan baru. Kamu perlu mematikannya menggunakan <kbd>ctrl</kbd>-<kbd>C</kbd>.

#### Kode di Dalam Satu Blok Async Dieksekusi Secara Linear

Mari kita mulai dengan memeriksa mengapa pesan datang sekaligus setelah penundaan penuh, alih-alih datang dengan jeda di antara masing-masing pesan. Dalam blok async tertentu, urutan kemunculan keyword `await` dalam kode juga merupakan urutan eksekusinya saat program berjalan.

Hanya ada satu blok async di Listing 17-10, jadi semua yang ada di dalamnya berjalan secara linear. Masih belum ada konkurensi. Semua pemanggilan `tx.send` terjadi, diselingi dengan semua pemanggilan `trpl::sleep` dan titik await terkaitnya. Baru setelah itu loop `while let` bisa melewati titik `await` mana pun pada pemanggilan `recv`.

Untuk mendapatkan perilaku yang kita inginkan, di mana jeda tidur terjadi di antara setiap pesan, kita perlu menempatkan operasi `tx` dan `rx` dalam blok async mereka sendiri, seperti yang ditunjukkan pada Listing 17-11. Kemudian runtime dapat mengeksekusi masing-masing secara terpisah menggunakan `trpl::join`, sama seperti di Listing 17-8. Sekali lagi, kita meng-await hasil dari pemanggilan `trpl::join`, bukan future individualnya. Jika kita meng-await future individual secara berurutan, kita hanya akan kembali ke alur sekuensial—persis yang kita coba _hindari_.

<!-- We cannot test this one because it never stops! -->

<Listing number="17-11" caption="Separating `send` and `recv` into their own `async` blocks and awaiting the futures for those blocks" file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch17-async-await/listing-17-11/src/main.rs:futures}}
```

</Listing>

Dengan kode yang diperbarui di Listing 17-11, pesan dicetak dengan interval 500 milidetik, bukan sekaligus setelah 2 detik.

#### Memindahkan Ownership ke Dalam Blok Async

Namun, program masih tidak pernah keluar, karena cara loop `while let` berinteraksi dengan `trpl::join`:

- Future yang dikembalikan dari `trpl::join` hanya selesai setelah _kedua_ future yang diberikan kepadanya selesai.
- Future `tx_fut` selesai setelah ia selesai tidur setelah mengirim pesan terakhir di `vals`.
- Future `rx_fut` tidak akan selesai sampai loop `while let` berakhir.
- Loop `while let` tidak akan berakhir sampai meng-await `rx.recv` menghasilkan `None`.
- Meng-await `rx.recv` akan mengembalikan `None` hanya setelah ujung lain channel ditutup.
- Channel akan ditutup hanya jika kita memanggil `rx.close` atau ketika sisi pengirim, `tx`, di-drop.
- Kita tidak memanggil `rx.close` di mana pun, dan `tx` tidak akan di-drop sampai blok async terluar yang diberikan ke `trpl::block_on` berakhir.
- Blok tersebut tidak bisa berakhir karena ia terblokir menunggu `trpl::join` selesai, yang membawa kita kembali ke awal daftar ini.

Saat ini, blok async tempat kita mengirim pesan hanya _meminjam_ `tx` karena mengirim pesan tidak memerlukan ownership, tetapi jika kita bisa _memindahkan_ `tx` ke blok async tersebut, ia akan di-drop setelah blok itu berakhir. Di bagian [“Capturing References or Moving Ownership”][capture-or-move]<!-- ignore --> di Bab 13, kamu belajar cara menggunakan keyword `move` dengan closure, dan, seperti yang dibahas di bagian [“Using `move` Closures with Threads”][move-threads]<!-- ignore --> di Bab 16, kita sering perlu memindahkan data ke closure saat bekerja dengan thread. Dinamika dasar yang sama berlaku untuk blok async, jadi keyword `move` bekerja dengan blok async sama seperti dengan closure.

Di Listing 17-12, kita mengubah blok yang digunakan untuk mengirim pesan dari `async` menjadi `async move`.

<Listing number="17-12" caption="A revision of the code from Listing 17-11 that correctly shuts down when complete" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-12/src/main.rs:with-move}}
```

</Listing>

Ketika kita menjalankan _versi_ kode ini, ia berhenti dengan rapi setelah pesan terakhir dikirim dan diterima. Selanjutnya, mari kita lihat apa yang perlu diubah untuk mengirim data dari lebih dari satu future.

#### Menggabungkan Sejumlah Future dengan Macro `join!`

Channel async ini juga merupakan channel multiple-producer, jadi kita bisa memanggil `clone` pada `tx` jika kita ingin mengirim pesan dari beberapa future, seperti yang ditunjukkan pada Listing 17-13.

<Listing number="17-13" caption="Using multiple producers with async blocks" file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch17-async-await/listing-17-13/src/main.rs:here}}
```

</Listing>

Pertama, kita meng-clone `tx`, membuat `tx1` di luar blok async pertama. Kita memindahkan `tx1` ke blok tersebut sama seperti yang kita lakukan sebelumnya dengan `tx`. Kemudian, nanti, kita memindahkan `tx` asli ke blok async _baru_, di mana kita mengirim lebih banyak pesan dengan jeda yang sedikit lebih lambat. Kebetulan kita menempatkan blok async baru ini setelah blok async untuk menerima pesan, tetapi ia juga bisa diletakkan sebelumnya. Kuncinya adalah urutan di mana future di-await, bukan urutan pembuatannya.

Kedua blok async untuk mengirim pesan perlu berupa blok `async move` agar `tx` dan `tx1` sama-sama di-drop ketika blok-blok tersebut selesai. Jika tidak, kita akan kembali ke loop tak terbatas yang sama seperti yang kita mulai.

Terakhir, kita beralih dari `trpl::join` ke `trpl::join!` untuk menangani future tambahan: macro `join!` meng-await sejumlah future yang jumlahnya kita ketahui saat compile time. Kita akan membahas cara meng-await kumpulan future yang jumlahnya tidak diketahui nanti di bab ini.

Sekarang kita melihat semua pesan dari kedua future pengirim, dan karena future pengirim menggunakan jeda yang sedikit berbeda setelah mengirim, pesan juga diterima pada interval yang berbeda tersebut:

<!-- Not extracting output because changes to this output aren't significant;
the changes are likely to be due to the threads running differently rather than
changes in the compiler -->

```text
received 'hi'
received 'more'
received 'from'
received 'the'
received 'messages'
received 'future'
received 'for'
received 'you'
```

Kita telah menjelajahi cara menggunakan message passing untuk mengirim data antara future, bagaimana kode di dalam blok async berjalan secara sekuensial, cara memindahkan ownership ke dalam blok async, dan cara menggabungkan beberapa future. Selanjutnya, mari kita bahas bagaimana dan mengapa memberi tahu runtime bahwa ia bisa beralih ke task lain.

[thread-spawn]: ch16-01-threads.html#creating-a-new-thread-with-spawn
[join-handles]: ch16-01-threads.html#waiting-for-all-threads-to-finish
[message-passing-threads]: ch16-02-message-passing.html
[if-let]: ch06-03-if-let.html
[capture-or-move]: ch13-01-closures.html#capturing-references-or-moving-ownership
[move-threads]: ch16-01-threads.html#using-move-closures-with-threads
