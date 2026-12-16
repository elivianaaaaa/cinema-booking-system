class Film:

    def __init__(self, judul, durasi, harga_dasar, genre):
        self.id = None
        self.judul = judul
        self.durasi = durasi
        self.harga_dasar = harga_dasar
        self.genre = genre

    # property: pintu untuk membaca data
    @property
    def judul(self):
        return self._judul

    # setter: satpam yang mengecek sebelum data disimpan
    @judul.setter
    def judul(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise ValueError("Judul tidak boleh kosong.")
        self._judul = nilai.strip()

    @property
    def durasi(self):
        return self._durasi

    @durasi.setter
    def durasi(self, nilai):
        if not isinstance(nilai, int) or nilai <= 0:
            raise ValueError("Durasi harus lebih dari 0.")
        self._durasi = nilai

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