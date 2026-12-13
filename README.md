# Sistem Inventaris & Stok Barang Minimarket

Program CLI buat nyatat keluar-masuk barang di minimarket, ditulis pakai Python.

## Akun

| Username | Password |
|---|---|
| admin | admin123 |
| kasir | kasir123 |

Salah login 3 kali, program langsung berhenti. Kalau mau keluar, kosongkan username.

## Menu Admin

| No | Menu | Penjelasan |
|---|---|---|
| 1 | Lihat barang | Menampilkan semua barang beserta status stoknya |
| 2 | Tambah barang | Menambah barang baru (kode, nama, harga, stok). Kode tidak boleh sama |
| 3 | Ubah barang | Mengubah nama atau harga. Enter / 0 kalau tidak mau diubah |
| 4 | Hapus barang | Menghapus barang, ditanya dulu y/n |
| 5 | Catat barang masuk | Menambah stok barang yang sudah ada |
| 6 | Cari barang | Cari pakai kode atau nama |
| 7 | Urutkan barang | Urut harga atau stok, bisa ascending atau descending |
| 8 | Lihat laporan | Rekap stok, stok menipis, riwayat, dan total penjualan |
| 0 | Logout | Kembali ke login |

Stok tidak bisa diubah lewat menu Ubah. Tambah stok lewat Barang masuk supaya tercatat di riwayat.

## Menu Kasir

| No | Menu | Penjelasan |
|---|---|---|
| 1 | Lihat barang | Menampilkan semua barang |
| 2 | Cari barang | Cari pakai kode atau nama |
| 3 | Urutkan barang | Sama seperti di admin |
| 4 | Catat penjualan | Isi kode dan jumlah beli. Stok otomatis berkurang. Isi 0 kalau batal |
| 0 | Logout | Kembali ke login |

Kalau jumlah beli lebih banyak dari stok, transaksi ditolak.

## Status stok

- **HABIS**: stok 0
- **MENIPIS**: stok 1 sampai 5
- **aman**: stok di atas 5

## Penyimpanan data

| File | Isi | Format per baris |
|---|---|---|
| `barang.txt` | Daftar barang | `kode;nama;harga;stok` |
| `riwayat.txt` | Barang masuk dan keluar | `jenis;kode;nama;jumlah;harga` |

File dibuat otomatis saat ada perubahan data. Kalau `barang.txt` belum ada, program memakai 3 barang contoh. Kalau isi file rusak, program berhenti supaya datanya tidak ketimpa.

Karena tanda `;` dipakai sebagai pemisah, kode dan nama barang tidak boleh mengandung `;`.

## Materi yang dipakai

- **List**: daftar barang (list of dictionary) dan riwayat (list of tuple)
- **Percabangan dan perulangan**: menu, cek stok, peringatan stok, rekap laporan
- **Fungsi**: tiap fitur dibuat fungsi sendiri
- **Searching**: linear search, mengecek barang satu per satu
- **Sorting**: bubble sort, menukar dua data bersebelahan sampai urut
- **File I/O dan try-except**: baca tulis file, menangani input bukan angka dan file yang belum ada

## Pembagian tugas

| Orang | Bagian | Fungsi |
|---|---|---|
| 1 | Data barang (CRUD) | `tampil`, `tampil_satu`, `tambah`, `ubah`, `hapus` |
| 2 | Transaksi dan validasi | `angka`, `status`, `masuk`, `jual` |
| 3 | Searching dan sorting | `cari`, `cari_barang`, `urut` |
| 4 | File dan laporan | `muat`, `simpan`, `catat`, `laporan` |

Login dan menu (`main`, `menu_admin`, `menu_kasir`) dikerjakan bersama.

## Kekurangan

- Password ditulis langsung di kode dan terlihat saat diketik.
- Riwayat belum mencatat tanggal.
- Satu transaksi hanya untuk satu jenis barang.
- Barang yang dihapus tidak masuk riwayat.
