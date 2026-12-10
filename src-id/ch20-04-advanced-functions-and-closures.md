## Function dan Closure Tingkat Lanjut

Bagian ini membahas beberapa fitur tingkat lanjut terkait function dan closure, termasuk function pointer dan cara mengembalikan closure.

### Function Pointer

Kita sudah membahas cara mengirim closure ke function; kamu juga bisa mengirim function biasa ke function! Teknik ini berguna ketika kamu ingin mengirim function yang sudah kamu definisikan daripada mendefinisikan closure baru. Function akan di-coerce ke tipe `fn` (dengan huruf _f_ kecil), jangan tertukar dengan trait closure `Fn`. Tipe `fn` disebut _function pointer_. Mengirim function dengan function pointer memungkinkan kamu menggunakan function sebagai argumen untuk function lain.

Sintaks untuk menyatakan bahwa sebuah parameter adalah function pointer mirip dengan sintaks closure, seperti yang ditunjukkan pada Listing 20-28, di mana kita mendefinisikan function `add_one` yang menambahkan 1 ke parameternya. Function `do_twice` menerima dua parameter: sebuah function pointer ke function apa pun yang menerima parameter `i32` dan mengembalikan `i32`, serta satu nilai `i32`. Function `do_twice` memanggil function `f` dua kali, mengirimkan nilai `arg`, lalu menjumlahkan kedua hasil pemanggilan function tersebut. Function `main` memanggil `do_twice` dengan argumen `add_one` dan `5`.

<Listing number="20-28" file-name="src/main.rs" caption="Menggunakan tipe `fn` untuk menerima function pointer sebagai argumen">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-28/src/main.rs}}
```

</Listing>

Kode ini mencetak `The answer is: 12`. Kita menyatakan bahwa parameter `f` di `do_twice` adalah sebuah `fn` yang menerima satu parameter bertipe `i32` dan mengembalikan `i32`. Kita kemudian bisa memanggil `f` di dalam body `do_twice`. Di `main`, kita bisa mengirim nama function `add_one` sebagai argumen pertama ke `do_twice`.

Berbeda dengan closure, `fn` adalah sebuah tipe, bukan trait, jadi kita menyatakan `fn` langsung sebagai tipe parameter daripada mendeklarasikan parameter tipe generic dengan salah satu trait `Fn` sebagai trait bound.

Function pointer mengimplementasikan ketiga trait closure (`Fn`, `FnMut`, dan `FnOnce`), artinya kamu selalu bisa mengirim function pointer sebagai argumen untuk function yang mengharapkan closure. Sebaiknya tulis function menggunakan tipe generic dan salah satu trait closure agar function kamu bisa menerima baik function maupun closure.

Meskipun begitu, salah satu contoh di mana kamu ingin hanya menerima `fn` dan bukan closure adalah ketika berinteraksi dengan kode eksternal yang tidak memiliki closure: function C bisa menerima function sebagai argumen, tetapi C tidak memiliki closure.

Sebagai contoh di mana kamu bisa menggunakan closure yang didefinisikan inline atau function bernama, mari kita lihat penggunaan method `map` yang disediakan oleh trait `Iterator` di standard library. Untuk menggunakan method `map` guna mengubah vector berisi angka menjadi vector berisi string, kita bisa menggunakan closure, seperti pada Listing 20-29.

<Listing number="20-29" caption="Menggunakan closure dengan method `map` untuk mengonversi angka menjadi string">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-29/src/main.rs:here}}
```

</Listing>

Atau kita bisa memberi nama sebuah function sebagai argumen untuk `map` alih-alih closure. Listing 20-30 menunjukkan bagaimana tampilannya.

<Listing number="20-30" caption="Menggunakan function `String::to_string` dengan method `map` untuk mengonversi angka menjadi string">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-30/src/main.rs:here}}
```

</Listing>

Perhatikan bahwa kita harus menggunakan sintaks fully qualified yang kita bahas di bagian [“Advanced Traits”][advanced-traits]<!-- ignore --> karena ada beberapa function yang tersedia dengan nama `to_string`.

Di sini, kita menggunakan function `to_string` yang didefinisikan dalam trait `ToString`, yang telah diimplementasikan oleh standard library untuk tipe apa pun yang mengimplementasikan `Display`.

Ingat kembali dari bagian [“Enum Values”][enum-values]<!-- ignore --> di Bab 6 bahwa nama setiap varian enum yang kita definisikan juga menjadi sebuah initializer function. Kita bisa menggunakan initializer function ini sebagai function pointer yang mengimplementasikan trait closure, yang berarti kita bisa menyatakan initializer function sebagai argumen untuk method yang menerima closure, seperti yang terlihat pada Listing 20-31.

<Listing number="20-31" caption="Menggunakan initializer enum dengan method `map` untuk membuat instance `Status` dari angka">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-31/src/main.rs:here}}
```

</Listing>

Di sini, kita membuat instance `Status::Value` menggunakan setiap nilai `u32` dalam range yang dipanggil oleh `map` dengan menggunakan initializer function dari `Status::Value`. Sebagian orang menyukai gaya ini dan sebagian lagi lebih suka menggunakan closure. Keduanya di-compile menjadi kode yang sama, jadi gunakan gaya mana pun yang lebih jelas bagimu.

### Mengembalikan Closure

Closure direpresentasikan oleh trait, yang berarti kamu tidak bisa mengembalikan closure secara langsung. Dalam sebagian besar kasus di mana kamu mungkin ingin mengembalikan sebuah trait, kamu bisa menggunakan tipe konkret yang mengimplementasikan trait tersebut sebagai return value dari function. Namun, biasanya kamu tidak bisa melakukan itu dengan closure karena closure tidak memiliki tipe konkret yang bisa dikembalikan; sebagai contoh, kamu tidak diperbolehkan menggunakan function pointer `fn` sebagai return type jika closure menangkap nilai apa pun dari scope-nya.

Sebagai gantinya, kamu biasanya akan menggunakan sintaks `impl Trait` yang kita pelajari di Bab 10. Kamu bisa mengembalikan tipe function apa pun, menggunakan `Fn`, `FnOnce`, dan `FnMut`. Sebagai contoh, kode pada Listing 20-32 akan di-compile dengan baik.

<Listing number="20-32" caption="Mengembalikan closure dari sebuah function menggunakan sintaks `impl Trait`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-32/src/lib.rs}}
```

</Listing>

Namun, seperti yang kita catat di bagian [“Inferring and Annotating Closure Types”][closure-types]<!-- ignore --> di Bab 13, setiap closure juga merupakan tipe tersendiri yang berbeda. Jika kamu perlu bekerja dengan beberapa function yang memiliki signature sama tetapi implementasi berbeda, kamu perlu menggunakan trait object untuk mereka. Pertimbangkan apa yang terjadi jika kamu menulis kode seperti yang ditunjukkan pada Listing 20-33.

<Listing file-name="src/main.rs" number="20-33" caption="Membuat `Vec<T>` berisi closure yang didefinisikan oleh function yang mengembalikan tipe `impl Fn`">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-33/src/main.rs}}
```

</Listing>

Di sini kita memiliki dua function, `returns_closure` dan `returns_initialized_closure`, yang keduanya mengembalikan `impl Fn(i32) -> i32`. Perhatikan bahwa closure yang mereka kembalikan berbeda, meskipun keduanya mengimplementasikan tipe yang sama. Jika kita mencoba meng-compile ini, Rust memberi tahu kita bahwa ini tidak akan berhasil:

```text
{{#include ../listings/ch20-advanced-features/listing-20-33/output.txt}}
```

Pesan error memberi tahu kita bahwa setiap kali kita mengembalikan `impl Trait`, Rust membuat sebuah _opaque type_ yang unik, yaitu tipe di mana kita tidak bisa melihat detail dari apa yang Rust konstruksikan untuk kita, juga tidak bisa menebak tipe yang akan dihasilkan Rust untuk kita tulis sendiri. Jadi, meskipun function-function ini mengembalikan closure yang mengimplementasikan trait yang sama, `Fn(i32) -> i32`, opaque type yang dihasilkan Rust untuk masing-masingnya berbeda. (Ini mirip dengan bagaimana Rust menghasilkan tipe konkret yang berbeda untuk async block yang berbeda meskipun keduanya memiliki output type yang sama, seperti yang kita lihat di [“The `Pin` Type and the `Unpin` Trait”][future-types]<!-- ignore --> di Bab 17.) Kita sudah beberapa kali melihat solusi untuk masalah ini: Kita bisa menggunakan trait object, seperti pada Listing 20-34.

<Listing number="20-34" caption="Membuat `Vec<T>` berisi closure yang didefinisikan oleh function yang mengembalikan `Box<dyn Fn>` agar mereka memiliki tipe yang sama">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-34/src/main.rs:here}}
```

</Listing>

Kode ini akan di-compile dengan baik. Untuk lebih lanjut tentang trait object, lihat bagian [“Using Trait Objects To Abstract over Shared Behavior”][trait-objects]<!-- ignore --> di Bab 18.

Selanjutnya, mari kita lihat macro!

[advanced-traits]: ch20-02-advanced-traits.html#advanced-traits
[enum-values]: ch06-01-defining-an-enum.html#enum-values
[closure-types]: ch13-01-closures.html#closure-type-inference-and-annotation
[future-types]: ch17-03-more-futures.html
[trait-objects]: ch18-02-trait-objects.html
