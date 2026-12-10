# Proyek Akhir: Membangun Web Server Multithreaded

Perjalanan kita sudah panjang, tapi akhirnya kita sampai di penghujung buku ini. Di bab ini, kita akan membangun satu proyek lagi bersama-sama untuk mendemonstrasikan beberapa konsep yang sudah kita bahas di bab-bab terakhir, sekaligus mengulang kembali beberapa pelajaran sebelumnya.

Untuk proyek akhir kita, kita akan membuat web server yang menampilkan "Hello!" dan terlihat seperti Figure 21-1 di browser web.

Berikut rencana kita untuk membangun web server tersebut:

1. Mempelajari sedikit tentang TCP dan HTTP.
2. Mendengarkan koneksi TCP pada sebuah socket.
3. Melakukan parsing sejumlah kecil HTTP request.
4. Membuat HTTP response yang benar.
5. Meningkatkan throughput server kita dengan thread pool.

<img alt="Screenshot of a web browser visiting the address 127.0.0.1:8080 displaying a webpage with the text content “Hello! Hi from Rust”" src="img/trpl21-01.png" class="center" style="width: 50%;" />

<span class="caption">Figure 21-1: Proyek bersama terakhir kita</span>

Sebelum kita mulai, ada dua hal yang perlu kita sebutkan. Pertama, metode yang akan kita gunakan bukanlah cara terbaik untuk membangun web server dengan Rust. Anggota komunitas telah menerbitkan sejumlah crate siap produksi yang tersedia di [crates.io](https://crates.io/) yang menyediakan implementasi web server dan thread pool yang lebih lengkap daripada yang akan kita bangun. Namun, tujuan kita di bab ini adalah membantu kamu belajar, bukan mengambil jalan pintas. Karena Rust adalah bahasa pemrograman sistem, kita bisa memilih tingkat abstraksi yang ingin kita gunakan dan bisa turun ke level yang lebih rendah daripada yang mungkin atau praktis dilakukan di bahasa lain.

Kedua, kita tidak akan menggunakan async dan await di sini. Membangun thread pool saja sudah tantangan yang cukup besar, apalagi kalau ditambah membangun async runtime! Namun, kita akan mencatat bagaimana async dan await mungkin bisa diterapkan pada beberapa masalah yang sama yang akan kita temui di bab ini. Pada akhirnya, seperti yang kita catat di Bab 17, banyak async runtime menggunakan thread pool untuk mengelola pekerjaan mereka.

Oleh karena itu, kita akan menulis HTTP server dan thread pool dasar secara manual supaya kamu bisa mempelajari ide dan teknik umum di balik crate yang mungkin akan kamu gunakan di masa depan.
