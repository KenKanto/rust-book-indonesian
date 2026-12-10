# Pendahuluan

> Catatan: Edisi buku ini sama dengan [The Rust Programming
> Language][nsprust] yang tersedia dalam format cetak dan ebook dari [No Starch
> Press][nsp].

[nsprust]: https://nostarch.com/rust-programming-language-3rd-edition
[nsp]: https://nostarch.com/

Selamat datang di _The Rust Programming Language_, buku pengantar tentang Rust.
Bahasa pemrograman Rust membantu kamu menulis software yang lebih cepat dan lebih
andal. Ergonomi tingkat tinggi dan kontrol tingkat rendah sering kali
bertentangan dalam desain bahasa pemrograman; Rust menantang konflik itu. Dengan
menyeimbangkan kapasitas teknis yang kuat dan pengalaman developer yang hebat,
Rust memberimu opsi untuk mengontrol detail tingkat rendah (seperti penggunaan
memori) tanpa semua kerumitan yang biasanya terkait dengan kontrol tersebut.

## Untuk Siapa Rust

Rust ideal untuk banyak orang karena berbagai alasan. Mari kita lihat beberapa
kelompok terpenting.

### Tim Developer

Rust terbukti menjadi alat yang produktif untuk berkolaborasi di antara tim
developer besar dengan tingkat pengetahuan systems programming yang beragam. Kode
tingkat rendah rentan terhadap berbagai bug halus, yang di sebagian besar bahasa
lain hanya bisa ditangkap melalui pengujian ekstensif dan code review yang
cermat oleh developer berpengalaman. Di Rust, compiler berperan sebagai penjaga
gerbang dengan menolak meng-compile kode yang memiliki bug sulit terdeteksi ini,
termasuk bug konkurensi. Dengan bekerja bersama compiler, tim dapat menghabiskan
waktunya untuk fokus pada logika program alih-alih memburu bug.

Rust juga membawa alat developer modern ke dunia systems programming:

- Cargo, dependency manager dan build tool bawaan, membuat penambahan,
  compile, dan pengelolaan dependency menjadi mulus dan konsisten di seluruh
  ekosistem Rust.
- Alat formatting `rustfmt` memastikan gaya penulisan kode yang konsisten di
  antara para developer.
- Rust Language Server mendukung integrasi integrated development environment
  (IDE) untuk code completion dan pesan error inline.

Dengan menggunakan alat-alat ini dan alat lain di ekosistem Rust, developer
dapat tetap produktif saat menulis kode tingkat sistem.

### Pelajar

Rust untuk para pelajar dan mereka yang tertarik mempelajari konsep-konsep
sistem. Dengan Rust, banyak orang telah belajar tentang topik seperti
pengembangan sistem operasi. Komunitasnya sangat ramah dan senang menjawab
pertanyaan para pelajar. Melalui upaya seperti buku ini, tim Rust ingin membuat
konsep-konsep sistem lebih mudah diakses oleh lebih banyak orang, terutama
mereka yang baru mengenal pemrograman.

### Perusahaan

Ratusan perusahaan, besar dan kecil, menggunakan Rust di produksi untuk berbagai
tugas, termasuk command line tools, web services, tooling DevOps, perangkat
embedded, analisis dan transcoding audio dan video, cryptocurrency,
bioinformatika, search engine, aplikasi Internet of Things, machine learning,
dan bahkan bagian-bagian utama dari web browser Firefox.

### Developer Open Source

Rust untuk orang-orang yang ingin membangun bahasa pemrograman Rust, komunitas,
alat developer, dan library. Kami akan senang jika kamu berkontribusi pada
bahasa Rust.

### Orang yang Mengutamakan Kecepatan dan Stabilitas

Rust untuk orang-orang yang mendambakan kecepatan dan stabilitas dalam sebuah
bahasa. Dengan kecepatan, kami berarti seberapa cepat kode Rust dapat berjalan
dan seberapa cepat Rust memungkinkanmu menulis program. Pemeriksaan compiler
Rust memastikan stabilitas melalui penambahan fitur dan refactoring. Ini
berbeda dengan kode legacy yang rapuh pada bahasa tanpa pemeriksaan tersebut,
yang sering kali membuat developer takut untuk memodifikasinya. Dengan
mengupayakan zero-cost abstractions—fitur tingkat tinggi yang ter-compile
menjadi kode tingkat rendah secepat kode yang ditulis secara manual—Rust
berusaha membuat kode yang aman juga menjadi kode yang cepat.

Bahasa Rust juga berharap dapat mendukung banyak pengguna lain; yang disebutkan
di sini hanyalah sebagian dari pemangku kepentingan terbesar. Secara
keseluruhan, ambisi terbesar Rust adalah menghilangkan trade-off yang telah
diterima programmer selama puluhan tahun dengan menyediakan keamanan _dan_
produktivitas, kecepatan _dan_ ergonomi. Cobalah Rust, dan lihat apakah
pilihannya cocok untukmu.

## Untuk Siapa Buku Ini

Buku ini mengasumsikan bahwa kamu pernah menulis kode dalam bahasa pemrograman
lain, tetapi tidak mengasumsikan bahasa yang mana. Kami berusaha membuat
materinya dapat diakses secara luas oleh mereka yang berasal dari berbagai latar
belakang pemrograman. Kami tidak menghabiskan banyak waktu membahas apa itu
pemrograman atau bagaimana cara berpikir tentangnya. Jika kamu sepenuhnya baru
dalam pemrograman, kamu akan lebih baik membaca buku yang secara khusus
memberikan pengantar pemrograman.

## Cara Menggunakan Buku Ini

Secara umum, buku ini mengasumsikan bahwa kamu membacanya secara berurutan dari
depan ke belakang. Bab-bab selanjutnya dibangun di atas konsep-konsep dari bab
sebelumnya, dan bab-bab sebelumnya mungkin tidak membahas detail suatu topik
tertentu tetapi akan kembali membahas topik tersebut di bab selanjutnya.

Kamu akan menemukan dua jenis bab dalam buku ini: bab konsep dan bab proyek.
Dalam bab konsep, kamu akan mempelajari suatu aspek dari Rust. Dalam bab proyek,
kita akan membangun program-program kecil bersama-sama, menerapkan apa yang telah
kamu pelajari sejauh ini. Bab 2, Bab 12, dan Bab 21 adalah bab proyek; sisanya
adalah bab konsep.

**Bab 1** menjelaskan cara menginstal Rust, cara menulis program “Hello,
world!”, dan cara menggunakan Cargo, package manager dan build tool milik Rust.
**Bab 2** adalah pengantar praktik untuk menulis program di Rust, dengan
mengajakmu membangun permainan tebak angka. Di sini, kita membahas konsep-konsep
pada tingkat tinggi, dan bab-bab selanjutnya akan memberikan detail tambahan.
Jika kamu ingin langsung praktik, Bab 2 adalah tempatnya. Jika kamu seorang
pelajar yang sangat teliti yang lebih suka mempelajari setiap detail sebelum
melanjutkan ke topik berikutnya, kamu mungkin ingin melewati Bab 2 dan langsung
ke **Bab 3**, yang membahas fitur-fitur Rust yang mirip dengan bahasa
pemrograman lain; kemudian, kamu dapat kembali ke Bab 2 ketika kamu ingin
mengerjakan proyek yang menerapkan detail yang telah kamu pelajari.

Di **Bab 4**, kamu akan mempelajari sistem ownership (aturan kepemilikan data di
Rust). **Bab 5** membahas struct dan method. **Bab 6** membahas enum, ekspresi
`match`, serta konstruksi alur kontrol `if let` dan `let...else`. Kamu akan
menggunakan struct dan enum untuk membuat tipe kustom.

Di **Bab 7**, kamu akan mempelajari sistem module Rust dan aturan privacy untuk
mengorganisasi kode dan public application programming interface (API)-nya.
**Bab 8** membahas beberapa struktur data collection umum yang disediakan
standard library: vector, string, dan hash map. **Bab 9** mengeksplorasi
filosofi dan teknik error handling di Rust.

**Bab 10** menggali generic, trait, dan lifetime, yang memberimu kekuatan untuk
mendefinisikan kode yang berlaku untuk berbagai tipe. **Bab 11** seluruhnya
tentang testing, yang bahkan dengan jaminan keamanan Rust tetap diperlukan untuk
memastikan bahwa logika programmu benar. Di **Bab 12**, kita akan membangun
implementasi kita sendiri untuk sebagian fungsionalitas dari command line tool
`grep` yang mencari teks di dalam file. Untuk ini, kita akan menggunakan banyak
konsep yang telah kita bahas di bab-bab sebelumnya.

**Bab 13** mengeksplorasi closure dan iterator: fitur Rust yang berasal dari
bahasa pemrograman fungsional. Di **Bab 14**, kita akan memeriksa Cargo lebih
dalam dan membahas praktik terbaik untuk membagikan library-mu kepada orang
lain. **Bab 15** membahas smart pointer yang disediakan standard library dan
trait yang memungkinkan fungsionalitasnya.

Di **Bab 16**, kita akan menelusuri berbagai model pemrograman konkuren dan
membahas bagaimana Rust membantumu memprogram dalam banyak thread tanpa rasa
takut. Di **Bab 17**, kita membangun di atasnya dengan mengeksplorasi sintaks
async dan await di Rust, bersama dengan task, future, dan stream, serta model
konkurensi ringan yang mereka mungkinkan.

**Bab 18** melihat bagaimana idiom Rust dibandingkan dengan prinsip
object-oriented programming yang mungkin sudah kamu kenal. **Bab 19** adalah
referensi tentang pattern dan pattern matching, yang merupakan cara ampuh untuk
mengekspresikan ide di seluruh program Rust. **Bab 20** berisi bermacam-macam
topik lanjutan yang menarik, termasuk unsafe Rust, macro, dan lebih banyak lagi
tentang lifetime, trait, tipe, function, dan closure.

Di **Bab 21**, kita akan menyelesaikan sebuah proyek di mana kita akan
mengimplementasikan web server multithreaded tingkat rendah!

Terakhir, beberapa appendix berisi informasi berguna tentang bahasa ini dalam
format yang lebih mirip referensi. **Appendix A** membahas keyword Rust,
**Appendix B** membahas operator dan simbol Rust, **Appendix C** membahas trait
yang dapat diturunkan (derivable) yang disediakan standard library, **Appendix
D** membahas beberapa alat pengembangan yang berguna, dan **Appendix E**
menjelaskan edisi Rust. Di **Appendix F**, kamu dapat menemukan terjemahan buku
ini, dan di **Appendix G** kita akan membahas bagaimana Rust dibuat dan apa itu
nightly Rust.

Tidak ada cara yang salah untuk membaca buku ini: Jika kamu ingin melompat ke
depan, lakukan saja! Kamu mungkin harus kembali ke bab-bab sebelumnya jika kamu
mengalami kebingungan. Tapi lakukan apa pun yang cocok untukmu.

<span id="ferris"></span>

Bagian penting dari proses mempelajari Rust adalah belajar cara membaca pesan
error yang ditampilkan compiler: Ini akan membimbingmu menuju kode yang berfungsi.
Oleh karena itu, kami akan menyediakan banyak contoh yang tidak dapat di-compile
beserta pesan error yang akan ditampilkan compiler dalam setiap situasi.
Ketahuilah bahwa jika kamu memasukkan dan menjalankan contoh secara acak, itu
mungkin tidak dapat di-compile! Pastikan kamu membaca teks di sekitarnya untuk
melihat apakah contoh yang ingin kamu jalankan memang dimaksudkan untuk
menghasilkan error. Dalam sebagian besar situasi, kami akan mengarahkanmu ke
versi yang benar dari kode apa pun yang tidak dapat di-compile. Ferris juga akan
membantumu membedakan kode yang memang tidak dimaksudkan untuk berfungsi:

| Ferris                                                                                                           | Arti                                             |
| ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| <img src="img/ferris/does_not_compile.svg" class="ferris-explain" alt="Ferris with a question mark"/>            | Kode ini tidak dapat di-compile!                 |
| <img src="img/ferris/panics.svg" class="ferris-explain" alt="Ferris throwing up their hands"/>                   | Kode ini panic!                                  |
| <img src="img/ferris/not_desired_behavior.svg" class="ferris-explain" alt="Ferris with one claw up, shrugging"/> | Kode ini tidak menghasilkan perilaku yang diinginkan. |

Dalam sebagian besar situasi, kami akan mengarahkanmu ke versi yang benar dari
kode apa pun yang tidak dapat di-compile.

## Kode Sumber

File sumber dari mana buku ini dihasilkan dapat ditemukan di
[GitHub][book].

[book]: https://github.com/rust-lang/book/tree/main/src
