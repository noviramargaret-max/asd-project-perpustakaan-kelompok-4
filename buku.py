"""
buku.py - Modul data buku (Tahap 1: Array & Struct)

Satu buku = dict (struct), seluruh koleksi = list (array of struct).
Atribut wajib: kode_buku, judul, pengarang, genre, tahun_terbit, status.
"""

from datetime import datetime
from riwayat import catat_riwayat, ringkasan_buku
from undo import rekam_undo, stack_undo, kosongkan_undo
from antrean import (antrean_pemesanan, ambil_antrean, daftar_pemesan,
                     jumlah_pemesan, bisa_dipinjam_langsung)
STATUS_TERSEDIA = "Tersedia"
STATUS_DIPINJAM = "Dipinjam"


# ---------------------------------------------------------------------------
# Fungsi bantu (helper)
# ---------------------------------------------------------------------------

def minta_input(pesan):
    """Minta input dari petugas dan buang spasi di awal/akhir."""
    return input(pesan).strip()


def minta_konfirmasi(pesan):
    """Ulangi sampai petugas mengetik y atau n. Mengembalikan True jika y."""
    while True:
        jawab = minta_input(pesan + " (y/n): ").lower()
        if jawab == "y":
            return True
        if jawab == "n":
            return False
        print("Masukkan 'y' untuk ya atau 'n' untuk tidak.")


def penanda_status(status):
    """Ubah status menjadi penanda visual: [TERSEDIA] atau [DIPINJAM]."""
    return "[" + status.upper() + "]"


def cari_berdasarkan_kode(koleksi, kode):
    """Cari 1 buku dengan kode persis sama. Mengembalikan dict atau None."""
    for buku in koleksi:
        if buku["kode_buku"] == kode:
            return buku
    return None


def kode_sudah_ada(koleksi, kode):
    """Cek duplikat kode (tidak membedakan huruf besar/kecil)."""
    for buku in koleksi:
        if buku["kode_buku"].lower() == kode.lower():
            return True
    return False


def tampilkan_tabel(daftar_buku):
    """Cetak daftar buku dalam bentuk tabel dengan lebar kolom otomatis."""
    kolom = ["No", "Kode", "Judul", "Pengarang", "Genre", "Tahun Terbit", "Status"]

    # Susun isi baris dulu, supaya lebar kolom bisa dihitung dari data
    baris = []
    for nomor, buku in enumerate(daftar_buku, start=1):
        baris.append([
            str(nomor),
            buku["kode_buku"],
            buku["judul"],
            buku["pengarang"],
            buku["genre"],
            str(buku["tahun_terbit"]),
            penanda_status(buku["status"]),
        ])

    lebar = [len(nama) for nama in kolom]
    for isi in baris:
        for i, sel in enumerate(isi):
            lebar[i] = max(lebar[i], len(sel))

    def format_baris(isi):
        return " | ".join(sel.ljust(lebar[i]) for i, sel in enumerate(isi))

    garis = "-+-".join("-" * w for w in lebar)
    print(format_baris(kolom))
    print(garis)
    for isi in baris:
        print(format_baris(isi))
    print(garis)


def tampilkan_detail(buku):
    """Cetak seluruh atribut satu buku."""
    print(f"  Kode Buku    : {buku['kode_buku']}")
    print(f"  Judul        : {buku['judul']}")
    print(f"  Pengarang    : {buku['pengarang']}")
    print(f"  Genre        : {buku['genre']}")
    print(f"  Tahun Terbit : {buku['tahun_terbit']}")
    print(f"  Status       : {penanda_status(buku['status'])}")

# ---------------------------------------------------------------------------
# Fungsi inti pengubah data (dipakai F1, F4, F6, dan Undo)
# Tidak mencatat riwayat dan tidak merekam undo, supaya Undo bisa memakainya
# tanpa memanggil F1/F4/F6 dan tanpa menambah entri baru ke stack.
# ---------------------------------------------------------------------------

def tambah_buku_inti(koleksi, buku_baru):
    """Tambahkan buku di akhir koleksi."""
    koleksi.append(buku_baru)


def ubah_status_inti(buku, status_baru):
    """Ubah status satu buku."""
    buku["status"] = status_baru


def hapus_buku_inti(koleksi, buku):
    """Hapus buku dari koleksi. Mengembalikan posisi (indeks) buku sebelum
    dihapus, supaya Undo bisa menyisipkannya kembali di tempat semula."""
    posisi = koleksi.index(buku)
    del koleksi[posisi]
    return posisi


def sisipkan_buku_inti(koleksi, posisi, buku):
    """Sisipkan buku di posisi tertentu pada koleksi."""
    koleksi.insert(posisi, buku)

# ---------------------------------------------------------------------------
# Fitur 1: Tambah Buku Baru
# ---------------------------------------------------------------------------

def tambah_buku(koleksi):
    print("\n=== TAMBAH BUKU BARU ===")

    kode = minta_input("Kode buku    : ")
    if kode == "":
        print("Gagal: kode buku tidak boleh kosong.")
        return
    if kode_sudah_ada(koleksi, kode):
        print(f"Gagal: kode buku '{kode}' sudah digunakan. Kode harus unik.")
        return

    judul = minta_input("Judul        : ")
    if judul == "":
        print("Gagal: judul tidak boleh kosong.")
        return

    pengarang = minta_input("Pengarang    : ")
    if pengarang == "":
        print("Gagal: pengarang tidak boleh kosong.")
        return

    genre = minta_input("Genre        : ")
    if genre == "":
        print("Gagal: genre tidak boleh kosong.")
        return

    tahun_teks = minta_input("Tahun terbit : ")
    if tahun_teks == "":
        print("Gagal: tahun terbit tidak boleh kosong.")
        return
    try:
        tahun = int(tahun_teks)
    except ValueError:
        print("Gagal: tahun terbit harus berupa angka bulat.")
        return
    if tahun <= 0:
        print("Gagal: tahun terbit harus berupa angka bulat positif.")
        return
    if tahun > datetime.now().year:
        print(f"Gagal: tahun terbit tidak boleh lebih besar dari tahun sekarang ({datetime.now().year}).")
        return

    buku_baru = {
        "kode_buku": kode,
        "judul": judul,
        "pengarang": pengarang,
        "genre": genre,
        "tahun_terbit": tahun,
        "status": STATUS_TERSEDIA,  # status awal otomatis
    }
    
    tambah_buku_inti(koleksi, buku_baru)
    catat_riwayat("TAMBAH", kode, judul, "-", ringkasan_buku(buku_baru))
    rekam_undo("TAMBAH", kode, "-")
    print(f"Buku '{judul}' dengan kode {kode} berhasil ditambahkan ke koleksi.")
    


# ---------------------------------------------------------------------------
# Fitur 2: Tampilkan Semua Buku
# ---------------------------------------------------------------------------

def tampilkan_semua_buku(koleksi):
    print("\n=== DAFTAR SEMUA BUKU ===")
    if len(koleksi) == 0:
        print("Belum ada buku dalam koleksi.")
        return

    tampilkan_tabel(koleksi)

    jumlah_tersedia = 0
    jumlah_dipinjam = 0
    for buku in koleksi:
        if buku["status"] == STATUS_TERSEDIA:
            jumlah_tersedia += 1
        else:
            jumlah_dipinjam += 1

    print(f"Total buku: {len(koleksi)} | Tersedia: {jumlah_tersedia} | Dipinjam: {jumlah_dipinjam}")


# ---------------------------------------------------------------------------
# Fitur 3: Cari Buku
# ---------------------------------------------------------------------------

def cari_buku(koleksi):
    print("\n=== CARI BUKU ===")
    print("1. Cari berdasarkan kode (harus persis sama)")
    print("2. Cari berdasarkan judul (sebagian kata, tidak case sensitive)")
    mode = minta_input("Pilih mode (1/2): ")

    if mode not in ("1", "2"):
        print("Pilihan tidak valid. Masukkan 1 atau 2.")
        return

    kata_kunci = minta_input("Kata kunci: ")
    if kata_kunci == "":
        print("Gagal: kata kunci tidak boleh kosong.")
        return

    if mode == "1":
        buku = cari_berdasarkan_kode(koleksi, kata_kunci)
        if buku is None:
            print(f"Buku dengan kode '{kata_kunci}' tidak ditemukan dalam koleksi.")
            return
        print("Ditemukan 1 buku:")
        tampilkan_detail(buku)
    else:
        hasil = [b for b in koleksi if kata_kunci.lower() in b["judul"].lower()]
        if len(hasil) == 0:
            print(f"Buku dengan judul '{kata_kunci}' tidak ditemukan dalam koleksi.")
            return
        print(f"Ditemukan {len(hasil)} buku dengan judul mengandung '{kata_kunci}':")
        tampilkan_tabel(hasil)


# ---------------------------------------------------------------------------
# Fitur 4: Update Status Buku
# ---------------------------------------------------------------------------

def update_status_buku(koleksi):
    print("\n=== UPDATE STATUS BUKU ===")
    kode = minta_input("Kode buku: ")
    if kode == "":
        print("Gagal: kode buku tidak boleh kosong.")
        return

    buku = cari_berdasarkan_kode(koleksi, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return
    
    # Q2: buku Tersedia yang masih punya pemesan tidak bisa dipinjam lewat F4
    if (buku["status"] == STATUS_TERSEDIA
            and not bisa_dipinjam_langsung(buku, STATUS_TERSEDIA)):
        print(f"Buku '{buku['judul']}' tidak dapat dipinjam langsung karena memiliki "
              f"{jumlah_pemesan(buku['kode_buku'])} pemesan di antrean. "
              "Gunakan menu Layani pemesan.")
        return

    print("Informasi buku:")
    print(f"  Judul     : {buku['judul']}")
    print(f"  Pengarang : {buku['pengarang']}")
    print(f"  Status    : {penanda_status(buku['status'])}")

    # Arah perubahan ditentukan otomatis dari status saat ini
    if buku["status"] == STATUS_TERSEDIA:
        status_baru = STATUS_DIPINJAM
        kata_kerja = "dipinjam"
    else:
        status_baru = STATUS_TERSEDIA
        kata_kerja = "dikembalikan"

    if not minta_konfirmasi(f"Ubah status menjadi {status_baru}?"):
        print("Perubahan status dibatalkan.")
        return

    status_lama = buku["status"]
    ubah_status_inti(buku, status_baru)
    aksi = "PINJAM" if status_baru == STATUS_DIPINJAM else "KEMBALI"
    catat_riwayat(aksi, buku["kode_buku"], buku["judul"], status_lama, status_baru)
    rekam_undo(aksi, buku["kode_buku"], status_lama)
    print(f"Buku '{buku['judul']}' berhasil {kata_kerja}. "
          f"Status diubah: {status_lama} menjadi {status_baru}.")

     # Q2: pengembalian tetap berjalan, hanya ditambah pesan jika ada pemesan
    if status_baru == STATUS_TERSEDIA and jumlah_pemesan(buku["kode_buku"]) > 0:
        print(f"Buku '{buku['judul']}' memiliki "
              f"{jumlah_pemesan(buku['kode_buku'])} pemesan di antrean. "
              "Gunakan menu Layani pemesan.")

# ---------------------------------------------------------------------------
# Fitur 5: Filter Buku Berdasarkan Genre
# ---------------------------------------------------------------------------

def filter_berdasarkan_genre(koleksi):
    print("\n=== FILTER BUKU BERDASARKAN GENRE ===")
    genre = minta_input("Masukkan genre: ")
    if genre == "":
        print("Gagal: genre tidak boleh kosong.")
        return

    hasil = [b for b in koleksi if genre.lower() in b["genre"].lower()]
    if len(hasil) == 0:
        print(f"Tidak ada buku dengan genre '{genre}' dalam koleksi.")
        return

    print(f"Menampilkan buku genre: {genre} ({len(hasil)} buku ditemukan).")
    tampilkan_tabel(hasil)


# ---------------------------------------------------------------------------
# Fitur 6: Hapus Buku
# ---------------------------------------------------------------------------

def hapus_buku(koleksi):
    print("\n=== HAPUS BUKU ===")
    kode = minta_input("Kode buku: ")
    if kode == "":
        print("Gagal: kode buku tidak boleh kosong.")
        return

    buku = cari_berdasarkan_kode(koleksi, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    # Cek status SEBELUM meminta konfirmasi
    if buku["status"] == STATUS_DIPINJAM:
        print(f"Buku '{buku['judul']}' tidak dapat dihapus karena sedang dalam status Dipinjam. "
              "Pastikan buku dikembalikan terlebih dahulu sebelum dihapus dari koleksi.")
        return

    print("Detail buku yang akan dihapus:")

    # Q2: buku Tersedia yang masih punya pemesan tidak boleh dihapus
    if not bisa_dipinjam_langsung(buku, STATUS_TERSEDIA):
        print(f"Buku '{buku['judul']}' tidak dapat dihapus karena masih memiliki "
              f"{jumlah_pemesan(buku['kode_buku'])} pemesan di antrean. "
              "Layani atau keluarkan pemesan terlebih dahulu.")
        return

    print("Detail buku yang akan dihapus:")
    print(f"  Judul     : {buku['judul']}")
    print(f"  Pengarang : {buku['pengarang']}")
    print(f"  Genre     : {buku['genre']}")
    print(f"  Status    : {penanda_status(buku['status'])}")

    if minta_konfirmasi("Yakin ingin menghapus buku ini?"):
        salinan = buku.copy()                      # data untuk Undo
        posisi = hapus_buku_inti(koleksi, buku)    # catat indeks sebelum hilang
        catat_riwayat("HAPUS", buku["kode_buku"], buku["judul"],
                      ringkasan_buku(buku), "-")
        rekam_undo("HAPUS", buku["kode_buku"], salinan, posisi)
        print(f"Buku '{buku['judul']}' dengan kode {buku['kode_buku']} berhasil dihapus dari koleksi.")
    else:
        print("Penghapusan dibatalkan.")
        
# ---------------------------------------------------------------------------
# Fitur U3: Undo aksi terakhir (memakai fungsi inti, bukan F1/F4/F6)
# ---------------------------------------------------------------------------

def undo_terakhir(koleksi):
    print("\n=== UNDO AKSI TERAKHIR ===")
    if stack_undo.is_empty():
        print("Tidak ada aksi yang bisa dibatalkan.")
        return

    entri = stack_undo.pop()
    aksi = entri["aksi"]
    kode = entri["kode_buku"]

    if aksi == "HAPUS":
        buku_pulih = entri["data_pulih"].copy()
        sisipkan_buku_inti(koleksi, entri["posisi"], buku_pulih)
        judul = buku_pulih["judul"]
        print(f"Undo berhasil: buku '{judul}' dikembalikan ke koleksi.")
        catat_riwayat("UNDO", kode, judul, "-", ringkasan_buku(buku_pulih),
                      aksi_dibatalkan="HAPUS")
        return

    # TAMBAH, PINJAM, dan KEMBALI membutuhkan buku yang masih ada di koleksi
    buku = cari_berdasarkan_kode(koleksi, kode)
    if buku is None:
        print(f"Undo gagal: buku dengan kode '{kode}' tidak ditemukan.")
        return
    judul = buku["judul"]

    if aksi == "TAMBAH":
        ringkasan = ringkasan_buku(buku)
        hapus_buku_inti(koleksi, buku)
        print(f"Undo berhasil: penambahan buku '{judul}' dibatalkan.")
        catat_riwayat("UNDO", kode, judul, ringkasan, "-", aksi_dibatalkan="TAMBAH")
    else:
        # PINJAM atau KEMBALI: kembalikan status lama yang tersimpan di entri
        status_sebelum = buku["status"]
        status_pulih = entri["data_pulih"]
        ubah_status_inti(buku, status_pulih)
        kata = "peminjaman" if aksi == "PINJAM" else "pengembalian"
        print(f"Undo berhasil: {kata} buku '{judul}' dibatalkan. "
              f"Status dikembalikan dari {status_sebelum} menjadi {status_pulih}.")
        catat_riwayat("UNDO", kode, judul, status_sebelum, status_pulih,
                      aksi_dibatalkan=aksi)
# ---------------------------------------------------------------------------
# Fitur Q3: Pesan buku (masuk antrean)
# ---------------------------------------------------------------------------

def pesan_buku(koleksi):
    print("\n=== PESAN BUKU (MASUK ANTREAN) ===")
    kode = minta_input("Kode buku: ")
    if kode == "":
        print("Kode buku tidak boleh kosong.")
        return

    buku = cari_berdasarkan_kode(koleksi, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return

    # Hanya buku yang TIDAK bisa dipinjam langsung yang boleh dipesan
    if bisa_dipinjam_langsung(buku, STATUS_TERSEDIA):
        print(f"Buku '{buku['judul']}' tersedia dan tidak ada antrean. "
              "Gunakan menu Update status untuk meminjam.")
        return

    nama = minta_input("Nama pemesan: ")
    if nama == "":
        print("Nama pemesan tidak boleh kosong.")
        return

    no_pesan, posisi = daftar_pemesan(buku["kode_buku"], nama)
    kosongkan_undo()    # antrean berubah: stack undo dikosongkan (tidak direkam)
    print(f"Pemesan {nama} masuk antrean buku '{buku['judul']}' "
          f"(no. pesan {no_pesan}, posisi {posisi}).")
# ---------------------------------------------------------------------------
# Fitur Q4 dan Q5: Layani pemesan (pinjamkan dari antrean)
# ---------------------------------------------------------------------------

def layani_pemesan(koleksi):
    print("\n=== LAYANI PEMESAN ===")
    kode = minta_input("Kode buku: ")
    if kode == "":
        print("Kode buku tidak boleh kosong.")
        return

    buku = cari_berdasarkan_kode(koleksi, kode)
    if buku is None:
        print(f"Buku dengan kode '{kode}' tidak ditemukan dalam koleksi.")
        return
    judul = buku["judul"]

    # Semua pemeriksaan SEBELUM pemesan dilihat atau dikeluarkan
    antrean_buku = ambil_antrean(buku["kode_buku"])
    if antrean_buku is None or antrean_buku.is_empty():
        print(f"Tidak ada pemesan untuk buku '{judul}'.")
        return
    if buku["status"] != STATUS_TERSEDIA:
        print(f"Buku '{judul}' masih berstatus Dipinjam. "
              "Pemesan baru bisa dilayani setelah buku dikembalikan.")
        return

    # Lihat pemesan terdepan dengan front() (belum dikeluarkan)
    pemesan = antrean_buku.front()
    nama = pemesan["nama_pemesan"]
    no_pesan = pemesan["no_pesan"]
    print(f"Pemesan terdepan: no. pesan {no_pesan}, nama {nama}")

    while True:
        pilihan = minta_input("Pilih: y = pinjamkan, t = pemesan tidak jadi, "
                              "n = kembali: ").lower()
        if pilihan in ("y", "t", "n"):
            break
        print("Pilihan tidak valid. Masukkan 'y', 't', atau 'n'.")

    if pilihan == "n":
        # Tidak ada yang berubah
        print(f"Proses dibatalkan. Pemesan {nama} tetap berada di urutan terdepan.")
    elif pilihan == "t":
        # Hanya mengeluarkan pemesan terdepan (tidak ada riwayat, undo tetap)
        antrean_buku.dequeue()
        print(f"Pemesan {nama} dikeluarkan dari antrean (tidak jadi).")
    else:
        # y: dequeue baru dipanggil setelah pilihan petugas
        antrean_buku.dequeue()
        ubah_status_inti(buku, STATUS_DIPINJAM)    # fungsi inti, bukan F4
        catat_riwayat("PINJAM_ANTREAN", buku["kode_buku"], judul,
                      STATUS_TERSEDIA, STATUS_DIPINJAM)
        kosongkan_undo()    # antrean berubah: stack undo dikosongkan (tidak direkam)
        print(f"Buku '{judul}' dipinjamkan kepada {nama} (no. pesan {no_pesan}). "
              f"Status diubah: {STATUS_TERSEDIA} menjadi {STATUS_DIPINJAM}.")

# ---------------------------------------------------------------------------
# Fitur Q6: Lihat antrean pemesanan (per buku, tanpa mengubah antrean)
# ---------------------------------------------------------------------------

def lihat_antrean(koleksi):
    print("\n=== ANTREAN PEMESANAN ===")
    ada_antrean = False

    for kode, antrean_buku in antrean_pemesanan.items():
        if antrean_buku.is_empty():
            continue    # antrean kosong tidak ditampilkan
        buku = cari_berdasarkan_kode(koleksi, kode)
        if buku is None:
            continue

        ada_antrean = True
        print(f"\nBuku: '{buku['judul']}' ({kode}, status {buku['status']}, "
              f"menunggu {antrean_buku.size()})")

        # Isi tabel dari to_list() (salinan, antrean tidak berubah)
        baris = []
        for posisi, pemesan in enumerate(antrean_buku.to_list(), start=1):
            baris.append([str(posisi), str(pemesan["no_pesan"]), pemesan["nama_pemesan"]])

        kolom = ["Posisi", "No. Pesan", "Nama Pemesan"]
        lebar = [len(nama) for nama in kolom]
        for isi in baris:
            for i, sel in enumerate(isi):
                lebar[i] = max(lebar[i], len(sel))

        def format_baris(isi):
            return " | ".join(sel.ljust(lebar[i]) for i, sel in enumerate(isi))

        garis = "-+-".join("-" * w for w in lebar)
        print(format_baris(kolom))
        print(garis)
        for isi in baris:
            print(format_baris(isi))
        print(garis)
        print(f"Berikutnya: {antrean_buku.front()['nama_pemesan']}.")

    if not ada_antrean:
        print("Belum ada antrean pemesanan.")
# Tambahan: data contoh untuk demo/pengujian (data hilang saat program ditutup)
# ---------------------------------------------------------------------------

def muat_data_contoh(koleksi):
    contoh = [
        ("BK001", "Algoritma dan Pemrograman", "Rinaldi Munir", "Teknologi", 2020),
        ("BK002", "Pengantar Algoritma", "Thomas Cormen", "Teknologi", 2009),
        ("BK003", "Laskar Pelangi", "Andrea Hirata", "Fiksi", 2005),
        ("BK004", "Bumi Manusia", "Pramoedya Ananta Toer", "Fiksi Sejarah", 1980),
        ("BK005", "Kosmos", "Carl Sagan", "Sains", 1980),
    ]
    ditambah = 0
    for kode, judul, pengarang, genre, tahun in contoh:
        if not kode_sudah_ada(koleksi, kode):
            koleksi.append({
                "kode_buku": kode,
                "judul": judul,
                "pengarang": pengarang,
                "genre": genre,
                "tahun_terbit": tahun,
                "status": STATUS_TERSEDIA,
            })
            koleksi.append(buku_contoh)
            catat_riwayat("TAMBAH", kode, judul, "-", ringkasan_buku(buku_contoh))
            ditambah += 1
    print(f"{ditambah} data contoh dimuat ke koleksi.")
