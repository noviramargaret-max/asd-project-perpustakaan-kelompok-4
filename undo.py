"""
undo.py - Modul Undo (Tahap 3: Stack)

Stack buatan sendiri (LIFO) untuk menyimpan aksi yang bisa dibatalkan.
Satu aksi = satu dict, di-push sebagai satu elemen. Elemen terakhir = top.

Atribut wajib tiap entri: aksi, kode_buku, data_pulih
Atribut tambahan khusus HAPUS: posisi (indeks di koleksi sebelum dihapus)

Isi data_pulih per aksi:
    TAMBAH  -> "-"
    PINJAM  -> status lama ("Tersedia")
    KEMBALI -> status lama ("Dipinjam")
    HAPUS   -> salinan dict buku lengkap
"""


# ---------------------------------------------------------------------------
# U1: Class Stack (5 operasi: push, pop, peek, is_empty, size)
# ---------------------------------------------------------------------------

class Stack:
    def __init__(self):
        self._data = []     # wadah internal, hanya diakses lewat 5 operasi

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)

    def push(self, item):
        """Taruh item di puncak stack. O(1)."""
        self._data.append(item)

    def pop(self):
        """Ambil dan keluarkan item di puncak. O(1).
        Pada stack kosong mengembalikan None (tidak crash)."""
        if self.is_empty():
            return None
        return self._data.pop()

    def peek(self):
        """Lihat item di puncak tanpa mengeluarkannya. O(1).
        Pada stack kosong mengembalikan None (tidak crash)."""
        if self.is_empty():
            return None
        return self._data[-1]


# Satu stack undo untuk seluruh program
stack_undo = Stack()

# ---------------------------------------------------------------------------
# U2: Rekam aksi (satu fungsi, dipanggil dari F1, F4, F6 di buku.py)
# ---------------------------------------------------------------------------

def rekam_undo(aksi, kode, data_pulih, posisi=None):
    """Rekam satu aksi yang BERHASIL sebagai entri di stack undo.
    'posisi' hanya diisi untuk aksi HAPUS."""
    entri = {
        "aksi": aksi,
        "kode_buku": kode,
        "data_pulih": data_pulih,
    }
    if posisi is not None:
        entri["posisi"] = posisi
    stack_undo.push(entri)
