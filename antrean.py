"""
antrean.py - Modul Antrean Pemesanan (Tahap 4: Queue)

Queue buatan sendiri (FIFO) untuk antrean pemesanan buku. Setiap buku punya
antrean sendiri: dict dengan kunci kode_buku dan nilai objek Queue.
Satu pemesan = satu dict, di-enqueue sebagai satu elemen. Front = paling lama.

Atribut wajib tiap pemesan: no_pesan, nama_pemesan

Catatan: antrean.py TIDAK meng-import buku.py, riwayat.py, atau undo.py
(arah import satu arah, menghindari impor melingkar). Data buku dikirim
sebagai parameter.
"""

from collections import deque


# ---------------------------------------------------------------------------
# Q1: Class Queue (enqueue, dequeue, front, is_empty, size, to_list)
# ---------------------------------------------------------------------------

class Queue:
    def __init__(self):
        self._data = deque()    # wadah internal, hanya diakses lewat operasi Queue

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def enqueue(self, item):
        """Masukkan item di belakang antrean. O(1)."""
        self._data.append(item)

    def dequeue(self):
        """Keluarkan item terdepan. O(1).
        Pada antrean kosong mengembalikan None (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.popleft()

    def front(self):
        """Lihat item terdepan tanpa mengeluarkannya. O(1).
        Pada antrean kosong mengembalikan None (tidak crash)."""
        if self.is_empty():
            return None
        return self._data[0]

    def to_list(self):
        """Salinan isi antrean dari depan ke belakang. Hanya untuk tampilan."""
        return list(self._data)


# ---------------------------------------------------------------------------
# Penampung antrean per buku dan nomor pemesanan
# ---------------------------------------------------------------------------

# kunci: kode_buku, nilai: objek Queue (dibuat saat pemesan pertama masuk)
antrean_pemesanan = {}

# Nomor pemesanan terakhir yang dipakai (seluruh sistem, tidak dipakai ulang)
_no_pesan_terakhir = 0


def ambil_antrean(kode):
    """Kembalikan objek Queue milik buku, atau None jika belum pernah ada."""
    return antrean_pemesanan.get(kode)


def daftar_pemesan(kode, nama):
    """Masukkan pemesan ke antrean buku. no_pesan hanya naik di sini, yaitu
    saat pemesan BERHASIL masuk. Mengembalikan (no_pesan, posisi)."""
    global _no_pesan_terakhir
    if kode not in antrean_pemesanan:
        antrean_pemesanan[kode] = Queue()
    _no_pesan_terakhir += 1
    antrean_buku = antrean_pemesanan[kode]
    antrean_buku.enqueue({"no_pesan": _no_pesan_terakhir, "nama_pemesan": nama})
    return _no_pesan_terakhir, antrean_buku.size()


# ---------------------------------------------------------------------------
# Fungsi bantu (dipakai bersama oleh F4, F6, Q3, dan Q4)
# ---------------------------------------------------------------------------

def jumlah_pemesan(kode):
    """Jumlah pemesan yang menunggu untuk satu buku. O(1)."""
    antrean_buku = antrean_pemesanan.get(kode)
    if antrean_buku is None:
        return 0
    return antrean_buku.size()


def bisa_dipinjam_langsung(buku, status_tersedia):
    """True jika status buku Tersedia DAN tidak punya pemesan.
    'status_tersedia' dikirim dari buku.py supaya antrean.py tidak perlu
    meng-import buku.py."""
    return buku["status"] == status_tersedia and jumlah_pemesan(buku["kode_buku"]) == 0
