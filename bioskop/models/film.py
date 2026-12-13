class Film:

    def __init__(self, judul, durasi, harga_dasar, genre):
        self.id = None
        self.judul = judul
        self.durasi = durasi
        self.harga_dasar = harga_dasar
        self.genre = genre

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

    @property
    def genre(self):
        return self._genre

    @genre.setter
    def genre(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Genre tidak boleh kosong.")

        self._genre = nilai.strip()