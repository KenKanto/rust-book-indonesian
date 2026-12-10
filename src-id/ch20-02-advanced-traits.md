## Trait Tingkat Lanjut

Kita pertama kali membahas trait di bagian [“Mendefinisikan Perilaku Bersama dengan
Trait”][traits]<!-- ignore --> di Bab 10, tapi kita belum membahas
detail yang lebih lanjut. Sekarang kamu sudah tahu lebih banyak tentang Rust, kita bisa masuk
ke hal-hal yang lebih mendalam.

<!-- Old headings. Do not remove or links may break. -->

<a id="specifying-placeholder-types-in-trait-definitions-with-associated-types"></a>
<a id="associated-types"></a>

### Mendefinisikan Trait dengan Associated Type

_Associated type_ menghubungkan sebuah placeholder tipe dengan sebuah trait sedemikian rupa sehingga definisi
method trait bisa menggunakan placeholder tipe ini di signature-nya. Implementor sebuah trait
akan menentukan tipe konkret yang akan digunakan sebagai ganti
placeholder tipe untuk implementasi tertentu tersebut. Dengan begitu, kita bisa mendefinisikan
trait yang menggunakan beberapa tipe tanpa perlu tahu persis tipe apa itu
sampai trait tersebut diimplementasikan.

Kita sudah menjelaskan sebagian besar fitur lanjutan di bab ini sebagai sesuatu yang jarang
dibutuhkan. Associated type ada di tengah-tengah: Fitur ini digunakan lebih jarang
daripada fitur-fitur yang dijelaskan di sisa buku ini tapi lebih umum daripada banyak
fitur lain yang dibahas di bab ini.

Salah satu contoh trait dengan associated type adalah trait `Iterator` yang
disediakan oleh standard library. Associated type-nya bernama `Item` dan mewakili
tipe nilai yang diiterasi oleh tipe yang mengimplementasikan trait `Iterator`. Definisi trait `Iterator` adalah seperti yang ditunjukkan di Listing
20-13.

<Listing number="20-13" caption="Definisi trait `Iterator` yang memiliki associated type `Item`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-13/src/lib.rs}}
```

</Listing>

Tipe `Item` adalah sebuah placeholder, dan definisi method `next` menunjukkan bahwa
method tersebut akan mengembalikan nilai bertipe `Option<Self::Item>`. Implementor trait
`Iterator` akan menentukan tipe konkret untuk `Item`, dan method `next`
akan mengembalikan sebuah `Option` yang berisi nilai bertipe konkret tersebut.

Associated type mungkin terlihat mirip dengan konsep generic, karena yang terakhir memungkinkan kita mendefinisikan
sebuah function tanpa menentukan tipe apa yang bisa ditanganinya. Untuk memeriksa perbedaan antara kedua konsep tersebut, kita akan melihat
implementasi trait `Iterator` pada tipe bernama `Counter` yang menentukan
tipe `Item` adalah `u32`:

<Listing file-name="src/lib.rs">

```rust,ignore
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-22-iterator-on-counter/src/lib.rs:ch19}}
```

</Listing>

Sintaks ini terlihat sebanding dengan sintaks generic. Jadi, kenapa tidak langsung mendefinisikan
trait `Iterator` dengan generic, seperti yang ditunjukkan di Listing 20-14?

<Listing number="20-14" caption="Definisi hipotetis trait `Iterator` menggunakan generic">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-14/src/lib.rs}}
```

</Listing>

Perbedaannya adalah saat menggunakan generic, seperti di Listing 20-14, kita harus
menganotasi tipe di setiap implementasi; karena kita juga bisa mengimplementasikan
`Iterator<String> for Counter` atau tipe lain apa pun, kita bisa memiliki beberapa
implementasi `Iterator` untuk `Counter`. Dengan kata lain, saat sebuah trait memiliki
parameter generic, trait tersebut bisa diimplementasikan untuk sebuah tipe beberapa kali, mengubah
tipe konkret dari parameter generic tersebut setiap kali. Saat kita menggunakan
method `next` pada `Counter`, kita harus memberikan anotasi tipe
untuk menunjukkan implementasi `Iterator` mana yang ingin kita gunakan.

Dengan associated type, kita tidak perlu menganotasi tipe, karena kita tidak bisa
mengimplementasikan sebuah trait pada sebuah tipe lebih dari sekali. Di Listing 20-13 dengan
definisi yang menggunakan associated type, kita bisa memilih tipe `Item`
hanya sekali karena hanya bisa ada satu `impl Iterator for Counter`. Kita
tidak perlu menentukan bahwa kita ingin iterator dari nilai `u32` di setiap tempat kita
memanggil `next` pada `Counter`.

Associated type juga menjadi bagian dari kontrak trait: Implementor
trait harus menyediakan sebuah tipe untuk menggantikan placeholder associated type.
Associated type sering kali memiliki nama yang mendeskripsikan bagaimana tipe tersebut akan digunakan,
dan mendokumentasikan associated type di dokumentasi API adalah praktik yang baik.

<!-- Old headings. Do not remove or links may break. -->

<a id="default-generic-type-parameters-and-operator-overloading"></a>

### Menggunakan Default Generic Parameter dan Operator Overloading

Saat kita menggunakan parameter generic, kita bisa menentukan tipe konkret default untuk
tipe generic tersebut. Ini menghilangkan kebutuhan bagi implementor trait untuk
menentukan tipe konkret jika tipe default-nya cocok. Kamu menentukan tipe default
saat mendeklarasikan tipe generic dengan sintaks `<PlaceholderType=ConcreteType>`.

Contoh bagus dari situasi di mana teknik ini berguna adalah _operator
overloading_, di mana kamu menyesuaikan perilaku sebuah operator (seperti `+`)
dalam situasi tertentu.

Rust tidak mengizinkan kamu membuat operator sendiri atau melakukan overload pada operator sembarangan.
Tapi kamu bisa melakukan overload pada operasi dan trait terkait yang terdaftar
di `std::ops` dengan mengimplementasikan trait yang berhubungan dengan operator tersebut. Sebagai
contoh, di Listing 20-15, kita melakukan overload operator `+` untuk menjumlahkan dua instance
`Point`. Kita melakukannya dengan mengimplementasikan trait `Add` pada
struct `Point`.

<Listing number="20-15" file-name="src/main.rs" caption="Mengimplementasikan trait `Add` untuk melakukan overload operator `+` pada instance `Point`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-15/src/main.rs}}
```

</Listing>

Method `add` menjumlahkan nilai `x` dari dua instance `Point` dan nilai `y`
dari dua instance `Point` untuk membuat `Point` baru. Trait `Add` memiliki
associated type bernama `Output` yang menentukan tipe yang dikembalikan dari method
`add`.

Tipe generic default dalam kode ini ada di dalam trait `Add`. Berikut adalah
definisinya:

```rust
trait Add<Rhs=Self> {
    type Output;

    fn add(self, rhs: Rhs) -> Self::Output;
}
```

Kode ini seharusnya terlihat cukup familiar: sebuah trait dengan satu method dan
satu associated type. Bagian barunya adalah `Rhs=Self`: Sintaks ini disebut _default
type parameter_. Parameter generic `Rhs` (singkatan dari “right-hand
side”) mendefinisikan tipe parameter `rhs` di method `add`. Jika kita tidak
menentukan tipe konkret untuk `Rhs` saat mengimplementasikan trait `Add`, tipe
`Rhs` akan default ke `Self`, yang merupakan tipe tempat kita mengimplementasikan
`Add`.

Saat kita mengimplementasikan `Add` untuk `Point`, kita menggunakan default untuk `Rhs` karena kita
ingin menjumlahkan dua instance `Point`. Mari kita lihat contoh implementasi
trait `Add` di mana kita ingin menyesuaikan tipe `Rhs` alih-alih menggunakan
default.

Kita memiliki dua struct, `Millimeters` dan `Meters`, yang menyimpan nilai dalam satuan
berbeda. Pembungkusan tipis tipe yang sudah ada di dalam struct lain ini dikenal sebagai
_newtype pattern_, yang kita jelaskan lebih detail di bagian [“Mengimplementasikan
Trait Eksternal dengan Newtype Pattern”][newtype]<!-- ignore -->. Kita
ingin menjumlahkan nilai dalam milimeter dengan nilai dalam meter dan membuat
implementasi `Add` melakukan konversi dengan benar. Kita bisa mengimplementasikan `Add` untuk
`Millimeters` dengan `Meters` sebagai `Rhs`, seperti yang ditunjukkan di Listing 20-16.

<Listing number="20-16" file-name="src/lib.rs" caption="Mengimplementasikan trait `Add` pada `Millimeters` untuk menjumlahkan `Millimeters` dan `Meters`">

```rust,noplayground
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-16/src/lib.rs}}
```

</Listing>

Untuk menjumlahkan `Millimeters` dan `Meters`, kita menentukan `impl Add<Meters>` untuk mengatur
nilai parameter tipe `Rhs` alih-alih menggunakan default `Self`.

Kamu akan menggunakan default type parameter dalam dua cara utama:

1. Untuk memperluas sebuah tipe tanpa merusak kode yang sudah ada
2. Untuk memungkinkan kustomisasi dalam kasus tertentu yang tidak dibutuhkan sebagian besar pengguna

Trait `Add` di standard library adalah contoh untuk tujuan kedua:
Biasanya, kamu akan menjumlahkan dua tipe yang sama, tapi trait `Add` menyediakan kemampuan untuk
menyesuaikan lebih dari itu. Menggunakan default type parameter dalam definisi trait
`Add` berarti kamu tidak perlu menentukan parameter tambahan sebagian besar
waktu. Dengan kata lain, sedikit boilerplate implementasi tidak diperlukan, sehingga
lebih mudah menggunakan trait tersebut.

Tujuan pertama mirip dengan yang kedua tapi terbalik: Jika kamu ingin menambahkan
parameter tipe ke trait yang sudah ada, kamu bisa memberinya default untuk memungkinkan
perluasan fungsionalitas trait tanpa merusak kode implementasi yang sudah ada.

<!-- Old headings. Do not remove or links may break. -->

<a id="fully-qualified-syntax-for-disambiguation-calling-methods-with-the-same-name"></a>
<a id="disambiguating-between-methods-with-the-same-name"></a>

### Membedakan Antara Method dengan Nama yang Sama

Tidak ada yang mencegah sebuah trait memiliki method dengan nama yang sama dengan
method trait lain di Rust, dan Rust juga tidak mencegahmu mengimplementasikan kedua trait tersebut
pada satu tipe. Kamu juga bisa mengimplementasikan method langsung pada tipe dengan
nama yang sama dengan method dari trait.

Saat memanggil method dengan nama yang sama, kamu perlu memberi tahu Rust mana yang
ingin kamu gunakan. Perhatikan kode di Listing 20-17 di mana kita telah mendefinisikan dua trait,
`Pilot` dan `Wizard`, yang keduanya memiliki method bernama `fly`. Kita kemudian mengimplementasikan
kedua trait tersebut pada tipe `Human` yang sudah memiliki method bernama `fly` yang diimplementasikan
padanya. Setiap method `fly` melakukan hal yang berbeda.

<Listing number="20-17" file-name="src/main.rs" caption="Dua trait didefinisikan memiliki method `fly` dan diimplementasikan pada tipe `Human`, dan sebuah method `fly` diimplementasikan langsung pada `Human`.">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-17/src/main.rs:here}}
```

</Listing>

Saat kita memanggil `fly` pada instance `Human`, compiler secara default memanggil
method yang diimplementasikan langsung pada tipe tersebut, seperti yang ditunjukkan di Listing 20-18.

<Listing number="20-18" file-name="src/main.rs" caption="Memanggil `fly` pada instance `Human`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-18/src/main.rs:here}}
```

</Listing>

Menjalankan kode ini akan mencetak `*waving arms furiously*`, menunjukkan bahwa Rust
memanggil method `fly` yang diimplementasikan langsung pada `Human`.

Untuk memanggil method `fly` dari trait `Pilot` atau trait `Wizard`,
kita perlu menggunakan sintaks yang lebih eksplisit untuk menentukan method `fly` mana yang kita maksud.
Listing 20-19 mendemonstrasikan sintaks ini.

<Listing number="20-19" file-name="src/main.rs" caption="Menentukan method `fly` dari trait mana yang ingin kita panggil">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-19/src/main.rs:here}}
```

</Listing>

Menentukan nama trait sebelum nama method memperjelas ke Rust implementasi
`fly` mana yang ingin kita panggil. Kita juga bisa menulis
`Human::fly(&person)`, yang setara dengan `person.fly()` yang kita gunakan
di Listing 20-19, tapi ini sedikit lebih panjang untuk ditulis jika kita tidak perlu
membedakannya.

Menjalankan kode ini mencetak yang berikut:

```console
{{#include ../listings/ch20-advanced-features/listing-20-19/output.txt}}
```

Karena method `fly` menerima parameter `self`, jika kita memiliki dua _tipe_ yang
keduanya mengimplementasikan satu _trait_, Rust bisa mengetahui implementasi trait mana
yang digunakan berdasarkan tipe `self`.

Namun, associated function yang bukan method tidak memiliki parameter `self`. Saat ada beberapa tipe atau trait yang mendefinisikan function non-method
dengan nama function yang sama, Rust tidak selalu tahu tipe mana yang kamu
maksud kecuali kamu menggunakan fully qualified syntax. Sebagai contoh, di Listing 20-20, kita
membuat trait untuk tempat penampungan hewan yang ingin menamai semua anak anjing Spot. Kita
membuat trait `Animal` dengan associated non-method function `baby_name`. Trait
`Animal` diimplementasikan untuk struct `Dog`, yang juga kita berikan associated non-method function `baby_name` secara langsung.

<Listing number="20-20" file-name="src/main.rs" caption="Sebuah trait dengan associated function dan sebuah tipe dengan associated function bernama sama yang juga mengimplementasikan trait tersebut">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-20/src/main.rs}}
```

</Listing>

Kita mengimplementasikan kode untuk menamai semua anak anjing Spot di associated function `baby_name`
yang didefinisikan pada `Dog`. Tipe `Dog` juga mengimplementasikan trait
`Animal`, yang mendeskripsikan karakteristik yang dimiliki semua hewan. Anak anjing
disebut puppies, dan itu diekspresikan dalam implementasi trait `Animal`
pada `Dog` di function `baby_name` yang terkait dengan trait `Animal`.

Di `main`, kita memanggil function `Dog::baby_name`, yang memanggil associated
function yang didefinisikan langsung pada `Dog`. Kode ini mencetak yang berikut:

```console
{{#include ../listings/ch20-advanced-features/listing-20-20/output.txt}}
```

Output ini bukan yang kita inginkan. Kita ingin memanggil function `baby_name` yang
merupakan bagian dari trait `Animal` yang kita implementasikan pada `Dog` sehingga kode
mencetak `A baby dog is called a puppy`. Teknik menentukan nama trait
yang kita gunakan di Listing 20-19 tidak membantu di sini; jika kita mengubah `main` menjadi
kode di Listing 20-21, kita akan mendapatkan error kompilasi.

<Listing number="20-21" file-name="src/main.rs" caption="Mencoba memanggil function `baby_name` dari trait `Animal`, tapi Rust tidak tahu implementasi mana yang digunakan">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-21/src/main.rs:here}}
```

</Listing>

Karena `Animal::baby_name` tidak memiliki parameter `self`, dan mungkin ada
tipe lain yang mengimplementasikan trait `Animal`, Rust tidak bisa mengetahui implementasi
`Animal::baby_name` mana yang kita inginkan. Kita akan mendapatkan error compiler ini:

```console
{{#include ../listings/ch20-advanced-features/listing-20-21/output.txt}}
```

Untuk membedakan dan memberi tahu Rust bahwa kita ingin menggunakan implementasi
`Animal` untuk `Dog` alih-alih implementasi `Animal` untuk tipe lain,
kita perlu menggunakan fully qualified syntax. Listing 20-22 mendemonstrasikan cara
menggunakan fully qualified syntax.

<Listing number="20-22" file-name="src/main.rs" caption="Menggunakan fully qualified syntax untuk menentukan bahwa kita ingin memanggil function `baby_name` dari trait `Animal` sebagaimana diimplementasikan pada `Dog`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-22/src/main.rs:here}}
```

</Listing>

Kita memberikan anotasi tipe ke Rust di dalam kurung sudut, yang
menunjukkan bahwa kita ingin memanggil method `baby_name` dari trait `Animal` sebagaimana
diimplementasikan pada `Dog` dengan menyatakan bahwa kita ingin memperlakukan tipe `Dog` sebagai
`Animal` untuk pemanggilan function ini. Kode ini sekarang akan mencetak yang kita inginkan:

```console
{{#include ../listings/ch20-advanced-features/listing-20-22/output.txt}}
```

Secara umum, fully qualified syntax didefinisikan sebagai berikut:

```rust,ignore
<Type as Trait>::function(receiver_if_method, next_arg, ...);
```

Untuk associated function yang bukan method, tidak akan ada `receiver`:
Hanya akan ada daftar argumen lainnya. Kamu bisa menggunakan fully qualified
syntax di mana pun kamu memanggil function atau method. Namun, kamu diperbolehkan
menghilangkan bagian mana pun dari sintaks ini yang bisa diketahui Rust dari informasi lain
di program. Kamu hanya perlu menggunakan sintaks yang lebih verbose ini dalam kasus di mana
ada beberapa implementasi yang menggunakan nama yang sama dan Rust perlu bantuan
untuk mengidentifikasi implementasi mana yang ingin kamu panggil.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-supertraits-to-require-one-traits-functionality-within-another-trait"></a>

### Menggunakan Supertrait

Terkadang kamu mungkin menulis definisi trait yang bergantung pada trait lain: Agar
sebuah tipe bisa mengimplementasikan trait pertama, kamu ingin mewajibkan tipe tersebut juga
mengimplementasikan trait kedua. Kamu melakukan ini agar definisi trait-mu bisa
memanfaatkan associated item dari trait kedua. Trait yang menjadi
dependensi definisi trait-mu disebut _supertrait_ dari trait-mu.

Sebagai contoh, katakanlah kita ingin membuat trait `OutlinePrint` dengan
method `outline_print` yang akan mencetak nilai tertentu yang diformat sehingga
dibingkai dengan tanda bintang. Artinya, diberikan struct `Point` yang mengimplementasikan
trait standard library `Display` sehingga menghasilkan `(x, y)`, saat kita memanggil
`outline_print` pada instance `Point` yang memiliki `1` untuk `x` dan `3` untuk `y`, ia
harus mencetak yang berikut:

```text
**********
*        *
* (1, 3) *
*        *
**********
```

Dalam implementasi method `outline_print`, kita ingin menggunakan
fungsionalitas trait `Display`. Oleh karena itu, kita perlu menentukan bahwa
trait `OutlinePrint` hanya akan bekerja untuk tipe yang juga mengimplementasikan `Display` dan
menyediakan fungsionalitas yang dibutuhkan `OutlinePrint`. Kita bisa melakukannya di
definisi trait dengan menentukan `OutlinePrint: Display`. Teknik ini
mirip dengan menambahkan trait bound ke trait. Listing 20-23 menunjukkan
implementasi trait `OutlinePrint`.

<Listing number="20-23" file-name="src/main.rs" caption="Mengimplementasikan trait `OutlinePrint` yang membutuhkan fungsionalitas dari `Display`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-23/src/main.rs:here}}
```

</Listing>

Karena kita telah menentukan bahwa `OutlinePrint` membutuhkan trait `Display`, kita
bisa menggunakan function `to_string` yang secara otomatis diimplementasikan untuk tipe apa pun
yang mengimplementasikan `Display`. Jika kita mencoba menggunakan `to_string` tanpa menambahkan
titik dua dan menentukan trait `Display` setelah nama trait, kita akan mendapatkan
error yang menyatakan bahwa tidak ada method bernama `to_string` yang ditemukan untuk tipe `&Self` di
scope saat ini.

Mari kita lihat apa yang terjadi saat kita mencoba mengimplementasikan `OutlinePrint` pada tipe yang
tidak mengimplementasikan `Display`, seperti struct `Point`:

<Listing file-name="src/main.rs">

```rust,ignore,does_not_compile
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/src/main.rs:here}}
```

</Listing>

Kita mendapatkan error yang menyatakan bahwa `Display` diperlukan tapi tidak diimplementasikan:

```console
{{#include ../listings/ch20-advanced-features/no-listing-02-impl-outlineprint-for-point/output.txt}}
```

Untuk memperbaikinya, kita mengimplementasikan `Display` pada `Point` dan memenuhi batasan yang
dibutuhkan `OutlinePrint`, seperti ini:

<Listing file-name="src/main.rs">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/no-listing-03-impl-display-for-point/src/main.rs:here}}
```

</Listing>

Kemudian, mengimplementasikan trait `OutlinePrint` pada `Point` akan berhasil
dikompilasi, dan kita bisa memanggil `outline_print` pada instance `Point` untuk menampilkannya
di dalam bingkai tanda bintang.

<!-- Old headings. Do not remove or links may break. -->

<a id="using-the-newtype-pattern-to-implement-external-traits-on-external-types"></a>
<a id="using-the-newtype-pattern-to-implement-external-traits"></a>

### Mengimplementasikan Trait Eksternal dengan Newtype Pattern

Di bagian [“Mengimplementasikan Trait pada Tipe”][implementing-a-trait-on-a-type]<!--
ignore --> di Bab 10, kita menyebutkan orphan rule yang menyatakan
kita hanya diperbolehkan mengimplementasikan trait pada sebuah tipe jika trait atau
tipe tersebut, atau keduanya, bersifat lokal untuk crate kita. Kita bisa mengatasi
batasan ini menggunakan newtype pattern, yang melibatkan pembuatan tipe baru di dalam
tuple struct. (Kita membahas tuple struct di bagian [“Membuat Tipe Berbeda dengan
Tuple Struct”][tuple-structs]<!-- ignore --> di Bab 5.) Tuple
struct akan memiliki satu field dan menjadi pembungkus tipis di sekitar tipe yang
ingin kita implementasikan trait-nya. Kemudian, tipe pembungkus tersebut bersifat lokal untuk crate kita, dan kita
bisa mengimplementasikan trait pada pembungkus tersebut. _Newtype_ adalah istilah yang berasal
dari bahasa pemrograman Haskell. Tidak ada penalti performa runtime
untuk menggunakan pattern ini, dan tipe pembungkus dihilangkan saat compile time.

Sebagai contoh, katakanlah kita ingin mengimplementasikan `Display` pada `Vec<T>`, yang
dicegah oleh orphan rule untuk kita lakukan secara langsung karena trait `Display` dan
tipe `Vec<T>` didefinisikan di luar crate kita. Kita bisa membuat struct `Wrapper`
yang menyimpan instance `Vec<T>`; kemudian, kita bisa mengimplementasikan `Display` pada
`Wrapper` dan menggunakan nilai `Vec<T>`, seperti yang ditunjukkan di Listing 20-24.

<Listing number="20-24" file-name="src/main.rs" caption="Membuat tipe `Wrapper` di sekitar `Vec<String>` untuk mengimplementasikan `Display`">

```rust
{{#rustdoc_include ../listings/ch20-advanced-features/listing-20-24/src/main.rs}}
```

</Listing>

Implementasi `Display` menggunakan `self.0` untuk mengakses `Vec<T>` bagian dalam
karena `Wrapper` adalah tuple struct dan `Vec<T>` adalah item pada indeks 0 di
tuple tersebut. Kemudian, kita bisa menggunakan fungsionalitas trait `Display` pada `Wrapper`.

Kekurangan menggunakan teknik ini adalah `Wrapper` adalah tipe baru, jadi ia
tidak memiliki method dari nilai yang dibungkusnya. Kita harus mengimplementasikan
semua method `Vec<T>` langsung pada `Wrapper` sehingga method-method tersebut
mendelegasikan ke `self.0`, yang akan memungkinkan kita memperlakukan `Wrapper` persis seperti
`Vec<T>`. Jika kita ingin tipe baru tersebut memiliki setiap method yang dimiliki tipe dalamnya,
mengimplementasikan trait `Deref` pada `Wrapper` untuk mengembalikan tipe dalamnya akan
menjadi solusi (kita membahas implementasi trait `Deref` di bagian [“Memperlakukan
Smart Pointer Seperti Reference Biasa”][smart-pointer-deref]<!-- ignore -->
di Bab 15). Jika kita tidak ingin tipe `Wrapper` memiliki semua
method dari tipe dalamnya—misalnya, untuk membatasi perilaku tipe `Wrapper`—kita
harus mengimplementasikan hanya method yang kita inginkan secara manual.

Newtype pattern ini juga berguna bahkan saat trait tidak terlibat. Mari kita
alihkan fokus dan lihat beberapa cara lanjutan untuk berinteraksi dengan sistem tipe Rust.

[newtype]: ch20-02-advanced-traits.html#implementing-external-traits-with-the-newtype-pattern
[implementing-a-trait-on-a-type]: ch10-02-traits.html#implementing-a-trait-on-a-type
[traits]: ch10-02-traits.html
[smart-pointer-deref]: ch15-02-deref.html#treating-smart-pointers-like-regular-references
[tuple-structs]: ch05-01-defining-structs.html#creating-different-types-with-tuple-structs
