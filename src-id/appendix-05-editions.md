## Lampiran E: Editions

Di Bab 1, kamu sudah melihat bahwa `cargo new` menambahkan sedikit metadata ke file _Cargo.toml_ kamu tentang sebuah edition. Lampiran ini membahas apa maksudnya!

Bahasa dan compiler Rust punya siklus rilis enam minggu, artinya pengguna mendapatkan aliran fitur baru yang terus-menerus. Bahasa pemrograman lain merilis perubahan besar dengan frekuensi lebih jarang; Rust merilis pembaruan kecil lebih sering. Setelah beberapa waktu, semua perubahan kecil ini akan menumpuk. Tapi dari rilis ke rilis, bisa jadi sulit untuk melihat ke belakang dan berkata, "Wah, antara Rust 1.10 dan Rust 1.31, Rust sudah berubah banyak sekali!"

Kira-kira setiap tiga tahun, tim Rust menghasilkan _edition_ Rust yang baru. Setiap edition menyatukan fitur-fitur yang sudah mendarat ke dalam satu paket yang jelas dengan dokumentasi dan tooling yang sudah diperbarui sepenuhnya. Edition baru dikirim sebagai bagian dari proses rilis enam mingguan yang biasa.

Edition punya tujuan berbeda untuk orang yang berbeda:

- Untuk pengguna Rust aktif, edition baru menyatukan perubahan-perubahan bertahap ke dalam satu paket yang mudah dipahami.
- Untuk yang bukan pengguna, edition baru menjadi sinyal bahwa ada kemajuan besar yang sudah mendarat, yang mungkin membuat Rust layak untuk dilihat lagi.
- Untuk mereka yang mengembangkan Rust, edition baru menyediakan titik temu untuk proyek secara keseluruhan.

Saat buku ini ditulis, ada empat edition Rust yang tersedia: Rust 2015, Rust 2018, Rust 2021, dan Rust 2024. Buku ini ditulis menggunakan idiom edition Rust 2024.

Key `edition` di _Cargo.toml_ menunjukkan edition mana yang harus dipakai compiler untuk kodemu. Kalau key tersebut tidak ada, Rust menggunakan `2015` sebagai nilai edition demi alasan kompatibilitas ke belakang.

Setiap proyek bisa memilih untuk memakai edition selain edition default 2015. Edition bisa berisi perubahan yang tidak kompatibel, seperti menyertakan keyword baru yang bertentangan dengan identifier di kode. Namun, kecuali kamu memilih untuk memakai perubahan tersebut, kodemu akan tetap compile bahkan saat kamu meningkatkan versi compiler Rust yang kamu gunakan.

Semua versi compiler Rust mendukung edition apa pun yang ada sebelum rilis compiler tersebut, dan mereka bisa me-link crate dari edition mana pun yang didukung bersama-sama. Perubahan edition hanya memengaruhi cara compiler awalnya mem-parsing kode. Jadi, kalau kamu menggunakan Rust 2015 dan salah satu dependency-mu menggunakan Rust 2018, proyekmu akan compile dan bisa menggunakan dependency tersebut. Situasi sebaliknya, di mana proyekmu menggunakan Rust 2018 dan sebuah dependency menggunakan Rust 2015, juga berjalan.

Supaya jelas: Sebagian besar fitur akan tersedia di semua edition. Developer yang menggunakan edition Rust mana pun akan terus melihat peningkatan seiring rilis stabil baru dibuat. Namun, dalam beberapa kasus, terutama saat keyword baru ditambahkan, beberapa fitur baru mungkin hanya tersedia di edition yang lebih baru. Kamu perlu berpindah edition kalau ingin memanfaatkan fitur-fitur tersebut.

Untuk detail lebih lanjut, lihat [_The Rust Edition Guide_][edition-guide]. Ini adalah buku lengkap yang menjabarkan perbedaan antar edition dan menjelaskan cara otomatis meningkatkan kodemu ke edition baru melalui `cargo fix`.

[edition-guide]: https://doc.rust-lang.org/stable/edition-guide
