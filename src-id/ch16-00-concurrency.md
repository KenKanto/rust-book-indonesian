# Fearless Concurrency

Menangani pemrograman konkuren secara aman dan efisien adalah salah satu tujuan utama Rust. _Concurrent programming_, di mana bagian-bagian berbeda dari sebuah program dieksekusi secara independen, dan _parallel programming_, di mana bagian-bagian berbeda dari sebuah program dieksekusi pada waktu yang sama, menjadi semakin penting seiring semakin banyak komputer memanfaatkan prosesor gandanya. Secara historis, pemrograman dalam konteks ini sulit dan rawan error. Rust berharap bisa mengubah itu.

Awalnya, tim Rust berpikir bahwa memastikan memory safety dan mencegah masalah konkurensi adalah dua tantangan terpisah yang harus diselesaikan dengan metode berbeda. Seiring waktu, tim menemukan bahwa ownership dan type system adalah sekumpulan alat yang ampuh untuk membantu mengelola memory safety _dan_ masalah konkurensi! Dengan memanfaatkan ownership dan type checking, banyak error konkurensi menjadi compile-time error di Rust alih-alih runtime error. Karena itu, alih-alih membuatmu menghabiskan banyak waktu mencoba mereproduksi situasi persis ketika bug konkurensi runtime terjadi, kode yang salah akan menolak untuk di-compile dan menampilkan error yang menjelaskan masalahnya. Hasilnya, kamu bisa memperbaiki kodemu saat kamu sedang mengerjakannya alih-alih berpotensi setelah kode itu dikirim ke produksi. Kami menjuluki aspek Rust ini _fearless concurrency_. Fearless concurrency memungkinkanmu menulis kode yang bebas dari bug tersembunyi dan mudah di-refactor tanpa memunculkan bug baru.

> Catatan: Demi kesederhanaan, kita akan menyebut banyak masalah sebagai
> _concurrent_ alih-alih lebih tepatnya mengatakan _concurrent dan/atau
> parallel_. Untuk bab ini, tolong secara mental gantikan _concurrent dan/atau
> parallel_ setiap kali kita menggunakan _concurrent_. Di bab berikutnya, di mana
> perbedaannya lebih penting, kita akan lebih spesifik.

Banyak bahasa bersikap dogmatis tentang solusi yang mereka tawarkan untuk menangani masalah konkuren. Misalnya, Erlang memiliki fungsionalitas elegan untuk konkurensi message-passing tetapi hanya punya cara yang tidak jelas untuk berbagi state antar thread. Mendukung hanya sebagian dari solusi yang mungkin adalah strategi yang wajar untuk bahasa tingkat tinggi karena bahasa tingkat tinggi menjanjikan manfaat dari menyerahkan sebagian kontrol untuk mendapatkan abstraksi. Namun, bahasa tingkat rendah diharapkan menyediakan solusi dengan performa terbaik dalam situasi apa pun dan memiliki lebih sedikit abstraksi terhadap hardware. Karena itu, Rust menawarkan berbagai alat untuk memodelkan masalah dengan cara apa pun yang sesuai untuk situasi dan kebutuhanmu.

Berikut adalah topik-topik yang akan kita bahas di bab ini:

- Cara membuat thread untuk menjalankan beberapa bagian kode pada waktu yang sama
- Konkurensi _message-passing_, di mana channel mengirim pesan antar thread
- Konkurensi _shared-state_, di mana beberapa thread memiliki akses ke suatu bagian
  data
- Trait `Sync` dan `Send`, yang memperluas jaminan konkurensi Rust ke
  tipe yang didefinisikan pengguna maupun tipe yang disediakan oleh standard library
