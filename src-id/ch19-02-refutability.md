## Refutability: Apakah Sebuah Pattern Bisa Gagal Cocok

Pattern hadir dalam dua bentuk: refutable dan irrefutable. Pattern yang akan cocok untuk nilai apa pun yang diberikan bersifat _irrefutable_. Contohnya adalah `x` pada statement `let x = 5;` karena `x` cocok dengan apa pun dan karenanya tidak mungkin gagal cocok. Pattern yang bisa gagal cocok untuk suatu nilai tertentu bersifat _refutable_. Contohnya adalah `Some(x)` pada expression `if let Some(x) = a_value` karena jika nilai pada variable `a_value` adalah `None` dan bukan `Some`, pattern `Some(x)` tidak akan cocok.

Parameter function, statement `let`, dan loop `for` hanya bisa menerima pattern irrefutable karena program tidak bisa melakukan hal yang berarti ketika nilai tidak cocok. Expression `if let` dan `while let` serta statement `let...else` menerima pattern refutable maupun irrefutable, tetapi compiler memberi peringatan terhadap pattern irrefutable karena, menurut definisinya, pattern tersebut dimaksudkan untuk menangani kemungkinan kegagalan: Fungsi dari sebuah conditional terletak pada kemampuannya untuk berperilaku berbeda bergantung pada berhasil atau gagalnya pencocokan.

Secara umum, kamu tidak perlu khawatir tentang perbedaan antara pattern refutable dan irrefutable; namun, kamu perlu memahami konsep refutability agar bisa merespons ketika melihatnya di pesan error. Dalam kasus tersebut, kamu perlu mengubah pattern-nya atau konstruk yang kamu gunakan bersama pattern tersebut, bergantung pada perilaku kode yang diinginkan.

Mari kita lihat contoh apa yang terjadi ketika kita mencoba menggunakan pattern refutable di tempat Rust mengharuskan pattern irrefutable dan sebaliknya. Listing 19-8 menunjukkan statement `let`, tetapi untuk pattern-nya, kita menentukan `Some(x)`, sebuah pattern refutable. Seperti yang mungkin kamu duga, kode ini tidak akan compile.

<Listing number="19-8" caption="Mencoba menggunakan pattern refutable dengan `let`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-08/src/main.rs:here}}
```

</Listing>

Jika `some_option_value` bernilai `None`, ia akan gagal cocok dengan pattern `Some(x)`, yang berarti pattern tersebut refutable. Namun, statement `let` hanya bisa menerima pattern irrefutable karena tidak ada hal valid yang bisa dilakukan kode dengan nilai `None`. Saat compile time, Rust akan mengeluh bahwa kita mencoba menggunakan pattern refutable di tempat yang mengharuskan pattern irrefutable:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-08/output.txt}}
```

Karena kita tidak mencakup (dan tidak bisa mencakup!) setiap nilai valid dengan pattern `Some(x)`, Rust dengan tepat menghasilkan compiler error.

Jika kita memiliki pattern refutable di tempat yang membutuhkan pattern irrefutable, kita bisa memperbaikinya dengan mengubah kode yang menggunakan pattern tersebut: Alih-alih menggunakan `let`, kita bisa menggunakan `let...else`. Kemudian, jika pattern tidak cocok, kode di dalam kurung kurawal akan menangani nilai tersebut. Listing 19-9 menunjukkan cara memperbaiki kode pada Listing 19-8.

<Listing number="19-9" caption="Menggunakan `let...else` dan sebuah block dengan pattern refutable alih-alih `let`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-09/src/main.rs:here}}
```

</Listing>

Kita telah memberi jalan keluar untuk kode tersebut! Kode ini sepenuhnya valid, meskipun artinya kita tidak bisa menggunakan pattern irrefutable tanpa menerima peringatan. Jika kita memberi `let...else` sebuah pattern yang akan selalu cocok, seperti `x`, seperti yang ditunjukkan pada Listing 19-10, compiler akan memberi peringatan.

<Listing number="19-10" caption="Mencoba menggunakan pattern irrefutable dengan `let...else`">

```rust
{{#rustdoc_include ../listings/ch19-patterns-and-matching/listing-19-10/src/main.rs:here}}
```

</Listing>

Rust mengeluh bahwa tidak masuk akal menggunakan `let...else` dengan pattern irrefutable karena bagian `else` tidak akan pernah tercapai:

```console
{{#include ../listings/ch19-patterns-and-matching/listing-19-10/output.txt}}
```

Karena alasan ini, match arm harus menggunakan pattern refutable, kecuali arm terakhir, yang seharusnya mencocokkan nilai apa pun yang tersisa dengan pattern irrefutable. Rust mengizinkan kita menggunakan pattern irrefutable dalam `match` dengan hanya satu arm, tetapi sintaks ini tidak terlalu berguna dan bisa diganti dengan statement `let` yang lebih sederhana.

Sekarang kamu sudah tahu di mana pattern digunakan dan perbedaan antara pattern refutable dan irrefutable, mari kita bahas semua sintaks yang bisa kita gunakan untuk membuat pattern.
