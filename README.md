# Sistem Perpustakaan Mini

Project Semester Algoritma dan Struktur Data, Sistem Informasi, FTI Universitas Merdeka Malang.
Tema 3, Tahap 1 (Array & Struct), Tahap 2 (Riwayat dengan Linked List), dan Tahap 3 (Undo.py)

## 1. Nama & Anggota Kelompok

**Sistem:** Sistem Perpustakaan Mini
**Kelompok:** [4]

| No | Nama | NIM | Username GitHub |
|----|------|-----|-----------------|
| 1 | [Novira Amelia Margaret] | [25083000066] | [noviramargaret@gmail.com] |
| 2 | [Diflora Hilda Jelirusma Tole] | [25083000036] | [hildatole618@gmail.com] |
| 3 | [Veronika Susanti Kae] | [25083000037] | [santiwanggul@gmail.com] |
| 4 | [Martha Hilda Eren] | [25083000055] | [hildaerend@gmail.com] |

## 2. Deskripsi Sistem

Sistem Perpustakaan Mini adalah program Python berbasis terminal (CLI) untuk membantu petugas perpustakaan mengelola koleksi buku. Petugas dapat mencatat buku baru, melihat seluruh koleksi, mencari buku, memperbarui status peminjaman, memfilter berdasarkan genre, dan menghapus buku. Data disimpan dalam list of dict (Array of Struct) di memori, sehingga data hilang saat program ditutup (sesuai ketentuan Tahap 1).

## 3. Cara Menjalankan

Syarat: Python 3.8 atau lebih baru. Tidak perlu menginstal library tambahan.

```bash
git clone https://github.com/[username]/asd-project-perpustakaan-[nama-kelompok].git
cd asd-project-perpustakaan-[nama-kelompok]
python main.py
```

Pilih menu dengan mengetik angka lalu tekan Enter. Menu 7 memuat data untuk demo.

## 4. Fitur yang Sudah Ada

- [x] F1: Tambah buku baru (validasi kode kosong/duplikat, field kosong, tahun terbit angka positif dan tidak melebihi tahun sekarang)
- [x] F2: Tampilkan semua buku (tabel, ringkasan total, Tersedia, Dipinjam)
- [x] F3: Cari buku (by kode: exact match, by judul: partial match tidak case sensitive)
- [x] F4: Update status buku (toggle otomatis Tersedia/Dipinjam dengan konfirmasi y/n)
- [x] F5: Filter buku berdasarkan genre (partial match, tidak case sensitive)
- [x] F6: Hapus buku (ditolak jika status Dipinjam, konfirmasi y/n sebelum hapus)
- [x] R1: Catat riwayat otomatis (TAMBAH, PINJAM, KEMBALI, HAPUS) lewat satu fungsi `catat_riwayat`, hanya jika aksi berhasil
- [x] R2: Tampilkan seluruh riwayat (terlama ke terbaru, ringkasan jumlah per aksi)
- [x] R3: Tampilkan riwayat per buku (kode persis sama, buku yang sudah dihapus tetap bisa dicari)
- [x] R4: Tampilkan N riwayat terbaru (Doubly Linked List dengan tail, validasi N bulat lebih dari 0)
- [x] U1: Class Stack buatan sendiri (push, pop, peek, is_empty, size) di `undo.py`
- [x] U2: Rekam aksi otomatis dari F1, F4, F6 lewat satu fungsi `rekam_undo`, hanya jika aksi berhasil
- [x] U3: Undo aksi terakhir (tambah, pinjam, kembali, hapus), satu aksi per satu kali Undo
- [x] U4: Undo tercatat di riwayat sebagai UNDO dengan atribut `aksi_dibatalkan`
- [x] U5: Lihat aksi terakhir tanpa membatalkannya (memakai `peek`)
- [x] Q1: Class Queue buatan sendiri (enqueue, dequeue, front, is_empty, size, to_list) dan antrean per buku di `antrean.py`
- [x] Q2: F4 dan F6 menghormati antrean (buku yang punya pemesan tidak bisa dipinjam langsung atau dihapus)
- [x] Q3: Pesan buku, masuk antrean buku yang tidak bisa dipinjam langsung
- [x] Q4: Layani pemesan, meminjamkan kepada pemesan terdepan (y, t, n) setelah buku dikembalikan
- [x] Q5: Pinjam dari antrean tercatat sebagai PINJAM_ANTREAN di riwayat, stack undo dikosongkan saat antrean berubah
- [x] Q6: Lihat antrean pemesanan per buku, berurutan dari yang paling lama menunggu

## 5. Pembagian Tugas
Tahap 1
| Anggota | Tugas |
|---------|-------|
| [Novira Amelia Margaret] | [F1 dan F5: Tambah Bukui Baru Dan Filter Buku Berdasarkan Genre] |
| [Diflora Hilda Jelirusma Tole] | [F2 dan F6: Tampilkan Semua Buku Dan Hapus Buku] |
| [Veronika Susanti Kae] | [F3: Cari Buku] |
| [Martha Hilda Eren] | [F4: Update Status Buku] |

Tahap 2
| Anggota | Tugas |
|---------|-------|
| [Novira Amelia Margaret] | [Struktur data: class Node dan Doubly Linked List dengan tail ('riwayat.py')] |
| [Diflora Hilda Jelirusma Tole] | [R1: 'catat_riwayat' dan pemasangan di F1, F4, F6 ('buku.py')] |
| [Veronika Susanti Kae] | [R2 Tampilkan seluruh riwayat dan R3 Riwayat per buku] |
| [Martha Hilda Eren] | [R4 Riwayat terbaru, menu di 'main.py', README, dan pengujian] |

Tahap 3
| Anggota | Tugas |
|---------|-------|
| [Novira Amelia Margaret] | [U1: class Stack (`undo.py`)] |
| [Diflora Hilda Jelirusma Tole] | [U2: `rekam_undo`, fungsi inti, pemasangan di F1, F4, F6] |
| [Veronika Susanti Kae] | [U4 catat UNDO di riwayat dan U5 lihat aksi terakhir] |
| [Martha Hilda Eren] | [U3 Undo aksi terakhir, menu di `main.py`, README, dan pengujian] |

Tahap 4
| Anggota | Tugas |
|---------|-------|
| [Novira Amelia Margaret] | [Q1: class Queue, antrean per buku, fungsi bantu (`antrean.py`)] |
| [Diflora Hilda Jelirusma Tole] | [Q2: pemeriksaan antrean di F4 dan F6 ] |
| [Veronika Susanti Kae] | [Q5 (kosongkan undo, riwayat PINJAM_ANTREAN) dan Q6 lihat antrean ] |
| [Martha Hilda Eren] | [Q3 pesan buku, Q4 layani pemesan, menu di `main.py`, README, dan pengujian] |

## Struktur File

```
main.py      # entry point dan menu utama
buku.py      # data buku (Tahap 1) dan fitur yang mengubah koleksi
Riwayat.py   # Tahap 2: Doubly Linked List dan fitur riwayat
undo.py      # Tahap 3: Stack dan fitur lihat aksi terakhir
antrean.py   # Tahap 4: Queue dan antrean per buku
README.md
.gitignore
```
