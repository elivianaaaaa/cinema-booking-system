from datetime import datetime


class Pesanan:

    def __init__(self, jadwal_id, kursi, nama_pemesan, tiket):
        self.id = None
        self.jadwal_id = jadwal_id
        self.kursi = kursi
        self.nama_pemesan = nama_pemesan
        self.tiket = tiket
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
    def nama_pemesan(self):
        return self.__nama_pemesan

    @nama_pemesan.setter
    def nama_pemesan(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Nama pemesan tidak boleh kosong.")

        self.__nama_pemesan = nilai.strip()