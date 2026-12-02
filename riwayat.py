
from datetime import datetime

class Node:
    def __init__(self, data):
        self.data = data    # satu dict catatan riwayat
        self.next = None    # node berikutnya

class LinkedList:
    def __init__(self):
        self.head = None
        self.jumlah = 0

    def is_empty(self):
        return self.head is None

    def insert_akhir(self, data):
        """Tambah node di akhir. O(n): harus berjalan sampai node terakhir."""
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
        else:
            sekarang = self.head
            while sekarang.next is not None:
                sekarang = sekarang.next
            sekarang.next = node_baru
        self.jumlah += 1

    def iter_maju(self):
        """Telusuri dari head ke ujung. O(n)."""
        sekarang = self.head
        while sekarang is not None:
            yield sekarang.data
            sekarang = sekarang.next


# Satu daftar riwayat untuk seluruh program
daftar_riwayat = LinkedList()
