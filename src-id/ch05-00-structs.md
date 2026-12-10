# Menggunakan Struct untuk Menata Data yang Saling Terkait

Sebuah _struct_, atau _structure_, adalah tipe data kustom yang memungkinkan kita mengemas dan memberi nama beberapa nilai terkait yang membentuk satu kelompok yang bermakna. Kalau kamu sudah familiar dengan bahasa berorientasi objek, struct itu mirip dengan atribut data pada sebuah objek. Di bab ini, kita akan membandingkan dan mengontraskan tuple dengan struct untuk membangun pemahaman yang sudah kamu miliki dan menunjukkan kapan struct menjadi cara yang lebih baik untuk mengelompokkan data.

Kita akan menunjukkan cara mendefinisikan dan membuat instance struct. Kita akan membahas cara mendefinisikan associated function, terutama jenis associated function yang disebut _method_, untuk menentukan perilaku yang terkait dengan sebuah tipe struct. Struct dan enum (dibahas di Bab 6) adalah blok bangunan untuk membuat tipe baru dalam domain programmu agar bisa memanfaatkan sepenuhnya pengecekan tipe saat compile di Rust.
