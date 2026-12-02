# ---------------------------------------------------------------------------
# R1: Pencatatan otomatis (satu fungsi, dipanggil dari F1, F4, F6)
# ---------------------------------------------------------------------------

def ringkasan_buku(buku):
    """Ringkasan untuk nilai_lama/nilai_baru: 'genre; tahun terbit'."""
    return f"{buku['genre']}; {buku['tahun_terbit']}"


def catat_riwayat(aksi, kode, judul, nilai_lama, nilai_baru):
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
    }
    daftar_riwayat.insert_akhir(catatan)
