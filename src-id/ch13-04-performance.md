<!-- Old headings. Do not remove or links may break. -->

<a id="comparing-performance-loops-vs-iterators"></a>

## Performa pada Loop vs. Iterator

Untuk menentukan apakah kamu mau pakai loop atau iterator, kamu perlu tahu
implementasi mana yang lebih cepat: versi fungsi `search` dengan `for` loop
eksplisit atau versi dengan iterator.

Kita menjalankan benchmark dengan memuat seluruh isi _The Adventures of
Sherlock Holmes_ karya Sir Arthur Conan Doyle ke dalam sebuah `String` dan
mencari kata _the_ di dalamnya. Berikut hasil benchmark pada versi `search`
yang memakai `for` loop dan versi yang memakai iterator:

```text
test bench_search_for  ... bench:  19,620,300 ns/iter (+/- 915,700)
test bench_search_iter ... bench:  19,234,900 ns/iter (+/- 657,200)
```

Kedua implementasi punya performa yang mirip! Kita nggak akan menjelaskan kode
benchmark-nya di sini karena tujuannya bukan membuktikan bahwa kedua versi itu
setara, melainkan supaya dapat gambaran umum bagaimana kedua implementasi ini
dibandingkan dari sisi performa.

Untuk benchmark yang lebih menyeluruh, kamu sebaiknya mencoba berbagai teks
dengan berbagai ukuran sebagai `contents`, kata-kata berbeda dan kata dengan
panjang berbeda sebagai `query`, serta segala macam variasi lainnya. Intinya
begini: iterator, walaupun merupakan abstraksi tingkat tinggi, tetap di-compile
menjadi kode yang kurang lebih sama seperti kalau kamu menulis kode tingkat
rendah itu sendiri. Iterator adalah salah satu _zero-cost abstractions_ milik
Rust, maksudnya memakai abstraksi ini tidak menambah overhead runtime sama
sekali. Ini mirip dengan bagaimana Bjarne Stroustrup, perancang dan
implementor awal C++, mendefinisikan zero-overhead dalam presentasi keynote
ETAPS 2012-nya "Foundations of C++":

> Secara umum, implementasi C++ mengikuti prinsip zero-overhead: Apa yang
> tidak kamu pakai, tidak kamu bayar. Lebih jauh lagi: Apa yang kamu pakai,
> tidak bisa kamu tulis dengan kode tangan yang lebih baik.

Dalam banyak kasus, kode Rust yang memakai iterator di-compile menjadi assembly
yang sama dengan yang akan kamu tulis sendiri dengan tangan. Optimasi seperti
loop unrolling dan penghapusan bounds checking pada akses array ikut diterapkan
dan membuat kode hasilnya sangat efisien. Sekarang kamu sudah tahu ini, jadi
kamu bisa memakai iterator dan closure tanpa takut! Keduanya membuat kode
terlihat seperti tingkat tinggi, tapi tidak menimbulkan penalti performa
runtime karenanya.

## Ringkasan

Closure dan iterator adalah fitur Rust yang terinspirasi ide-ide bahasa
pemrograman fungsional. Keduanya berkontribusi pada kemampuan Rust untuk
mengekspresikan ide tingkat tinggi dengan jelas pada performa tingkat rendah.
Implementasi closure dan iterator dibuat sedemikian rupa sehingga performa
runtime tidak terpengaruh. Ini adalah bagian dari tujuan Rust untuk berusaha
menyediakan zero-cost abstractions.

Sekarang setelah kita meningkatkan ekspresivitas proyek I/O kita, mari kita
lihat beberapa fitur `cargo` lainnya yang akan membantu kita membagikan
proyek ini ke dunia.
