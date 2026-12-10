<!-- Old headings. Do not remove or links may break. -->

<a id="managing-growing-projects-with-packages-crates-and-modules"></a>

# Packages, Crates, dan Modules

Saat kamu menulis program yang besar, mengorganisasi kode akan semakin
penting. Dengan mengelompokkan fungsionalitas yang saling berkaitan dan
memisahkan kode berdasarkan fitur yang berbeda, kamu akan memperjelas di mana
harus mencari kode yang mengimplementasikan suatu fitur tertentu dan ke mana
harus pergi untuk mengubah cara kerja sebuah fitur.

Program yang kita tulis sejauh ini berada dalam satu module di satu file. Saat
sebuah proyek tumbuh, kamu sebaiknya mengorganisasi kode dengan memecahnya
menjadi beberapa module lalu beberapa file. Sebuah package bisa berisi beberapa
binary crate dan opsional satu library crate. Saat sebuah package tumbuh, kamu
bisa mengekstrak sebagiannya menjadi crate terpisah yang menjadi external
dependency. Bab ini membahas semua teknik tersebut. Untuk proyek yang sangat
besar yang terdiri dari sekumpulan package yang saling berkaitan dan
berkembang bersama, Cargo menyediakan workspaces, yang akan kita bahas di
["Cargo Workspaces"][workspaces]<!-- ignore --> di Bab 14.

Kita juga akan membahas enkapsulasi detail implementasi, yang memungkinkanmu
menggunakan ulang kode pada level yang lebih tinggi: Setelah kamu
mengimplementasikan sebuah operasi, kode lain bisa memanggil kodemu melalui
public interface-nya tanpa perlu tahu bagaimana implementasinya bekerja. Cara
kamu menulis kode menentukan bagian mana yang bersifat publik untuk digunakan
kode lain dan bagian mana yang merupakan detail implementasi privat yang kamu
berhak mengubahnya. Ini adalah cara lain untuk membatasi jumlah detail yang
harus kamu simpan di kepalamu.

Konsep terkait lainnya adalah scope: Konteks bersarang tempat kode ditulis
memiliki sekumpulan nama yang didefinisikan sebagai "in scope." Saat membaca,
menulis, dan meng-compile kode, programmer dan compiler perlu tahu apakah nama
tertentu di tempat tertentu merujuk ke sebuah variable, function, struct, enum,
module, constant, atau item lainnya dan apa arti item tersebut. Kamu bisa
membuat scope dan mengubah nama mana yang masuk atau keluar dari scope. Kamu
tidak bisa memiliki dua item dengan nama yang sama dalam satu scope; tersedia
alat untuk menyelesaikan konflik nama.

Rust memiliki sejumlah fitur yang memungkinkanmu mengelola organisasi kodemu,
termasuk detail mana yang diekspos, detail mana yang privat, dan nama apa saja
yang ada di setiap scope dalam programmu. Fitur-fitur ini, yang kadang secara
kolektif disebut sebagai _module system_, meliputi:

* **Packages**: Fitur Cargo yang memungkinkanmu membangun, menguji, dan
  membagikan crate
* **Crates**: Pohon module yang menghasilkan sebuah library atau executable
* **Modules dan use**: Memungkinkanmu mengontrol organisasi, scope, dan
  privasi path
* **Paths**: Cara memberi nama sebuah item, seperti struct, function, atau
  module

Di bab ini, kita akan membahas semua fitur tersebut, mendiskusikan bagaimana
mereka saling berinteraksi, dan menjelaskan cara menggunakannya untuk mengelola
scope. Pada akhirnya, kamu seharusnya memiliki pemahaman yang kuat tentang
module system dan mampu bekerja dengan scope seperti seorang pro!

[workspaces]: ch14-03-cargo-workspaces.html
