# Pattern dan Pencocokan

Pattern adalah sintaks khusus di Rust untuk mencocokkan struktur tipe data, baik yang kompleks maupun sederhana. Menggunakan pattern bersama ekspresi `match` dan konstruksi lainnya memberimu kontrol lebih besar atas alur kendali sebuah program. Sebuah pattern terdiri dari kombinasi berikut:

- Literal
- Array, enum, struct, atau tuple yang didestrukturisasi
- Variable
- Wildcard
- Placeholder

Beberapa contoh pattern antara lain `x`, `(a, 3)`, dan `Some(Color::Red)`. Dalam konteks di mana pattern valid, komponen-komponen ini mendeskripsikan bentuk data. Program kita kemudian mencocokkan nilai terhadap pattern untuk menentukan apakah data memiliki bentuk yang benar agar bisa melanjutkan menjalankan bagian kode tertentu.

Untuk menggunakan sebuah pattern, kita membandingkannya dengan suatu nilai. Jika pattern cocok dengan nilai tersebut, kita menggunakan bagian-bagian nilai itu di dalam kode kita. Ingat kembali ekspresi `match` di Bab 6 yang menggunakan pattern, seperti contoh mesin penyortir koin. Jika nilai cocok dengan bentuk pattern, kita bisa menggunakan bagian-bagian yang dinamai. Jika tidak cocok, kode yang terkait dengan pattern tersebut tidak akan dijalankan.

Bab ini adalah referensi tentang segala hal yang berkaitan dengan pattern. Kita akan membahas tempat-tempat valid untuk menggunakan pattern, perbedaan antara refutable dan irrefutable pattern, serta berbagai jenis sintaks pattern yang mungkin kamu temui. Di akhir bab ini, kamu akan tahu cara menggunakan pattern untuk mengungkapkan banyak konsep dengan cara yang jelas.
