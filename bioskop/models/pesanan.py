from datetime import datetime


class Pesanan:

    def __init__(self, jadwal_id, kursi, nama_pelanggan, jumlah_tiket):
        self.id = None
        self.jadwal_id = jadwal_id
        self.kursi = kursi
        self.nama_pelanggan = nama_pelanggan
        self.jumlah_tiket = jumlah_tiket
        self.waktu = datetime.now()

    @property
    def kursi(self):
        return self.__kursi

    @kursi.setter
    def kursi(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Nomor kursi tidak boleh kosong.")

        self.__kursi = nilai.strip().upper()

    @property
    def nama_pelanggan(self):
        return self.__nama_pelanggan

    @nama_pelanggan.setter
    def nama_pelanggan(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Nama pelanggan tidak boleh kosong.")

        self.__nama_pelanggan = nilai.strip()

    @property
    def total_harga(self):
        return self.jumlah_tiket.hitung_harga()

    @property
    def jenis_tiket(self):
        return self.jumlah_tiket.info()
