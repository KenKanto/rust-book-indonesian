<!-- Old headings. Do not remove or links may break. -->

<a id="extensible-concurrency-with-the-sync-and-send-traits"></a>
<a id="extensible-concurrency-with-the-send-and-sync-traits"></a>

## Concurrency yang Extensible dengan `Send` dan `Sync`

Menariknya, hampir semua fitur concurrency yang kita bahas sejauh ini di bab
ini merupakan bagian dari standard library, bukan bahasa itu sendiri. Pilihanmu
untuk menangani concurrency tidak terbatas pada bahasa atau standard library;
kamu bisa menulis fitur concurrency sendiri atau memakai yang ditulis orang
lain.

Namun, di antara konsep concurrency kunci yang tertanam di dalam bahasa
(ketimbang di standard library) adalah trait `std::marker` yaitu `Send` dan
`Sync`.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-transference-of-ownership-between-threads-with-send"></a>

### Memindahkan Ownership Antar Thread

Marker trait `Send` menandakan bahwa ownership atas nilai dari tipe yang
mengimplementasikan `Send` bisa dipindahkan antar thread. Hampir semua tipe
Rust mengimplementasikan `Send`, tapi ada beberapa pengecualian, termasuk
`Rc<T>`: Tipe ini tidak bisa mengimplementasikan `Send` karena kalau kamu
meng-clone sebuah nilai `Rc<T>` lalu mencoba memindahkan ownership clone-nya ke
thread lain, kedua thread bisa saja memperbarui reference count pada saat yang
sama. Karena alasan ini, `Rc<T>` diimplementasikan untuk dipakai dalam situasi
single-threaded di mana kamu tidak ingin menanggung penalti performa demi
thread-safety.

Oleh karena itu, sistem tipe dan trait bound Rust memastikan kamu tidak akan
pernah secara tidak sengaja mengirim nilai `Rc<T>` antar thread secara tidak
aman. Saat kita mencoba melakukannya di Listing 16-14, kita mendapat error
`` the trait `Send` is not implemented for `Rc<Mutex<i32>>` ``. Saat kita
beralih ke `Arc<T>`, yang memang mengimplementasikan `Send`, kode tersebut
berhasil di-compile.

Tipe apa pun yang tersusun sepenuhnya dari tipe-tipe `Send` otomatis ditandai
sebagai `Send` juga. Hampir semua tipe primitif adalah `Send`, kecuali raw
pointer, yang akan kita bahas di Bab 20.

<!-- Old headings. Do not remove or links may break. -->

<a id="allowing-access-from-multiple-threads-with-sync"></a>

### Mengakses dari Banyak Thread

Marker trait `Sync` menandakan bahwa aman bagi tipe yang mengimplementasikan
`Sync` untuk direferensikan dari banyak thread. Dengan kata lain, tipe `T` apa
pun mengimplementasikan `Sync` jika `&T` (reference immutable ke `T`)
mengimplementasikan `Send`, artinya reference tersebut bisa dikirim dengan aman
ke thread lain. Mirip dengan `Send`, tipe-tipe primitif semuanya
mengimplementasikan `Sync`, dan tipe yang tersusun sepenuhnya dari tipe-tipe
yang mengimplementasikan `Sync` juga mengimplementasikan `Sync`.

Smart pointer `Rc<T>` juga tidak mengimplementasikan `Sync` karena alasan yang
sama dengan tidak diimplementasikannya `Send`. Tipe `RefCell<T>` (yang kita
bahas di Bab 15) dan keluarga tipe `Cell<T>` yang terkait tidak
mengimplementasikan `Sync`. Implementasi borrow checking yang dilakukan
`RefCell<T>` saat runtime tidak thread-safe. Smart pointer `Mutex<T>`
mengimplementasikan `Sync` dan bisa dipakai untuk berbagi akses dengan banyak
thread, seperti yang kamu lihat di [“Shared Access to
`Mutex<T>`”][shared-access]<!-- ignore -->.

### Mengimplementasikan `Send` dan `Sync` Secara Manual Itu Unsafe

Karena tipe yang tersusun sepenuhnya dari tipe lain yang mengimplementasikan
trait `Send` dan `Sync` juga otomatis mengimplementasikan `Send` dan `Sync`,
kita tidak perlu mengimplementasikan trait-trait tersebut secara manual.
Sebagai marker trait, keduanya bahkan tidak punya method apa pun untuk
diimplementasikan. Keduanya hanya berguna untuk menegakkan invariant yang
berkaitan dengan concurrency.

Mengimplementasikan trait-trait ini secara manual melibatkan penulisan kode
Rust unsafe. Kita akan membahas penggunaan kode Rust unsafe di Bab 20; untuk
sekarang, informasi pentingnya adalah membangun tipe concurrent baru yang tidak
tersusun dari bagian-bagian `Send` dan `Sync` memerlukan pemikiran yang
hati-hati untuk menjaga jaminan keamanan. [“The
Rustonomicon”][nomicon] punya informasi lebih lanjut tentang jaminan-jaminan
ini dan cara menjaganya.

## Ringkasan

Ini bukan terakhir kalinya kamu melihat concurrency di buku ini: Bab berikutnya
berfokus pada pemrograman async, dan proyek di Bab 21 akan memakai
konsep-konsep di bab ini dalam situasi yang lebih realistis daripada
contoh-contoh kecil yang dibahas di sini.

Seperti yang disebutkan sebelumnya, karena sangat sedikit dari cara Rust
menangani concurrency yang merupakan bagian dari bahasa, banyak solusi
concurrency diimplementasikan sebagai crate. Crate-crate ini berkembang lebih
cepat daripada standard library, jadi pastikan untuk mencari secara online
crate terkini dan paling mutakhir untuk dipakai dalam situasi multithreaded.

Standard library Rust menyediakan channel untuk message passing dan tipe-tipe
smart pointer, seperti `Mutex<T>` dan `Arc<T>`, yang aman dipakai dalam konteks
concurrent. Sistem tipe dan borrow checker memastikan bahwa kode yang memakai
solusi-solusi ini tidak akan berakhir dengan data race atau reference yang
tidak valid. Begitu kodemu berhasil di-compile, kamu bisa yakin bahwa kode itu
akan berjalan dengan baik di banyak thread tanpa jenis bug yang sulit dilacak
yang umum di bahasa lain. Pemrograman concurrent bukan lagi konsep yang perlu
ditakuti: Majulah dan buatlah programmu concurrent, tanpa rasa takut!

[shared-access]: ch16-03-shared-state.html#shared-access-to-mutext
[nomicon]: ../nomicon/index.html
