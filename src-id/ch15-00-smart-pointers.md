# Smart Pointers

Sebuah pointer adalah konsep umum untuk sebuah variable yang berisi alamat di memori. Alamat ini merujuk ke, atau "menunjuk pada," data lain. Jenis pointer yang paling umum di Rust adalah reference, yang sudah kamu pelajari di Bab 4. Reference ditandai dengan simbol `&` dan meminjam nilai yang ditunjuknya. Reference tidak punya kemampuan khusus selain merujuk ke data, dan tidak punya overhead.

_Smart pointer_, di sisi lain, adalah struktur data yang berperilaku seperti pointer tetapi juga punya metadata dan kemampuan tambahan. Konsep smart pointer bukan hal unik di Rust: Smart pointer berasal dari C++ dan juga ada di bahasa lain. Rust punya berbagai macam smart pointer yang didefinisikan di standard library yang menyediakan fungsionalitas melebihi yang disediakan oleh reference. Untuk menjelajahi konsep umumnya, kita akan melihat beberapa contoh smart pointer yang berbeda, termasuk tipe smart pointer _reference counting_. Pointer ini memungkinkanmu memberi data beberapa owner dengan melacak jumlah owner dan, ketika tidak ada owner yang tersisa, membersihkan data tersebut.

Di Rust, dengan konsep ownership dan borrowing-nya, ada perbedaan tambahan antara reference dan smart pointer: Meskipun reference hanya meminjam data, dalam banyak kasus smart pointer _memiliki_ data yang ditunjuknya.

Smart pointer biasanya diimplementasikan menggunakan struct. Berbeda dengan struct biasa, smart pointer mengimplementasikan trait `Deref` dan `Drop`. Trait `Deref` memungkinkan sebuah instance dari struct smart pointer berperilaku seperti reference sehingga kamu bisa menulis kodemu agar bekerja dengan reference maupun smart pointer. Trait `Drop` memungkinkanmu menyesuaikan kode yang dijalankan ketika sebuah instance dari smart pointer keluar dari scope. Di bab ini, kita akan membahas kedua trait tersebut dan menunjukkan mengapa keduanya penting untuk smart pointer.

Mengingat bahwa pola smart pointer adalah design pattern umum yang sering digunakan di Rust, bab ini tidak akan membahas setiap smart pointer yang ada. Banyak library punya smart pointer-nya sendiri, dan kamu bahkan bisa menulis milikmu sendiri. Kita akan membahas smart pointer yang paling umum di standard library:

- `Box<T>`, untuk mengalokasikan nilai di heap
- `Rc<T>`, tipe reference counting yang memungkinkan multiple ownership
- `Ref<T>` dan `RefMut<T>`, diakses melalui `RefCell<T>`, sebuah tipe yang menegakkan aturan borrowing saat runtime alih-alih saat compile time

Selain itu, kita akan membahas pola _interior mutability_ di mana sebuah tipe immutable mengekspos API untuk memutasi nilai di dalamnya. Kita juga akan membahas reference cycle: bagaimana siklus tersebut bisa membocorkan memori dan bagaimana mencegahnya.

Mari kita mulai!
