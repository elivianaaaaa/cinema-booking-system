class Film:

    def __init__(self, judul, durasi, genre, harga_dasar):
        self.id = None
        self.judul = judul
        self.durasi = durasi
        # self.durasi = genre
        self.harga_dasar = harga_dasar

    @property
    def harga_dasar(self):
        return self._harga_dasar

    @harga_dasar.setter
    def harga_dasar(self, nilai):
        if not isinstance(nilai, (int, float)) or isinstance(nilai, bool):
            raise ValueError("Harga dasar harus berupa angka.")

        if nilai < 0:
            raise ValueError("Harga dasar tidak boleh negatif.")

        self._harga_dasar = nilai
