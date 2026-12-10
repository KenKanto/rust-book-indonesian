## Lampiran C: Trait yang Bisa Diturunkan (Derivable Traits)

Di berbagai tempat dalam buku ini, kita telah membahas atribut `derive`, yang bisa kamu terapkan pada definisi struct atau enum. Atribut `derive` menghasilkan kode yang akan mengimplementasikan sebuah trait dengan implementasi default-nya sendiri pada tipe yang kamu beri anotasi dengan sintaks `derive`.

Di lampiran ini, kita menyediakan referensi semua trait di standard library yang bisa kamu gunakan dengan `derive`. Setiap bagian mencakup:

- Operator dan method apa saja yang akan diaktifkan dengan menurunkan trait ini
- Apa yang dilakukan oleh implementasi trait yang disediakan oleh `derive`
- Apa makna mengimplementasikan trait ini terhadap sebuah tipe
- Kondisi di mana kamu diperbolehkan atau tidak diperbolehkan mengimplementasikan trait ini
- Contoh operasi yang membutuhkan trait ini

Jika kamu menginginkan perilaku yang berbeda dari yang disediakan oleh atribut `derive`, lihat [dokumentasi standard library](../std/index.html)<!-- ignore -->
untuk setiap trait guna mengetahui detail cara mengimplementasikannya secara manual.

Trait yang tercantum di sini adalah satu-satunya trait yang didefinisikan oleh standard library yang bisa diimplementasikan pada tipe-tipe kamu menggunakan `derive`. Trait lain yang didefinisikan di standard library tidak memiliki perilaku default yang masuk akal, jadi terserah kamu untuk mengimplementasikannya dengan cara yang masuk akal sesuai dengan apa yang ingin kamu capai.

Contoh trait yang tidak bisa diturunkan adalah `Display`, yang menangani formatting untuk pengguna akhir. Kamu harus selalu mempertimbangkan cara yang tepat untuk menampilkan sebuah tipe kepada pengguna akhir. Bagian mana dari tipe yang boleh dilihat oleh pengguna akhir? Bagian mana yang mereka anggap relevan? Format data seperti apa yang paling relevan bagi mereka? Compiler Rust tidak memiliki wawasan ini, jadi ia tidak bisa menyediakan perilaku default yang tepat untukmu.

Daftar trait yang bisa diturunkan yang disediakan di lampiran ini tidak lengkap: Library bisa mengimplementasikan `derive` untuk trait mereka sendiri, sehingga daftar trait yang bisa kamu gunakan dengan `derive` benar-benar terbuka. Mengimplementasikan `derive` melibatkan penggunaan procedural macro, yang dibahas di bagian [“Custom `derive`
Macros”][custom-derive-macros]<!-- ignore --> di Bab 20.

### `Debug` untuk Output Programmer

Trait `Debug` mengaktifkan debug formatting dalam format string, yang kamu tunjukkan dengan menambahkan `:?` di dalam placeholder `{}`.

Trait `Debug` memungkinkan kamu mencetak instance dari sebuah tipe untuk keperluan debugging, sehingga kamu dan programmer lain yang menggunakan tipe kamu bisa memeriksa sebuah instance pada titik tertentu dalam eksekusi program.

Trait `Debug` dibutuhkan, misalnya, dalam penggunaan macro `assert_eq!`. Macro ini mencetak nilai dari instance yang diberikan sebagai argumen jika asersi kesetaraan gagal, sehingga programmer bisa melihat mengapa kedua instance tersebut tidak sama.

### `PartialEq` dan `Eq` untuk Perbandingan Kesetaraan

Trait `PartialEq` memungkinkan kamu membandingkan instance dari sebuah tipe untuk memeriksa kesetaraan dan mengaktifkan penggunaan operator `==` dan `!=`.

Menurunkan `PartialEq` mengimplementasikan method `eq`. Ketika `PartialEq` diturunkan pada struct, dua instance dianggap sama hanya jika _semua_ field-nya sama, dan instance dianggap tidak sama jika _ada_ field yang tidak sama. Ketika diturunkan pada enum, setiap varian sama dengan dirinya sendiri dan tidak sama dengan varian lainnya.

Trait `PartialEq` dibutuhkan, misalnya, dalam penggunaan macro `assert_eq!`, yang perlu bisa membandingkan dua instance dari sebuah tipe untuk kesetaraan.

Trait `Eq` tidak memiliki method. Tujuannya adalah untuk menandakan bahwa untuk setiap nilai dari tipe yang diberi anotasi, nilai tersebut sama dengan dirinya sendiri. Trait `Eq` hanya bisa diterapkan pada tipe yang juga mengimplementasikan `PartialEq`, meskipun tidak semua tipe yang mengimplementasikan `PartialEq` bisa mengimplementasikan `Eq`. Salah satu contohnya adalah tipe bilangan floating-point: Implementasi bilangan floating-point menyatakan bahwa dua instance dari nilai not-a-number (`NaN`) tidak sama satu sama lain.

Contoh kapan `Eq` dibutuhkan adalah untuk key dalam sebuah `HashMap<K, V>` sehingga `HashMap<K, V>` bisa menentukan apakah dua key itu sama.

### `PartialOrd` dan `Ord` untuk Perbandingan Urutan

Trait `PartialOrd` memungkinkan kamu membandingkan instance dari sebuah tipe untuk keperluan pengurutan. Tipe yang mengimplementasikan `PartialOrd` bisa digunakan dengan operator `<`, `>`, `<=`, dan `>=`. Kamu hanya bisa menerapkan trait `PartialOrd` pada tipe yang juga mengimplementasikan `PartialEq`.

Menurunkan `PartialOrd` mengimplementasikan method `partial_cmp`, yang mengembalikan `Option<Ordering>` yang akan bernilai `None` ketika nilai yang diberikan tidak menghasilkan urutan. Contoh nilai yang tidak menghasilkan urutan, meskipun sebagian besar nilai dari tipe tersebut bisa dibandingkan, adalah nilai floating point `NaN`. Memanggil `partial_cmp` dengan bilangan floating-point apa pun dan nilai floating-point `NaN` akan mengembalikan `None`.

Ketika diturunkan pada struct, `PartialOrd` membandingkan dua instance dengan membandingkan nilai di setiap field sesuai urutan kemunculan field tersebut dalam definisi struct. Ketika diturunkan pada enum, varian enum yang dideklarasikan lebih awal dalam definisi enum dianggap lebih kecil daripada varian yang tercantum setelahnya.

Trait `PartialOrd` dibutuhkan, misalnya, untuk method `gen_range` dari crate `rand` yang menghasilkan nilai acak dalam rentang yang ditentukan oleh sebuah range expression.

Trait `Ord` memungkinkan kamu mengetahui bahwa untuk dua nilai apa pun dari tipe yang diberi anotasi, akan ada urutan yang valid. Trait `Ord` mengimplementasikan method `cmp`, yang mengembalikan `Ordering` alih-alih `Option<Ordering>` karena urutan yang valid akan selalu mungkin. Kamu hanya bisa menerapkan trait `Ord` pada tipe yang juga mengimplementasikan `PartialOrd` dan `Eq` (dan `Eq` membutuhkan `PartialEq`). Ketika diturunkan pada struct dan enum, `cmp` berperilaku sama seperti implementasi turunan untuk `partial_cmp` pada `PartialOrd`.

Contoh kapan `Ord` dibutuhkan adalah ketika menyimpan nilai dalam sebuah `BTreeSet<T>`, struktur data yang menyimpan data berdasarkan urutan pengurutan nilai.

### `Clone` dan `Copy` untuk Menduplikasi Nilai

Trait `Clone` memungkinkan kamu secara eksplisit membuat salinan mendalam (deep copy) dari sebuah nilai, dan proses duplikasi tersebut mungkin melibatkan eksekusi kode arbitrer dan penyalinan data heap. Lihat bagian [“Variables and Data Interacting with
Clone”][variables-and-data-interacting-with-clone]<!-- ignore --> di Bab 4 untuk informasi lebih lanjut tentang `Clone`.

Menurunkan `Clone` mengimplementasikan method `clone`, yang ketika diimplementasikan untuk keseluruhan tipe, memanggil `clone` pada setiap bagian dari tipe tersebut. Ini berarti semua field atau nilai dalam tipe tersebut juga harus mengimplementasikan `Clone` untuk menurunkan `Clone`.

Contoh kapan `Clone` dibutuhkan adalah ketika memanggil method `to_vec` pada sebuah slice. Slice tidak memiliki instance tipe yang dikandungnya, tetapi vector yang dikembalikan dari `to_vec` perlu memiliki instance-nya, jadi `to_vec` memanggil `clone` pada setiap item. Dengan demikian, tipe yang disimpan dalam slice harus mengimplementasikan `Clone`.

Trait `Copy` memungkinkan kamu menduplikasi sebuah nilai hanya dengan menyalin bit yang tersimpan di stack; tidak diperlukan kode arbitrer. Lihat bagian [“Stack-Only Data:
Copy”][stack-only-data-copy]<!-- ignore --> di Bab 4 untuk informasi lebih lanjut tentang `Copy`.

Trait `Copy` tidak mendefinisikan method apa pun untuk mencegah programmer melakukan overloading pada method tersebut dan melanggar asumsi bahwa tidak ada kode arbitrer yang dijalankan. Dengan begitu, semua programmer bisa berasumsi bahwa menyalin sebuah nilai akan sangat cepat.

Kamu bisa menurunkan `Copy` pada tipe apa pun yang semua bagiannya mengimplementasikan `Copy`. Tipe yang mengimplementasikan `Copy` juga harus mengimplementasikan `Clone` karena tipe yang mengimplementasikan `Copy` memiliki implementasi `Clone` yang trivial yang melakukan tugas yang sama dengan `Copy`.

Trait `Copy` jarang dibutuhkan; tipe yang mengimplementasikan `Copy` memiliki optimasi yang tersedia, artinya kamu tidak perlu memanggil `clone`, yang membuat kode lebih ringkas.

Segala hal yang mungkin dilakukan dengan `Copy` juga bisa kamu capai dengan `Clone`, tetapi kodenya mungkin lebih lambat atau harus menggunakan `clone` di beberapa tempat.

### `Hash` untuk Memetakan Nilai ke Nilai Berukuran Tetap

Trait `Hash` memungkinkan kamu mengambil instance dari sebuah tipe berukuran arbitrer dan memetakan instance tersebut ke nilai berukuran tetap menggunakan fungsi hash. Menurunkan `Hash` mengimplementasikan method `hash`. Implementasi turunan dari method `hash` menggabungkan hasil pemanggilan `hash` pada setiap bagian dari tipe, artinya semua field atau nilai juga harus mengimplementasikan `Hash` untuk menurunkan `Hash`.

Contoh kapan `Hash` dibutuhkan adalah dalam menyimpan key dalam sebuah `HashMap<K, V>` untuk menyimpan data secara efisien.

### `Default` untuk Nilai Default

Trait `Default` memungkinkan kamu membuat nilai default untuk sebuah tipe. Menurunkan `Default` mengimplementasikan fungsi `default`. Implementasi turunan dari fungsi `default` memanggil fungsi `default` pada setiap bagian dari tipe, artinya semua field atau nilai dalam tipe tersebut juga harus mengimplementasikan `Default` untuk menurunkan `Default`.

Fungsi `Default::default` umumnya digunakan bersamaan dengan struct update syntax yang dibahas di bagian [“Creating Instances from Other Instances with
Struct Update
Syntax”][creating-instances-from-other-instances-with-struct-update-syntax]<!--
ignore --> di Bab 5. Kamu bisa menyesuaikan beberapa field dari sebuah struct lalu menetapkan dan menggunakan nilai default untuk field lainnya dengan menggunakan `..Default::default()`.

Trait `Default` dibutuhkan ketika kamu menggunakan method `unwrap_or_default` pada instance `Option<T>`, misalnya. Jika `Option<T>` bernilai `None`, method `unwrap_or_default` akan mengembalikan hasil dari `Default::default` untuk tipe `T` yang disimpan dalam `Option<T>`.

[creating-instances-from-other-instances-with-struct-update-syntax]: ch05-01-defining-structs.html#creating-instances-from-other-instances-with-struct-update-syntax
[stack-only-data-copy]: ch04-01-what-is-ownership.html#stack-only-data-copy
[variables-and-data-interacting-with-clone]: ch04-01-what-is-ownership.html#variables-and-data-interacting-with-clone
[custom-derive-macros]: ch20-05-macros.html#custom-derive-macros
