# Collections yang Umum

Standard library Rust menyertakan sejumlah struktur data yang sangat berguna yang disebut _collections_. Sebagian besar tipe data lain merepresentasikan satu nilai tertentu, tetapi collections bisa berisi banyak nilai. Berbeda dengan tipe array dan tuple bawaan, data yang ditunjuk oleh collections ini disimpan di heap, yang berarti jumlah datanya tidak perlu diketahui saat compile time dan bisa bertambah atau berkurang saat program berjalan. Setiap jenis collection punya kemampuan dan biaya yang berbeda, dan memilih yang tepat untuk situasi kamu saat ini adalah keterampilan yang akan kamu kembangkan seiring waktu. Di bab ini, kita akan membahas tiga collection yang sangat sering digunakan dalam program Rust:

- Sebuah _vector_ memungkinkan kamu menyimpan sejumlah nilai dengan jumlah yang bisa berubah, berdampingan satu sama lain.
- Sebuah _string_ adalah collection dari karakter. Kita sudah menyebut tipe `String` sebelumnya, tetapi di bab ini, kita akan membahasnya secara mendalam.
- Sebuah _hash map_ memungkinkan kamu mengasosiasikan sebuah nilai dengan key tertentu. Ini adalah implementasi khusus dari struktur data yang lebih umum yang disebut _map_.

Untuk mempelajari jenis collection lain yang disediakan oleh standard library, lihat [dokumentasinya][collections].

Kita akan membahas cara membuat dan memperbarui vector, string, dan hash map, serta apa yang membuat masing-masingnya istimewa.

[collections]: ../std/collections/index.html
