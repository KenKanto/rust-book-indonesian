## Lampiran G - Bagaimana Rust Dibuat dan “Nightly Rust”

Lampiran ini membahas bagaimana Rust dibuat dan bagaimana hal itu memengaruhi kamu sebagai developer Rust.

### Stabilitas Tanpa Stagnasi

Sebagai sebuah bahasa, Rust sangat peduli terhadap stabilitas kode kamu. Kita ingin Rust menjadi fondasi yang kokoh untuk kamu bangun di atasnya, dan jika segala sesuatunya terus berubah, itu akan mustahil. Pada saat yang sama, jika kita tidak bisa bereksperimen dengan fitur-fitur baru, kita mungkin tidak akan menemukan cacat penting sampai setelah fitur itu dirilis, ketika kita sudah tidak bisa mengubahnya lagi.

Solusi kita untuk masalah ini adalah apa yang kita sebut “stabilitas tanpa stagnasi”, dan prinsip pemandu kita adalah ini: kamu seharusnya tidak pernah perlu takut untuk melakukan upgrade ke versi baru Rust stable. Setiap upgrade seharusnya tidak menyakitkan, tetapi juga harus membawa fitur baru, lebih sedikit bug, dan waktu compile yang lebih cepat.

### Choo, Choo! Release Channel dan Naik Kereta

Pengembangan Rust berjalan dengan _jadwal kereta_. Artinya, semua pengembangan dilakukan di branch utama repositori Rust. Rilis mengikuti model software release train, yang telah digunakan oleh Cisco IOS dan proyek software lainnya. Ada tiga _release channel_ untuk Rust:

- Nightly
- Beta
- Stable

Sebagian besar developer Rust terutama menggunakan channel stable, tetapi mereka yang ingin mencoba fitur baru yang eksperimental mungkin menggunakan nightly atau beta.

Berikut contoh bagaimana proses pengembangan dan rilis bekerja: mari kita asumsikan bahwa tim Rust sedang mengerjakan rilis Rust 1.5. Rilis itu terjadi pada Desember 2015, tetapi akan memberi kita angka versi yang realistis. Sebuah fitur baru ditambahkan ke Rust: sebuah commit baru masuk ke branch utama. Setiap malam, versi nightly baru dari Rust diproduksi. Setiap hari adalah hari rilis, dan rilis-rilis ini dibuat oleh infrastruktur rilis kita secara otomatis. Jadi seiring berjalannya waktu, rilis kita terlihat seperti ini, sekali setiap malam:

```text
nightly: * - - * - - *
```

Setiap enam minggu, tiba waktunya untuk menyiapkan rilis baru! Branch `beta` dari repositori Rust bercabang dari branch utama yang digunakan oleh nightly. Sekarang, ada dua rilis:

```text
nightly: * - - * - - *
                     |
beta:                *
```

Sebagian besar pengguna Rust tidak menggunakan rilis beta secara aktif, tetapi menguji terhadap beta di sistem CI mereka untuk membantu Rust menemukan kemungkinan regresi. Sementara itu, masih ada rilis nightly setiap malam:

```text
nightly: * - - * - - * - - * - - *
                     |
beta:                *
```

Katakanlah sebuah regresi ditemukan. Untungnya kita punya waktu untuk menguji rilis beta sebelum regresi itu menyelinap ke rilis stable! Perbaikannya diterapkan ke branch utama, sehingga nightly diperbaiki, lalu perbaikan itu di-backport ke branch `beta`, dan rilis beta baru diproduksi:

```text
nightly: * - - * - - * - - * - - * - - *
                     |
beta:                * - - - - - - - - *
```

Enam minggu setelah beta pertama dibuat, tiba waktunya untuk rilis stable! Branch `stable` diproduksi dari branch `beta`:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |
beta:                * - - - - - - - - *
                                       |
stable:                                *
```

Hore! Rust 1.5 selesai! Namun, kita melupakan satu hal: karena enam minggu telah berlalu, kita juga perlu beta baru dari versi Rust _berikutnya_, 1.6. Jadi setelah `stable` bercabang dari `beta`, versi berikutnya dari `beta` bercabang dari `nightly` lagi:

```text
nightly: * - - * - - * - - * - - * - - * - * - *
                     |                         |
beta:                * - - - - - - - - *       *
                                       |
stable:                                *
```

Ini disebut “model kereta” karena setiap enam minggu, sebuah rilis “meninggalkan stasiun”, tetapi masih harus menempuh perjalanan melalui channel beta sebelum tiba sebagai rilis stable.

Rust merilis setiap enam minggu, seperti jarum jam. Jika kamu tahu tanggal satu rilis Rust, kamu bisa tahu tanggal rilis berikutnya: yaitu enam minggu kemudian. Aspek menyenangkan dari memiliki jadwal rilis setiap enam minggu adalah kereta berikutnya akan datang segera. Jika sebuah fitur kebetulan melewatkan rilis tertentu, tidak perlu khawatir: rilis lain akan terjadi dalam waktu singkat! Ini membantu mengurangi tekanan untuk menyelinapkan fitur yang mungkin belum matang mendekati tenggat waktu rilis.

Berkat proses ini, kamu selalu bisa memeriksa build Rust berikutnya dan memverifikasi sendiri bahwa upgrade-nya mudah: jika rilis beta tidak bekerja seperti yang diharapkan, kamu bisa melaporkannya ke tim dan memperbaikinya sebelum rilis stable berikutnya terjadi! Kerusakan pada rilis beta relatif jarang, tetapi `rustc` tetap saja sebuah software, dan bug memang ada.

### Waktu maintenance

Proyek Rust mendukung versi stable terbaru. Ketika versi stable baru dirilis, versi lama mencapai akhir masa pakainya (EOL). Artinya setiap versi didukung selama enam minggu.

### Fitur Unstable

Ada satu lagi tangkapan dengan model rilis ini: fitur unstable. Rust menggunakan teknik yang disebut “feature flag” untuk menentukan fitur apa yang diaktifkan dalam rilis tertentu. Jika sebuah fitur baru sedang dalam pengembangan aktif, fitur itu masuk ke branch utama, dan karenanya, ke nightly, tetapi di balik sebuah _feature flag_. Jika kamu, sebagai pengguna, ingin mencoba fitur yang masih dalam pengerjaan, kamu bisa, tetapi kamu harus menggunakan rilis nightly dari Rust dan memberi anotasi pada kode sumber kamu dengan flag yang sesuai untuk memilih ikut serta.

Jika kamu menggunakan rilis beta atau stable dari Rust, kamu tidak bisa menggunakan feature flag apa pun. Inilah kunci yang memungkinkan kita mendapatkan penggunaan praktis dengan fitur-fitur baru sebelum kita menyatakannya stable selamanya. Mereka yang ingin ikut serta di garis terdepan bisa melakukannya, dan mereka yang menginginkan pengalaman yang kokoh bisa tetap dengan stable dan tahu bahwa kode mereka tidak akan rusak. Stabilitas tanpa stagnasi.

Buku ini hanya berisi informasi tentang fitur-fitur stable, karena fitur-fitur yang sedang dalam proses masih berubah, dan tentunya akan berbeda antara saat buku ini ditulis dan saat fitur-fitur itu diaktifkan di build stable. Kamu bisa menemukan dokumentasi untuk fitur-fitur khusus nightly secara online.

### Rustup dan Peran Rust Nightly

Rustup memudahkan untuk berpindah antara release channel Rust yang berbeda, secara global atau per-proyek. Secara default, kamu akan memiliki Rust stable yang terpasang. Untuk memasang nightly, misalnya:

```console
$ rustup toolchain install nightly
```

Kamu juga bisa melihat semua _toolchain_ (rilis Rust dan komponen terkait) yang telah kamu pasang dengan `rustup`. Berikut contoh di komputer Windows salah satu penulis kamu:

```powershell
> rustup toolchain list
stable-x86_64-pc-windows-msvc (default)
beta-x86_64-pc-windows-msvc
nightly-x86_64-pc-windows-msvc
```

Seperti yang bisa kamu lihat, toolchain stable adalah default. Sebagian besar pengguna Rust menggunakan stable sebagian besar waktu. Kamu mungkin ingin menggunakan stable sebagian besar waktu, tetapi menggunakan nightly pada proyek tertentu, karena kamu peduli dengan fitur terdepan. Untuk melakukannya, kamu bisa menggunakan `rustup override` di direktori proyek itu untuk mengatur toolchain nightly sebagai toolchain yang harus digunakan `rustup` ketika kamu berada di direktori tersebut:

```console
$ cd ~/projects/needs-nightly
$ rustup override set nightly
```

Sekarang, setiap kali kamu memanggil `rustc` atau `cargo` di dalam _~/projects/needs-nightly_, `rustup` akan memastikan bahwa kamu menggunakan Rust nightly, bukan default kamu yaitu Rust stable. Ini berguna ketika kamu memiliki banyak proyek Rust!

### Proses RFC dan Tim

Jadi bagaimana kamu mengetahui tentang fitur-fitur baru ini? Model pengembangan Rust mengikuti _proses Request For Comments (RFC)_. Jika kamu menginginkan perbaikan di Rust, kamu bisa menulis proposal, yang disebut RFC.

Siapa pun bisa menulis RFC untuk memperbaiki Rust, dan proposal-proposal itu ditinjau dan didiskusikan oleh tim Rust, yang terdiri dari banyak sub-tim topik. Ada daftar lengkap tim [di situs web Rust](https://www.rust-lang.org/governance), yang mencakup tim untuk setiap area proyek: desain bahasa, implementasi compiler, infrastruktur, dokumentasi, dan lainnya. Tim yang sesuai membaca proposal dan komentar-komentarnya, menulis beberapa komentar mereka sendiri, dan akhirnya, tercapai konsensus untuk menerima atau menolak fitur tersebut.

Jika fitur itu diterima, sebuah issue dibuka di repositori Rust, dan seseorang bisa mengimplementasikannya. Orang yang mengimplementasikannya mungkin saja bukan orang yang mengusulkan fitur itu pada awalnya! Ketika implementasinya siap, implementasi itu masuk ke branch utama di balik feature gate, seperti yang kita bahas di bagian [“Fitur Unstable”](#unstable-features)<!-- ignore -->.

Setelah beberapa waktu, ketika developer Rust yang menggunakan rilis nightly telah bisa mencoba fitur baru itu, anggota tim akan mendiskusikan fitur tersebut, bagaimana hasilnya di nightly, dan memutuskan apakah fitur itu harus masuk ke Rust stable atau tidak. Jika keputusannya adalah melanjutkan, feature gate dihapus, dan fitur itu sekarang dianggap stable! Fitur itu naik kereta menuju rilis stable baru dari Rust.
