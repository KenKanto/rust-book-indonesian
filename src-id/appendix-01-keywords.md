## Lampiran A: Keywords

Daftar berikut berisi keyword yang direservasi untuk penggunaan saat ini atau di masa depan oleh bahasa Rust. Karena itu, keyword tersebut tidak bisa dipakai sebagai identifier (kecuali sebagai raw identifier, seperti yang kita bahas di bagian [“Raw Identifiers”][raw-identifiers]<!-- ignore -->). _Identifier_ adalah nama untuk function, variable, parameter, struct field, module, crate, constant, macro, static value, attribute, type, trait, atau lifetime.

[raw-identifiers]: #raw-identifiers

### Keyword yang Sedang Digunakan

Berikut adalah daftar keyword yang sedang digunakan, beserta penjelasan fungsinya.

- **`as`**: Melakukan primitive casting, memperjelas trait spesifik yang berisi sebuah item, atau mengganti nama item dalam statement `use`.
- **`async`**: Mengembalikan `Future` alih-alih memblokir thread saat ini.
- **`await`**: Menangguhkan eksekusi sampai hasil dari `Future` siap.
- **`break`**: Keluar dari loop segera.
- **`const`**: Mendefinisikan constant item atau constant raw pointer.
- **`continue`**: Lanjut ke iterasi loop berikutnya.
- **`crate`**: Dalam module path, merujuk ke crate root.
- **`dyn`**: Dynamic dispatch ke trait object.
- **`else`**: Fallback untuk konstruksi alur kontrol `if` dan `if let`.
- **`enum`**: Mendefinisikan enumeration.
- **`extern`**: Menghubungkan function atau variable eksternal.
- **`false`**: Literal boolean false.
- **`fn`**: Mendefinisikan function atau tipe function pointer.
- **`for`**: Melakukan loop atas item dari iterator, mengimplementasikan trait, atau menentukan higher ranked lifetime.
- **`if`**: Bercabang berdasarkan hasil dari ekspresi kondisional.
- **`impl`**: Mengimplementasikan fungsionalitas inherent atau trait.
- **`in`**: Bagian dari sintaks loop `for`.
- **`let`**: Mengikat sebuah variable.
- **`loop`**: Melakukan loop tanpa kondisi.
- **`match`**: Mencocokkan sebuah nilai dengan pattern.
- **`mod`**: Mendefinisikan module.
- **`move`**: Membuat closure mengambil ownership atas semua capture-nya.
- **`mut`**: Menandakan mutability pada reference, raw pointer, atau pattern binding.
- **`pub`**: Menandakan visibilitas publik pada struct field, blok `impl`, atau module.
- **`ref`**: Mengikat berdasarkan reference.
- **`return`**: Kembali dari function.
- **`Self`**: Type alias untuk tipe yang sedang kita definisikan atau implementasikan.
- **`self`**: Subjek method atau module saat ini.
- **`static`**: Variable global atau lifetime yang bertahan selama seluruh eksekusi program.
- **`struct`**: Mendefinisikan structure.
- **`super`**: Module induk dari module saat ini.
- **`trait`**: Mendefinisikan trait.
- **`true`**: Literal boolean true.
- **`type`**: Mendefinisikan type alias atau associated type.
- **`union`**: Mendefinisikan [union][union]<!-- ignore -->; hanya merupakan keyword saat dipakai dalam deklarasi union.
- **`unsafe`**: Menandakan unsafe code, function, trait, atau implementasi.
- **`use`**: Membawa simbol ke dalam scope.
- **`where`**: Menandakan klausa yang membatasi sebuah tipe.
- **`while`**: Melakukan loop secara kondisional berdasarkan hasil dari sebuah ekspresi.

[union]: ../reference/items/unions.html

### Keyword yang Direservasi untuk Masa Depan

Keyword berikut belum memiliki fungsionalitas apa pun tetapi direservasi oleh Rust untuk kemungkinan penggunaan di masa depan:

- `abstract`
- `become`
- `box`
- `do`
- `final`
- `gen`
- `macro`
- `override`
- `priv`
- `try`
- `typeof`
- `unsized`
- `virtual`
- `yield`

### Raw Identifier

_Raw identifier_ adalah sintaks yang memungkinkan kamu memakai keyword di tempat yang biasanya tidak diizinkan. Kamu memakai raw identifier dengan menambahkan awalan `r#` pada keyword.

Sebagai contoh, `match` adalah keyword. Jika kamu mencoba meng-compile function berikut yang memakai `match` sebagai namanya:

<span class="filename">Filename: src/main.rs</span>

```rust,ignore,does_not_compile
fn match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}
```

kamu akan mendapatkan error ini:

```text
error: expected identifier, found keyword `match`
 --> src/main.rs:4:4
  |
4 | fn match(needle: &str, haystack: &str) -> bool {
  |    ^^^^^ expected identifier, found keyword
```

Error tersebut menunjukkan bahwa kamu tidak bisa memakai keyword `match` sebagai identifier function. Untuk memakai `match` sebagai nama function, kamu perlu memakai sintaks raw identifier, seperti ini:

<span class="filename">Filename: src/main.rs</span>

```rust
fn r#match(needle: &str, haystack: &str) -> bool {
    haystack.contains(needle)
}

fn main() {
    assert!(r#match("foo", "foobar"));
}
```

Kode ini akan ter-compile tanpa error apa pun. Perhatikan awalan `r#` pada nama function di definisinya serta di tempat function tersebut dipanggil dalam `main`.

Raw identifier memungkinkan kamu memakai kata apa pun yang kamu pilih sebagai identifier, bahkan jika kata itu kebetulan merupakan keyword yang direservasi. Ini memberi kita lebih banyak kebebasan untuk memilih nama identifier, sekaligus memungkinkan kita berintegrasi dengan program yang ditulis dalam bahasa di mana kata-kata tersebut bukan keyword. Selain itu, raw identifier memungkinkan kamu memakai library yang ditulis dengan edisi Rust berbeda dari yang dipakai crate-mu. Sebagai contoh, `try` bukan keyword di edisi 2015 tetapi merupakan keyword di edisi 2018, 2021, dan 2024. Jika kamu bergantung pada library yang ditulis memakai edisi 2015 dan memiliki function `try`, kamu perlu memakai sintaks raw identifier, yaitu `r#try` dalam kasus ini, untuk memanggil function tersebut dari kodemu pada edisi yang lebih baru. Lihat [Lampiran E][appendix-e]<!-- ignore --> untuk informasi lebih lanjut tentang edisi.

[appendix-e]: appendix-05-editions.html
