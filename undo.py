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

# ---------------------------------------------------------------------------
# Tahap 4: kosongkan stack undo (dipakai saat antrean pemesanan berubah)
# ---------------------------------------------------------------------------

def kosongkan_undo():
    """Kosongkan stack undo memakai operasi Stack: pop sampai is_empty."""
    while not stack_undo.is_empty():
        stack_undo.pop()

# ---------------------------------------------------------------------------
# U5: Lihat aksi terakhir (pakai peek, tidak mengubah ukuran stack)
# ---------------------------------------------------------------------------

def lihat_aksi_terakhir():
    print("\n=== LIHAT AKSI TERAKHIR ===")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    entri = stack_undo.peek()
    aksi = entri["aksi"]
    kode = entri["kode_buku"]

    if aksi in ("PINJAM", "KEMBALI"):
        keterangan = f" (status lama: {entri['data_pulih']})"
    elif aksi == "HAPUS":
        keterangan = f" (posisi semula: urutan ke-{entri['posisi'] + 1})"
    else:
        keterangan = ""

    print(f"Aksi yang bisa dibatalkan: {stack_undo.size()}")
    print(f"Aksi terakhir: {aksi} buku {kode}{keterangan}")

