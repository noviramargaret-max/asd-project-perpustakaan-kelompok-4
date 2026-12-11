"""
riwayat.py - Modul riwayat (Tahap 2: Doubly Linked List)

Satu catatan riwayat = satu dict, disimpan sebagai data di dalam satu Node.
Rantai catatan adalah Doubly Linked List buatan sendiri (bukan list/deque
bawaan Python), dengan pointer head dan tail.
"""

from datetime import datetime


class Node:
    def __init__(self, data):
        self.data = data    # satu dict catatan riwayat
        self.prev = None    # node sebelumnya (dipakai R4)
        self.next = None    # node berikutnya


class DoublyLinkedList:
    def __init__(self):
        self.head = None    # catatan paling lama
        self.tail = None    # catatan paling baru
        self.jumlah = 0

    def is_empty(self):
        return self.head is None

    def insert_akhir(self, data):
        """Tambah node di akhir. O(1) karena ada pointer tail."""
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
            self.tail = node_baru
        else:
            node_baru.prev = self.tail
            self.tail.next = node_baru
            self.tail = node_baru
        self.jumlah += 1

    def iter_maju(self):
        """Telusuri dari head (terlama) ke tail (terbaru). O(n)."""
        sekarang = self.head
        while sekarang is not None:
            yield sekarang.data
            sekarang = sekarang.next

    def iter_mundur(self, batas):
        """Telusuri dari tail (terbaru) mundur lewat prev, maksimal 'batas'
        catatan. O(N), tidak perlu berjalan dari head."""
        sekarang = self.tail
        terambil = 0
        while sekarang is not None and terambil < batas:
            yield sekarang.data
            sekarang = sekarang.prev
            terambil += 1


# Satu daftar riwayat untuk seluruh program
daftar_riwayat = DoublyLinkedList()

# ---------------------------------------------------------------------------
# R1: Pencatatan otomatis (satu fungsi, dipanggil dari F1, F4, F6)
# ---------------------------------------------------------------------------

def ringkasan_buku(buku):
    """Ringkasan untuk nilai_lama/nilai_baru: 'genre; tahun terbit'."""
    return f"{buku['genre']}; {buku['tahun_terbit']}"


def catat_riwayat(aksi, kode, judul, nilai_lama, nilai_baru, aksi_dibatalkan="-"):
    """Catat satu aksi yang BERHASIL sebagai node baru di akhir daftar.
    no_urut naik otomatis, waktu diambil dari sistem."""
    catatan = {
        "no_urut": daftar_riwayat.jumlah + 1,
        "aksi": aksi,
        "kode_buku": kode,
        "judul": judul,
        "nilai_lama": nilai_lama,
        "nilai_baru": nilai_baru,
        "waktu": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aksi_dibatalkan": aksi_dibatalkan,
    }
    daftar_riwayat.insert_akhir(catatan)

# ---------------------------------------------------------------------------
# Tampilan tabel (dipakai R2, R3, R4)
# ---------------------------------------------------------------------------
DAFTAR_AKSI = ["TAMBAH", "PINJAM", "KEMBALI", "HAPUS", "UNDO", "PINJAM_ANTREAN"]


def _teks_aksi(data):
    """Teks kolom Aksi: 'UNDO (HAPUS)' untuk catatan UNDO, selain itu aksinya."""
    if data["aksi"] == "UNDO":
        return f"UNDO ({data['aksi_dibatalkan']})"
    return data["aksi"]
def _cetak_tabel(buat_iterator):
    """Cetak tabel dari catatan riwayat. 'buat_iterator' adalah fungsi yang
    menghasilkan iterator baru; dipanggil dua kali (hitung lebar kolom, lalu
    cetak). Isi riwayat tidak disalin ke list lain."""
    kolom = ["No", "Waktu", "Aksi", "Kode", "Judul Buku", "Nilai Lama", "Nilai Baru"]
    kunci = ["no_urut", "waktu", "aksi", "kode_buku", "judul", "nilai_lama", "nilai_baru"]
    
    def isi_baris(data):
        isi = [data[k] for k in kunci]
        isi[2] = _teks_aksi(data)    # kolom Aksi
        return isi
     
    lebar = [len(nama) for nama in kolom]
    for data in buat_iterator():
        for i, sel in enumerate(isi_baris(data)):
            lebar[i] = max(lebar[i], len(str(sel)))
            
    def format_baris(isi):
        return " | ".join(str(sel).ljust(lebar[i]) for i, sel in enumerate(isi))

    garis = "-+-".join("-" * w for w in lebar)
    print(format_baris(kolom))
    print(garis)
    for data in buat_iterator():
        print(format_baris([data[k] for k in kunci]))
    print(garis)


# ---------------------------------------------------------------------------
# R2: Tampilkan seluruh riwayat (terlama ke terbaru)
# ---------------------------------------------------------------------------

def tampilkan_semua_riwayat():
    print("\n=== SELURUH RIWAYAT ===")
    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    _cetak_tabel(daftar_riwayat.iter_maju)

    # Ringkasan jumlah per aksi (traversal dari head)
    hitung = {aksi: 0 for aksi in DAFTAR_AKSI}
    for data in daftar_riwayat.iter_maju():
        if data["aksi"] in hitung:
            hitung[data["aksi"]] += 1
    bagian = [f"{aksi} {hitung[aksi]}" for aksi in DAFTAR_AKSI]
    print("Ringkasan: " + " | ".join(bagian) + f" | Total {daftar_riwayat.jumlah}")


# ---------------------------------------------------------------------------
# R3: Tampilkan riwayat per buku (exact match, buku yang dihapus tetap bisa)
# ---------------------------------------------------------------------------

def tampilkan_riwayat_per_buku():
    print("\n=== RIWAYAT PER BUKU ===")
    kode = input("Kode buku: ").strip()
    if kode == "":
        print("Gagal: kode buku tidak boleh kosong.")
        return

    def punya_kode():
        for data in daftar_riwayat.iter_maju():
            if data["kode_buku"] == kode:   # persis sama, seperti F3
                yield data

    jumlah = 0
    for _ in punya_kode():
        jumlah += 1

    if jumlah == 0:
        print(f"Tidak ada riwayat untuk buku dengan kode '{kode}'.")
        return

    print(f"Menampilkan {jumlah} riwayat untuk buku {kode}.")
    _cetak_tabel(punya_kode)


# ---------------------------------------------------------------------------
# R4: N riwayat terbaru (terbaru ke terlama, lewat tail dan prev)
# ---------------------------------------------------------------------------

def tampilkan_riwayat_terbaru():
    print("\n=== RIWAYAT TERBARU ===")
    if daftar_riwayat.is_empty():
        print("Belum ada riwayat.")
        return

    teks = input("Jumlah riwayat yang ingin ditampilkan (N): ").strip()
    try:
        n = int(teks)
    except ValueError:
        print("Gagal: N harus berupa angka bulat.")
        return
    if n <= 0:
        print("Gagal: N harus lebih dari 0.")
        return

    tampil = min(n, daftar_riwayat.jumlah)   # N > jumlah catatan: tampilkan semua
    print(f"Menampilkan {tampil} riwayat terbaru.")
    _cetak_tabel(lambda: daftar_riwayat.iter_mundur(n))
