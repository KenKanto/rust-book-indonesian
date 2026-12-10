## Memperluas Cargo dengan Custom Command

Cargo dirancang supaya kamu bisa memperluasnya dengan subcommand baru tanpa harus memodifikasinya. Kalau ada binary di `$PATH` kamu yang bernama `cargo-something`, kamu bisa menjalankannya seolah-olah itu subcommand Cargo dengan menjalankan `cargo something`. Custom command seperti ini juga akan muncul saat kamu menjalankan `cargo --list`. Bisa memakai `cargo install` untuk memasang extension lalu menjalankannya persis seperti tool bawaan Cargo adalah keuntungan yang sangat praktis dari desain Cargo!

## Ringkasan

Berbagi kode dengan Cargo dan [crates.io](https://crates.io/)<!-- ignore --> adalah bagian yang membuat ekosistem Rust berguna untuk banyak tugas berbeda. Standard library Rust memang kecil dan stabil, tapi crate mudah dibagikan, dipakai, dan ditingkatkan dengan jadwal yang berbeda dari bahasa itu sendiri. Jangan ragu membagikan kode yang berguna buat kamu di [crates.io](https://crates.io/)<!-- ignore
-->; kemungkinan besar kode itu juga berguna untuk orang lain!
