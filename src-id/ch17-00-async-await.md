# Dasar-Dasar Pemrograman Asinkron: Async, Await, Futures, dan Streams

Banyak operasi yang kita minta komputer lakukan bisa memakan waktu lama untuk selesai. Akan menyenangkan jika kita bisa mengerjakan hal lain sambil menunggu proses yang berjalan lama itu selesai. Komputer modern menawarkan dua teknik untuk mengerjakan lebih dari satu operasi sekaligus: parallelism dan concurrency. Namun, logika program kita ditulis dengan cara yang sebagian besar linear. Kita ingin bisa menentukan operasi apa yang harus dilakukan sebuah program dan titik-titik di mana sebuah function bisa berhenti sejenak dan bagian lain dari program bisa berjalan, tanpa perlu menentukan di awal secara persis urutan dan cara setiap bagian kode harus dijalankan. _Pemrograman asinkron_ adalah abstraksi yang memungkinkan kita mengekspresikan kode kita dalam bentuk titik-titik jeda potensial dan hasil akhir, yang sekaligus mengurus detail koordinasinya untuk kita.

Bab ini melanjutkan penggunaan thread untuk parallelism dan concurrency di Bab 16 dengan memperkenalkan pendekatan alternatif dalam menulis kode: futures, streams, dan sintaks `async` serta `await` milik Rust yang memungkinkan kita mengekspresikan bagaimana operasi bisa berjalan secara asinkron, serta crate pihak ketiga yang mengimplementasikan runtime asinkron: kode yang mengelola dan mengoordinasikan eksekusi operasi asinkron.

Mari kita pertimbangkan sebuah contoh. Katakanlah kamu sedang mengekspor video yang kamu buat dari acara keluarga, sebuah operasi yang bisa memakan waktu dari beberapa menit hingga berjam-jam. Ekspor video akan menggunakan tenaga CPU dan GPU sebanyak mungkin. Jika kamu hanya punya satu core CPU dan sistem operasi kamu tidak menjeda ekspor itu sampai selesai—yaitu, jika sistem operasi menjalankan ekspor itu secara _sinkron_—kamu tidak bisa melakukan hal lain di komputermu selama tugas itu berjalan. Itu akan menjadi pengalaman yang cukup menjengkelkan. Untungnya, sistem operasi komputermu bisa, dan memang, menyela ekspor itu secara tak terlihat cukup sering sehingga kamu bisa menyelesaikan pekerjaan lain secara bersamaan.

Sekarang katakanlah kamu sedang mengunduh video yang dibagikan orang lain, yang juga bisa memakan waktu lama tetapi tidak menghabiskan banyak waktu CPU. Dalam kasus ini, CPU harus menunggu data datang dari jaringan. Meskipun kamu bisa mulai membaca data begitu data mulai datang, mungkin butuh waktu bagi semuanya untuk muncul. Bahkan setelah semua data tersedia, jika videonya cukup besar, mungkin butuh setidaknya satu atau dua detik untuk memuat semuanya. Itu mungkin terdengar tidak seberapa, tetapi itu waktu yang sangat lama bagi prosesor modern, yang bisa melakukan miliaran operasi setiap detik. Sekali lagi, sistem operasi kamu akan menyela programmu secara tak terlihat untuk memungkinkan CPU melakukan pekerjaan lain sambil menunggu panggilan jaringan selesai.

Ekspor video adalah contoh operasi _CPU-bound_ atau _compute-bound_. Operasi ini dibatasi oleh kecepatan pemrosesan data potensial komputer di dalam CPU atau GPU, dan seberapa besar kecepatan itu yang bisa didedikasikan untuk operasi tersebut. Unduhan video adalah contoh operasi _I/O-bound_, karena dibatasi oleh kecepatan _input dan output_ komputer; operasi ini hanya bisa secepat data yang bisa dikirim melalui jaringan.

Dalam kedua contoh ini, interupsi tak terlihat dari sistem operasi menyediakan semacam concurrency. Namun, concurrency itu hanya terjadi pada level seluruh program: sistem operasi menyela satu program untuk membiarkan program lain menyelesaikan pekerjaannya. Dalam banyak kasus, karena kita memahami program kita pada level yang jauh lebih rinci daripada sistem operasi, kita bisa menemukan peluang concurrency yang tidak bisa dilihat sistem operasi.

Misalnya, jika kita sedang membangun sebuah tool untuk mengelola unduhan file, kita seharusnya bisa menulis program kita sehingga memulai satu unduhan tidak akan mengunci UI, dan pengguna seharusnya bisa memulai beberapa unduhan sekaligus. Namun, banyak API sistem operasi untuk berinteraksi dengan jaringan bersifat _blocking_; artinya, API tersebut memblokir kemajuan program sampai data yang sedang diproses benar-benar siap.

> Catatan: Beginilah cara kerja _sebagian besar_ pemanggilan function, kalau kamu pikirkan. Namun, istilah _blocking_ biasanya disediakan untuk pemanggilan function yang berinteraksi dengan file, jaringan, atau sumber daya lain di komputer, karena itulah kasus-kasus di mana sebuah program individual akan mendapat manfaat dari operasi yang bersifat _non_-blocking.

Kita bisa menghindari pemblokiran main thread dengan membuat thread khusus untuk mengunduh setiap file. Namun, overhead sumber daya sistem yang digunakan oleh thread-thread tersebut pada akhirnya akan menjadi masalah. Akan lebih baik jika panggilan itu tidak memblokir sejak awal, dan sebagai gantinya kita bisa mendefinisikan sejumlah tugas yang ingin diselesaikan program kita dan membiarkan runtime memilih urutan dan cara terbaik untuk menjalankannya.

Itulah tepatnya yang diberikan oleh abstraksi _async_ (singkatan dari _asynchronous_) milik Rust kepada kita. Dalam bab ini, kamu akan mempelajari segala hal tentang async saat kita membahas topik-topik berikut:

- Cara menggunakan sintaks `async` dan `await` milik Rust serta menjalankan function asinkron dengan sebuah runtime
- Cara menggunakan model async untuk menyelesaikan beberapa tantangan yang sama yang kita bahas di Bab 16
- Bagaimana multithreading dan async menyediakan solusi yang saling melengkapi yang bisa kamu kombinasikan dalam banyak kasus

Namun, sebelum kita melihat bagaimana async bekerja dalam praktik, kita perlu sedikit menyimpang untuk membahas perbedaan antara parallelism dan concurrency.

## Parallelism dan Concurrency

Sejauh ini kita sudah memperlakukan parallelism dan concurrency sebagai dua hal yang kurang lebih bisa saling menggantikan. Sekarang kita perlu membedakan keduanya dengan lebih tepat, karena perbedaannya akan terlihat saat kita mulai bekerja.

Bayangkan cara berbeda sebuah tim membagi pekerjaan pada sebuah proyek software. Kamu bisa menugaskan beberapa tugas ke satu anggota, menugaskan satu tugas ke setiap anggota, atau memakai campuran dari kedua pendekatan itu.

Ketika seorang individu mengerjakan beberapa tugas berbeda sebelum salah satunya selesai, inilah yang disebut _concurrency_. Salah satu cara mengimplementasikan concurrency mirip dengan memiliki dua proyek berbeda yang di-checkout di komputer kamu, dan ketika kamu bosan atau macet pada satu proyek, kamu beralih ke proyek lainnya. Kamu hanya satu orang, jadi kamu tidak bisa membuat kemajuan pada kedua tugas di waktu yang persis sama, tetapi kamu bisa multitasking, membuat kemajuan pada satu tugas dalam satu waktu dengan berpindah di antara keduanya (lihat Figure 17-1).

<figure>

<img src="img/trpl17-01.svg" class="center" alt="A diagram with stacked boxes labeled Task A and Task B, with diamonds in them representing subtasks. Arrows point from A1 to B1, B1 to A2, A2 to B2, B2 to A3, A3 to A4, and A4 to B3. The arrows between the subtasks cross the boxes between Task A and Task B." />

<figcaption>Figure 17-1: Alur kerja concurrent, berpindah antara Task A dan Task B</figcaption>

</figure>

Ketika tim membagi sekelompok tugas dengan cara setiap anggota mengambil satu tugas dan mengerjakannya sendiri, inilah yang disebut _parallelism_. Setiap orang di tim bisa membuat kemajuan di waktu yang persis sama (lihat Figure 17-2).

<figure>

<img src="img/trpl17-02.svg" class="center" alt="A diagram with stacked boxes labeled Task A and Task B, with diamonds in them representing subtasks. Arrows point from A1 to A2, A2 to A3, A3 to A4, B1 to B2, and B2 to B3. No arrows cross between the boxes for Task A and Task B." />

<figcaption>Figure 17-2: Alur kerja parallel, di mana pekerjaan pada Task A dan Task B terjadi secara independen</figcaption>

</figure>

Pada kedua alur kerja ini, kamu mungkin harus berkoordinasi antar tugas yang berbeda. Mungkin kamu mengira tugas yang diberikan ke satu orang sepenuhnya independen dari pekerjaan orang lain, tetapi ternyata tugas itu membutuhkan orang lain di tim untuk menyelesaikan tugasnya lebih dulu. Sebagian pekerjaan bisa dilakukan secara parallel, tetapi sebagian lagi sebenarnya _serial_: hanya bisa terjadi secara berurutan, satu tugas setelah tugas lainnya, seperti pada Figure 17-3.

<figure>

<img src="img/trpl17-03.svg" class="center" alt="A diagram with stacked boxes labeled Task A and Task B, with diamonds in them representing subtasks. In Task A, arrows point from A1 to A2, from A2 to a pair of thick vertical lines like a “pause” symbol, and from that symbol to A3. In task B, arrows point from B1 to B2, from B2 to B3, from B3 to A3, and from B3 to B4." />

<figcaption>Figure 17-3: Alur kerja yang sebagian parallel, di mana pekerjaan pada Task A dan Task B terjadi secara independen sampai Task A3 terblokir menunggu hasil dari Task B3.</figcaption>

</figure>

Demikian pula, kamu mungkin menyadari bahwa salah satu tugasmu sendiri bergantung pada tugasmu yang lain. Sekarang pekerjaan concurrent-mu juga menjadi serial.

Parallelism dan concurrency juga bisa saling bersinggungan. Jika kamu tahu bahwa seorang rekan kerja macet sampai kamu menyelesaikan salah satu tugasmu, kamu mungkin akan memusatkan seluruh usahamu pada tugas itu untuk "membuka blokir" rekanmu. Kamu dan rekan kerjamu tidak lagi bisa bekerja secara parallel, dan kamu juga tidak lagi bisa bekerja secara concurrent pada tugas-tugasmu sendiri.

Dinamika dasar yang sama juga berlaku pada software dan hardware. Pada mesin dengan satu core CPU, CPU hanya bisa melakukan satu operasi dalam satu waktu, tetapi tetap bisa bekerja secara concurrent. Dengan menggunakan tools seperti thread, process, dan async, komputer bisa menjeda satu aktivitas dan beralih ke aktivitas lain sebelum akhirnya kembali lagi ke aktivitas pertama tadi. Pada mesin dengan beberapa core CPU, komputer juga bisa bekerja secara parallel. Satu core bisa mengerjakan satu tugas sementara core lain mengerjakan tugas yang sama sekali tidak berkaitan, dan operasi-operasi itu benar-benar terjadi di waktu yang sama.

Menjalankan kode async di Rust biasanya terjadi secara concurrent. Bergantung pada hardware, sistem operasi, dan async runtime yang kita gunakan (lebih lanjut soal async runtime sebentar lagi), concurrency itu mungkin juga memakai parallelism di balik layar.

Sekarang, mari kita selami bagaimana pemrograman async di Rust sebenarnya bekerja.
