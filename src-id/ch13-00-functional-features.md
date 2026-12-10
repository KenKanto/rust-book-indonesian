# Fitur Bahasa Fungsional: Iterator dan Closure

Desain Rust terinspirasi dari banyak bahasa dan teknik yang sudah ada, dan salah satu pengaruh yang signifikan adalah _functional programming_ (pemrograman fungsional). Pemrograman dengan gaya fungsional sering kali melibatkan penggunaan function sebagai nilai, misalnya dengan mengopernya sebagai argumen, mengembalikannya dari function lain, menetapkannya ke variable untuk dieksekusi nanti, dan sebagainya.

Di bab ini, kita tidak akan memperdebatkan apa itu pemrograman fungsional atau bukan, melainkan akan membahas beberapa fitur Rust yang mirip dengan fitur di banyak bahasa yang sering disebut fungsional.

Lebih spesifiknya, kita akan membahas:

- _Closure_, sebuah konstruksi mirip function yang bisa kamu simpan di dalam variable
- _Iterator_, cara untuk memproses serangkaian elemen
- Cara menggunakan closure dan iterator untuk memperbaiki proyek I/O di Bab 12
- Performa closure dan iterator (spoiler: mereka lebih cepat dari yang mungkin kamu duga!)

Kita sudah membahas beberapa fitur Rust lainnya, seperti pattern matching dan enum, yang juga terpengaruh oleh gaya fungsional. Karena menguasai closure dan iterator adalah bagian penting dalam menulis kode Rust yang cepat dan idiomatik, kita akan mendedikasikan seluruh bab ini untuk membahasnya.
