## Graceful Shutdown dan Cleanup

Kode di Listing 21-20 sudah merespons request secara asinkron lewat penggunaan thread pool, sesuai yang kita inginkan. Kita mendapat beberapa warning tentang field `workers`, `id`, dan `thread` yang tidak kita pakai secara langsung, yang mengingatkan kita bahwa kita belum membersihkan apa pun. Saat kita memakai metode <kbd>ctrl</kbd>-<kbd>C</kbd> yang kurang elegan untuk menghentikan main thread, semua thread lain juga langsung berhenti, bahkan jika mereka sedang di tengah melayani sebuah request.

Selanjutnya, kita akan mengimplementasikan trait `Drop` untuk memanggil `join` pada setiap thread di pool supaya mereka bisa menyelesaikan request yang sedang dikerjakan sebelum ditutup. Lalu, kita akan mengimplementasikan cara untuk memberi tahu thread bahwa mereka harus berhenti menerima request baru dan shut down. Untuk melihat kode ini beraksi, kita akan memodifikasi server kita agar hanya menerima dua request sebelum melakukan graceful shutdown pada thread pool-nya.

Satu hal yang perlu diperhatikan sepanjang proses ini: Tidak ada satu pun dari perubahan ini yang memengaruhi bagian kode yang menangani eksekusi closure, jadi semuanya di sini akan sama jika kita menggunakan thread pool untuk async runtime.

### Mengimplementasikan Trait `Drop` pada `ThreadPool`

Mari kita mulai dengan mengimplementasikan `Drop` pada thread pool kita. Saat pool di-drop, semua thread kita harus join untuk memastikan mereka menyelesaikan pekerjaannya. Listing 21-22 menunjukkan percobaan pertama implementasi `Drop`; kode ini belum akan berjalan dengan benar.

<Listing number="21-22" file-name="src/lib.rs" caption="Melakukan join pada setiap thread saat thread pool keluar dari scope">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch21-web-server/listing-21-22/src/lib.rs:here}}
```

</Listing>

Pertama, kita melakukan loop melalui setiap `workers` di thread pool. Kita menggunakan `&mut` untuk ini karena `self` adalah mutable reference, dan kita juga perlu bisa memutasi `worker`. Untuk setiap `worker`, kita mencetak pesan yang menyatakan bahwa instance `Worker` tertentu ini sedang shutting down, lalu kita memanggil `join` pada thread milik instance `Worker` tersebut. Jika panggilan ke `join` gagal, kita menggunakan `unwrap` untuk membuat Rust panic dan masuk ke shutdown yang tidak graceful.

Berikut error yang kita dapat saat mengompilasi kode ini:

```console
{{#include ../listings/ch21-web-server/listing-21-22/output.txt}}
```

Error tersebut memberi tahu kita bahwa kita tidak bisa memanggil `join` karena kita hanya memiliki mutable borrow dari setiap `worker` dan `join` mengambil ownership dari argumennya. Untuk menyelesaikan masalah ini, kita perlu memindahkan thread keluar dari instance `Worker` yang memiliki `thread` supaya `join` bisa mengonsumsi thread tersebut. Salah satu cara untuk melakukan ini adalah mengambil pendekatan yang sama seperti yang kita lakukan di Listing 18-15. Jika `Worker` menyimpan `Option<thread::JoinHandle<()>>`, kita bisa memanggil method `take` pada `Option` untuk memindahkan nilai keluar dari varian `Some` dan meninggalkan varian `None` di tempatnya. Dengan kata lain, `Worker` yang sedang berjalan akan memiliki varian `Some` di `thread`, dan saat kita ingin membersihkan sebuah `Worker`, kita akan mengganti `Some` dengan `None` supaya `Worker` tersebut tidak lagi memiliki thread untuk dijalankan.

Namun, _satu-satunya_ waktu hal ini akan muncul adalah saat dropping `Worker`. Sebagai gantinya, kita harus berurusan dengan `Option<thread::JoinHandle<()>>` di mana pun kita mengakses `worker.thread`. Rust idiomatik cukup sering menggunakan `Option`, tetapi ketika kamu mendapati dirimu membungkus sesuatu yang kamu tahu akan selalu ada ke dalam `Option` sebagai solusi sementara seperti ini, ada baiknya mencari pendekatan alternatif agar kodemu lebih bersih dan lebih sedikit rawan error.

Dalam kasus ini, ada alternatif yang lebih baik: method `Vec::drain`. Method ini menerima parameter range untuk menentukan item mana yang akan dihapus dari vector dan mengembalikan iterator dari item-item tersebut. Melewatkan sintaks range `..` akan menghapus *setiap* nilai dari vector.

Jadi, kita perlu memperbarui implementasi `drop` pada `ThreadPool` seperti ini:

<Listing file-name="src/lib.rs">

```rust
{{#rustdoc_include ../listings/ch21-web-server/no-listing-04-update-drop-definition/src/lib.rs:here}}
```

</Listing>

Ini menyelesaikan error compiler dan tidak memerlukan perubahan lain pada kode kita. Perhatikan bahwa, karena drop bisa dipanggil saat panic, `unwrap` juga bisa panic dan menyebabkan double panic, yang langsung membuat program crash dan menghentikan cleanup yang sedang berjalan. Ini tidak masalah untuk program contoh, tetapi tidak direkomendasikan untuk kode produksi.

### Memberi Sinyal ke Thread untuk Berhenti Mendengarkan Job

Dengan semua perubahan yang telah kita buat, kode kita terkompilasi tanpa warning apa pun. Namun, kabar buruknya adalah kode ini belum berfungsi seperti yang kita inginkan. Kuncinya ada pada logika di dalam closure yang dijalankan oleh thread dari instance `Worker`: Saat ini, kita memanggil `join`, tetapi itu tidak akan menghentikan thread, karena mereka `loop` selamanya mencari job. Jika kita mencoba men-drop `ThreadPool` kita dengan implementasi `drop` saat ini, main thread akan block selamanya, menunggu thread pertama selesai.

Untuk memperbaiki masalah ini, kita perlu mengubah implementasi `drop` pada `ThreadPool` dan kemudian mengubah loop di `Worker`.

Pertama, kita akan mengubah implementasi `drop` pada `ThreadPool` untuk secara eksplisit men-drop `sender` sebelum menunggu thread selesai. Listing 21-23 menunjukkan perubahan pada `ThreadPool` untuk secara eksplisit men-drop `sender`. Berbeda dengan thread, di sini kita _memang_ perlu menggunakan `Option` agar bisa memindahkan `sender` keluar dari `ThreadPool` dengan `Option::take`.

<Listing number="21-23" file-name="src/lib.rs" caption="Secara eksplisit men-drop `sender` sebelum melakukan join pada thread `Worker`">

```rust,noplayground,not_desired_behavior
{{#rustdoc_include ../listings/ch21-web-server/listing-21-23/src/lib.rs:here}}
```

</Listing>

Men-drop `sender` menutup channel, yang menandakan tidak ada lagi pesan yang akan dikirim. Saat itu terjadi, semua panggilan ke `recv` yang dilakukan instance `Worker` di dalam infinite loop akan mengembalikan error. Di Listing 21-24, kita mengubah loop `Worker` untuk keluar dari loop secara graceful dalam kasus tersebut, yang berarti thread akan selesai ketika implementasi `drop` pada `ThreadPool` memanggil `join` pada mereka.

<Listing number="21-24" file-name="src/lib.rs" caption="Secara eksplisit keluar dari loop saat `recv` mengembalikan error">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/listing-21-24/src/lib.rs:here}}
```

</Listing>

Untuk melihat kode ini beraksi, mari kita modifikasi `main` agar hanya menerima dua request sebelum melakukan graceful shutdown pada server, seperti yang ditunjukkan di Listing 21-25.

<Listing number="21-25" file-name="src/main.rs" caption="Mematikan server setelah melayani dua request dengan keluar dari loop">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/listing-21-25/src/main.rs:here}}
```

</Listing>

Kamu tidak akan ingin web server di dunia nyata mati setelah hanya melayani dua request. Kode ini hanya mendemonstrasikan bahwa graceful shutdown dan cleanup sudah berfungsi dengan baik.

Method `take` didefinisikan di trait `Iterator` dan membatasi iterasi paling banyak pada dua item pertama. `ThreadPool` akan keluar dari scope di akhir `main`, dan implementasi `drop` akan dijalankan.

Jalankan server dengan `cargo run` dan buat tiga request. Request ketiga seharusnya error, dan di terminal kamu, kamu akan melihat output yang mirip dengan ini:

<!-- manual-regeneration
cd listings/ch21-web-server/listing-21-25
cargo run
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
curl http://127.0.0.1:7878
third request will error because server will have shut down
copy output below
Can't automate because the output depends on making requests
-->

```console
$ cargo run
   Compiling hello v0.1.0 (file:///projects/hello)
    Finished `dev` profile [unoptimized + debuginfo] target(s) in 0.41s
     Running `target/debug/hello`
Worker 0 got a job; executing.
Shutting down.
Shutting down worker 0
Worker 3 got a job; executing.
Worker 1 disconnected; shutting down.
Worker 2 disconnected; shutting down.
Worker 3 disconnected; shutting down.
Worker 0 disconnected; shutting down.
Shutting down worker 1
Shutting down worker 2
Shutting down worker 3
```

Kamu mungkin melihat urutan ID `Worker` dan pesan yang tercetak berbeda. Kita bisa melihat cara kerja kode ini dari pesan-pesannya: Instance `Worker` 0 dan 3 mendapat dua request pertama. Server berhenti menerima koneksi setelah koneksi kedua, dan implementasi `Drop` pada `ThreadPool` mulai dieksekusi bahkan sebelum `Worker 3` memulai job-nya. Men-drop `sender` memutus semua instance `Worker` dan memberi tahu mereka untuk shut down. Setiap instance `Worker` mencetak pesan saat mereka disconnect, lalu thread pool memanggil `join` untuk menunggu setiap thread `Worker` selesai.

Perhatikan satu aspek menarik dari eksekusi khusus ini: `ThreadPool` men-drop `sender`, dan sebelum ada `Worker` yang menerima error, kita mencoba melakukan join pada `Worker 0`. `Worker 0` belum mendapat error dari `recv`, jadi main thread block, menunggu `Worker 0` selesai. Sementara itu, `Worker 3` menerima sebuah job dan kemudian semua thread menerima error. Saat `Worker 0` selesai, main thread menunggu instance `Worker` lainnya selesai. Pada titik itu, mereka semua sudah keluar dari loop dan berhenti.

Selamat! Kita sekarang telah menyelesaikan proyek kita; kita memiliki web server dasar yang menggunakan thread pool untuk merespons secara asinkron. Kita bisa melakukan graceful shutdown pada server, yang membersihkan semua thread di pool.

Berikut kode lengkapnya untuk referensi:

<Listing file-name="src/main.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/main.rs}}
```

</Listing>

<Listing file-name="src/lib.rs">

```rust,noplayground
{{#rustdoc_include ../listings/ch21-web-server/no-listing-07-final-code/src/lib.rs}}
```

</Listing>

Kita bisa melakukan lebih banyak hal di sini! Jika kamu ingin terus mengembangkan proyek ini, berikut beberapa ide:

- Tambahkan lebih banyak dokumentasi pada `ThreadPool` dan method-method publiknya.
- Tambahkan test untuk fungsionalitas library-nya.
- Ubah panggilan ke `unwrap` menjadi error handling yang lebih robust.
- Gunakan `ThreadPool` untuk melakukan tugas lain selain melayani request web.
- Temukan crate thread pool di [crates.io](https://crates.io/) dan implementasikan web server serupa menggunakan crate tersebut. Lalu, bandingkan API dan robustness-nya dengan thread pool yang kita implementasikan.

## Ringkasan

Kerja bagus! Kamu sudah sampai di akhir buku ini! Kami ingin berterima kasih karena telah bergabung dengan kami dalam tur Rust ini. Sekarang kamu sudah siap untuk mengerjakan proyek Rust-mu sendiri dan membantu proyek orang lain. Ingatlah bahwa ada komunitas Rustacean lain yang ramah dan akan senang membantu kamu dengan tantangan apa pun yang kamu temui dalam perjalanan Rust-mu.
