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
```
