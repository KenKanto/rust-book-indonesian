## Lampiran B: Operator dan Simbol

Lampiran ini berisi glosarium sintaks Rust, termasuk operator dan simbol lain yang muncul sendiri atau dalam konteks path, generic, trait bound, macro, atribut, komentar, tuple, dan bracket.

### Operator

Tabel B-1 berisi operator-operator di Rust, contoh bagaimana operator tersebut muncul dalam konteks, penjelasan singkat, dan apakah operator tersebut bisa di-overload. Jika sebuah operator bisa di-overload, trait yang relevan untuk meng-overload operator tersebut akan dicantumkan.

<span class="caption">Tabel B-1: Operator</span>

| Operator                  | Contoh                                                  | Penjelasan                                                            | Bisa di-overload? |
| ------------------------- | ------------------------------------------------------- | --------------------------------------------------------------------- | ----------------- |
| `!`                       | `ident!(...)`, `ident!{...}`, `ident![...]`             | Ekspansi macro                                                        |                   |
| `!`                       | `!expr`                                                 | Komplemen bitwise atau logika                                         | `Not`             |
| `!=`                      | `expr != expr`                                          | Perbandingan tidak sama dengan                                        | `PartialEq`       |
| `%`                       | `expr % expr`                                           | Sisa pembagian aritmetika                                             | `Rem`             |
| `%=`                      | `var %= expr`                                           | Sisa pembagian aritmetika dan assignment                              | `RemAssign`       |
| `&`                       | `&expr`, `&mut expr`                                    | Borrow                                                                |                   |
| `&`                       | `&type`, `&mut type`, `&'a type`, `&'a mut type`        | Tipe borrowed pointer                                                 |                   |
| `&`                       | `expr & expr`                                           | Bitwise AND                                                           | `BitAnd`          |
| `&=`                      | `var &= expr`                                           | Bitwise AND dan assignment                                            | `BitAndAssign`    |
| `&&`                      | `expr && expr`                                          | Logika AND dengan short-circuit                                       |                   |
| `*`                       | `expr * expr`                                           | Perkalian aritmetika                                                  | `Mul`             |
| `*=`                      | `var *= expr`                                           | Perkalian aritmetika dan assignment                                   | `MulAssign`       |
| `*`                       | `*expr`                                                 | Dereference                                                           | `Deref`           |
| `*`                       | `*const type`, `*mut type`                              | Raw pointer                                                           |                   |
| `+`                       | `trait + trait`, `'a + trait`                           | Batasan tipe gabungan                                                 |                   |
| `+`                       | `expr + expr`                                           | Penjumlahan aritmetika                                                | `Add`             |
| `+=`                      | `var += expr`                                           | Penjumlahan aritmetika dan assignment                                 | `AddAssign`       |
| `,`                       | `expr, expr`                                            | Pemisah argumen dan elemen                                            |                   |
| `-`                       | `- expr`                                                | Negasi aritmetika                                                     | `Neg`             |
| `-`                       | `expr - expr`                                           | Pengurangan aritmetika                                                | `Sub`             |
| `-=`                      | `var -= expr`                                           | Pengurangan aritmetika dan assignment                                 | `SubAssign`       |
| `->`                      | `fn(...) -> type`, <code>&vert;...&vert; -> type</code> | Tipe return function dan closure                                      |                   |
| `.`                       | `expr.ident`                                            | Akses field                                                           |                   |
| `.`                       | `expr.ident(expr, ...)`                                 | Pemanggilan method                                                    |                   |
| `.`                       | `expr.0`, `expr.1`, dan seterusnya                      | Pengindeksan tuple                                                    |                   |
| `..`                      | `..`, `expr..`, `..expr`, `expr..expr`                  | Literal range eksklusif kanan                                         | `PartialOrd`      |
| `..=`                     | `..=expr`, `expr..=expr`                                | Literal range inklusif kanan                                          | `PartialOrd`      |
| `..`                      | `..expr`                                                | Sintaks update struct literal                                         |                   |
| `..`                      | `variant(x, ..)`, `struct_type { x, .. }`               | Pattern binding "dan sisanya"                                         |                   |
| `...`                     | `expr...expr`                                           | (Deprecated, gunakan `..=` sebagai gantinya) Dalam pattern: range pattern inklusif |                   |
| `/`                       | `expr / expr`                                           | Pembagian aritmetika                                                  | `Div`             |
| `/=`                      | `var /= expr`                                           | Pembagian aritmetika dan assignment                                   | `DivAssign`       |
| `:`                       | `pat: type`, `ident: type`                              | Batasan                                                               |                   |
| `:`                       | `ident: expr`                                           | Inisialisasi field struct                                             |                   |
| `:`                       | `'a: loop {...}`                                        | Label loop                                                            |                   |
| `;`                       | `expr;`                                                 | Terminator statement dan item                                         |                   |
| `;`                       | `[...; len]`                                            | Bagian dari sintaks array berukuran tetap                             |                   |
| `<<`                      | `expr << expr`                                          | Left-shift                                                            | `Shl`             |
| `<<=`                     | `var <<= expr`                                          | Left-shift dan assignment                                             | `ShlAssign`       |
| `<`                       | `expr < expr`                                           | Perbandingan kurang dari                                              | `PartialOrd`      |
| `<=`                      | `expr <= expr`                                          | Perbandingan kurang dari atau sama dengan                             | `PartialOrd`      |
| `=`                       | `var = expr`, `ident = type`                            | Assignment/ekuivalensi                                                |                   |
| `==`                      | `expr == expr`                                          | Perbandingan kesamaan                                                 | `PartialEq`       |
| `=>`                      | `pat => expr`                                           | Bagian dari sintaks match arm                                         |                   |
| `>`                       | `expr > expr`                                           | Perbandingan lebih dari                                               | `PartialOrd`      |
| `>=`                      | `expr >= expr`                                          | Perbandingan lebih dari atau sama dengan                              | `PartialOrd`      |
| `>>`                      | `expr >> expr`                                          | Right-shift                                                           | `Shr`             |
| `>>=`                     | `var >>= expr`                                          | Right-shift dan assignment                                            | `ShrAssign`       |
| `@`                       | `ident @ pat`                                           | Pattern binding                                                       |                   |
| `^`                       | `expr ^ expr`                                           | Bitwise exclusive OR                                                  | `BitXor`          |
| `^=`                      | `var ^= expr`                                           | Bitwise exclusive OR dan assignment                                   | `BitXorAssign`    |
| <code>&vert;</code>       | <code>pat &vert; pat</code>                             | Alternatif pattern                                                    |                   |
| <code>&vert;</code>       | <code>expr &vert; expr</code>                           | Bitwise OR                                                            | `BitOr`           |
| <code>&vert;=</code>      | <code>var &vert;= expr</code>                           | Bitwise OR dan assignment                                             | `BitOrAssign`     |
| <code>&vert;&vert;</code> | <code>expr &vert;&vert; expr</code>                     | Logika OR dengan short-circuit                                        |                   |
| `?`                       | `expr?`                                                 | Propagasi error                                                       |                   |

### Simbol Non-Operator

Tabel-tabel berikut berisi semua simbol yang tidak berfungsi sebagai operator; artinya, simbol-simbol ini tidak berperilaku seperti pemanggilan function atau method.

Tabel B-2 menunjukkan simbol-simbol yang muncul sendiri dan valid di berbagai lokasi.

<span class="caption">Tabel B-2: Sintaks Berdiri Sendiri</span>

| Simbol                                                                 | Penjelasan                                                             |
| ---------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| `'ident`                                                               | Lifetime bernama atau label loop                                       |
| Digit yang langsung diikuti `u8`, `i32`, `f64`, `usize`, dan seterusnya | Literal numerik dengan tipe tertentu                                   |
| `"..."`                                                                | String literal                                                         |
| `r"..."`, `r#"..."#`, `r##"..."##`, dan seterusnya                     | Raw string literal; karakter escape tidak diproses                     |
| `b"..."`                                                               | Byte string literal; membentuk array byte, bukan string                |
| `br"..."`, `br#"..."#`, `br##"..."##`, dan seterusnya                  | Raw byte string literal; kombinasi raw dan byte string literal         |
| `'...'`                                                                | Character literal                                                      |
| `b'...'`                                                               | ASCII byte literal                                                     |
| <code>&vert;...&vert; expr</code>                                      | Closure                                                                |
| `!`                                                                    | Bottom type yang selalu kosong untuk function yang divergen            |
| `_`                                                                    | Pattern binding "diabaikan"; juga dipakai agar integer literal mudah dibaca |

Tabel B-3 menunjukkan simbol-simbol yang muncul dalam konteks path melalui hierarki module menuju sebuah item.

<span class="caption">Tabel B-3: Sintaks Terkait Path</span>

| Simbol                                  | Penjelasan                                                                                                   |
| --------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| `ident::ident`                          | Path namespace                                                                                               |
| `::path`                                | Path relatif terhadap crate root (yaitu path absolut secara eksplisit)                                       |
| `self::path`                            | Path relatif terhadap module saat ini (yaitu path relatif secara eksplisit)                                  |
| `super::path`                           | Path relatif terhadap parent dari module saat ini                                                            |
| `type::ident`, `<type as trait>::ident` | Associated constant, function, dan type                                                                      |
| `<type>::...`                           | Associated item untuk tipe yang tidak bisa dinamai langsung (misalnya `<&T>::...`, `<[T]>::...`, dan seterusnya) |
| `trait::method(...)`                    | Menghilangkan ambiguitas pemanggilan method dengan menyebut trait yang mendefinisikannya                     |
| `type::method(...)`                     | Menghilangkan ambiguitas pemanggilan method dengan menyebut tipe tempat method didefinisikan                 |
| `<type as trait>::method(...)`          | Menghilangkan ambiguitas pemanggilan method dengan menyebut trait dan tipe                                   |

Tabel B-4 menunjukkan simbol-simbol yang muncul dalam konteks penggunaan parameter generic type.

<span class="caption">Tabel B-4: Generic</span>

| Simbol                         | Penjelasan                                                                                                                                          |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `path<...>`                    | Menentukan parameter untuk generic type dalam sebuah tipe (misalnya `Vec<u8>`)                                                                      |
| `path::<...>`, `method::<...>` | Menentukan parameter untuk generic type, function, atau method dalam sebuah expression; sering disebut _turbofish_ (misalnya `"42".parse::<i32>()`) |
| `fn ident<...> ...`            | Mendefinisikan generic function                                                                                                                     |
| `struct ident<...> ...`        | Mendefinisikan generic structure                                                                                                                    |
| `enum ident<...> ...`          | Mendefinisikan generic enumeration                                                                                                                  |
| `impl<...> ...`                | Mendefinisikan generic implementation                                                                                                               |
| `for<...> type`                | Higher ranked lifetime bounds                                                                                                                       |
| `type<ident=type>`             | Generic type di mana satu atau lebih associated type memiliki assignment spesifik (misalnya `Iterator<Item=T>`)                                     |

Tabel B-5 menunjukkan simbol-simbol yang muncul dalam konteks membatasi parameter generic type dengan trait bound.

<span class="caption">Tabel B-5: Batasan Trait Bound</span>

| Simbol                        | Penjelasan                                                                                                                                 |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `T: U`                        | Parameter generic `T` dibatasi ke tipe-tipe yang mengimplementasikan `U`                                                                   |
| `T: 'a`                       | Generic type `T` harus hidup lebih lama dari lifetime `'a` (artinya tipe tersebut tidak boleh secara transitif mengandung reference dengan lifetime lebih pendek dari `'a`) |
| `T: 'static`                  | Generic type `T` tidak mengandung borrowed reference selain yang `'static`                                                                 |
| `'b: 'a`                      | Generic lifetime `'b` harus hidup lebih lama dari lifetime `'a`                                                                            |
| `T: ?Sized`                   | Mengizinkan parameter generic type menjadi tipe berukuran dinamis                                                                          |
| `'a + trait`, `trait + trait` | Batasan tipe gabungan                                                                                                                      |

Tabel B-6 menunjukkan simbol-simbol yang muncul dalam konteks pemanggilan atau pendefinisian macro dan penentuan atribut pada sebuah item.

<span class="caption">Tabel B-6: Macro dan Atribut</span>

| Simbol                                      | Penjelasan         |
| ------------------------------------------- | ------------------ |
| `#[meta]`                                   | Outer attribute    |
| `#![meta]`                                  | Inner attribute    |
| `$ident`                                    | Substitusi macro   |
| `$ident:kind`                               | Metavariable macro |
| `$(...)...`                                 | Repetisi macro     |
| `ident!(...)`, `ident!{...}`, `ident![...]` | Pemanggilan macro  |

Tabel B-7 menunjukkan simbol-simbol yang membuat komentar.

<span class="caption">Tabel B-7: Komentar</span>

| Simbol     | Penjelasan              |
| ---------- | ----------------------- |
| `//`       | Komentar baris          |
| `//!`      | Inner line doc comment  |
| `///`      | Outer line doc comment  |
| `/*...*/`  | Komentar blok           |
| `/*!...*/` | Inner block doc comment |
| `/**...*/` | Outer block doc comment |

Tabel B-8 menunjukkan konteks di mana tanda kurung digunakan.

<span class="caption">Tabel B-8: Tanda Kurung</span>

| Simbol                   | Penjelasan                                                                                  |
| ------------------------ | ------------------------------------------------------------------------------------------- |
| `()`                     | Tuple kosong (alias unit), baik literal maupun tipe                                         |
| `(expr)`                 | Expression dalam tanda kurung                                                               |
| `(expr,)`                | Expression tuple satu elemen                                                                |
| `(type,)`                | Tipe tuple satu elemen                                                                      |
| `(expr, ...)`            | Expression tuple                                                                           |
| `(type, ...)`            | Tipe tuple                                                                                 |
| `expr(expr, ...)`        | Expression pemanggilan function; juga dipakai untuk menginisialisasi tuple `struct` dan varian tuple `enum` |

Tabel B-9 menunjukkan konteks di mana kurung kurawal digunakan.

<span class="caption">Tabel B-9: Kurung Kurawal</span>

| Konteks      | Penjelasan       |
| ------------ | ---------------- |
| `{...}`      | Block expression |
| `Type {...}` | Struct literal   |

Tabel B-10 menunjukkan konteks di mana kurung siku digunakan.

<span class="caption">Tabel B-10: Kurung Siku</span>

| Konteks                                            | Penjelasan                                                                                                                    |
| -------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| `[...]`                                            | Array literal                                                                                                                 |
| `[expr; len]`                                      | Array literal berisi `len` salinan `expr`                                                                                     |
| `[type; len]`                                      | Tipe array berisi `len` instance dari `type`                                                                                  |
| `expr[expr]`                                       | Pengindeksan collection; bisa di-overload (`Index`, `IndexMut`)                                                               |
| `expr[..]`, `expr[a..]`, `expr[..b]`, `expr[a..b]` | Pengindeksan collection yang menyerupai slicing collection, menggunakan `Range`, `RangeFrom`, `RangeTo`, atau `RangeFull` sebagai "index" |
