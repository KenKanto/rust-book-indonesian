# Sebuah Proyek I/O: Membangun Program Command Line

Bab ini adalah rangkuman dari banyak keterampilan yang sudah kamu pelajari sejauh ini dan sebuah eksplorasi terhadap beberapa fitur standard library lainnya. Kita akan membangun sebuah tool command line yang berinteraksi dengan file dan input/output command line untuk melatih beberapa konsep Rust yang sekarang sudah kamu kuasai.

Kecepatan, keamanan, output binary tunggal, dan dukungan lintas platform dari Rust membuatnya menjadi bahasa yang ideal untuk membuat tool command line, jadi untuk proyek kita, kita akan membuat versi kita sendiri dari tool pencarian command line klasik `grep` (**g**lobally search a **r**egular **e**xpression and **p**rint). Dalam kasus penggunaan paling sederhana, `grep` mencari sebuah string tertentu di dalam file yang ditentukan. Untuk melakukannya, `grep` menerima sebuah file path dan sebuah string sebagai argumennya. Lalu, ia membaca file tersebut, menemukan baris-baris di file itu yang mengandung argumen string tadi, dan mencetak baris-baris tersebut.

Sepanjang perjalanan, kita akan menunjukkan cara membuat tool command line kita menggunakan fitur terminal yang juga dipakai oleh banyak tool command line lain. Kita akan membaca nilai sebuah environment variable untuk memungkinkan pengguna mengonfigurasi perilaku tool kita. Kita juga akan mencetak pesan error ke stream konsol standard error (`stderr`) alih-alih ke standard output (`stdout`) sehingga, misalnya, pengguna bisa mengalihkan output yang berhasil ke sebuah file sambil tetap melihat pesan error di layar.

Seorang anggota komunitas Rust, Andrew Gallant, sudah membuat versi `grep` yang lengkap fiturnya dan sangat cepat, bernama `ripgrep`. Sebagai perbandingan, versi kita akan cukup sederhana, tetapi bab ini akan memberimu sebagian pengetahuan latar yang kamu butuhkan untuk memahami proyek dunia nyata seperti `ripgrep`.

Proyek `grep` kita akan menggabungkan sejumlah konsep yang sudah kamu pelajari sejauh ini:

- Mengorganisasi kode ([Bab 7][ch7]<!-- ignore -->)
- Menggunakan vector dan string ([Bab 8][ch8]<!-- ignore -->)
- Menangani error ([Bab 9][ch9]<!-- ignore -->)
- Menggunakan trait dan lifetime di tempat yang tepat ([Bab 10][ch10]<!-- ignore -->)
- Menulis test ([Bab 11][ch11]<!-- ignore -->)

Kita juga akan sedikit memperkenalkan closure, iterator, dan trait object, yang akan dibahas secara detail di [Bab 13][ch13]<!-- ignore --> dan [Bab 18][ch18]<!-- ignore -->.

[ch7]: ch07-00-managing-growing-projects-with-packages-crates-and-modules.html
[ch8]: ch08-00-common-collections.html
[ch9]: ch09-00-error-handling.html
[ch10]: ch10-00-generics.html
[ch11]: ch11-00-testing.html
[ch13]: ch13-00-functional-features.html
[ch18]: ch18-00-oop.html
