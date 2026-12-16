from bioskop.models.film import Film
from bioskop.models.jadwal import Jadwal
from bioskop.models.pesanan import Pesanan
from bioskop.models.tiket import TiketReguler, TiketVIP
from bioskop.exceptions import BioskopError, KursiSudahTerisiError


class BioskopService:

    # Daftar kursi setiap studio
    DAFTAR_KURSI = [
        f"{baris}{nomor}"
        for baris in ["A", "B", "C", "D", "E"]
        for nomor in range(1, 9)
    ]

    def __init__(self, film_repo, jadwal_repo, pesanan_repo):
        self.film_repo = film_repo
        self.jadwal_repo = jadwal_repo
        self.pesanan_repo = pesanan_repo

    # =========================
    # FITUR FILM
    # =========================

    def daftar_film(self):
        return self.film_repo.semua()

    def tambah_film(self, judul, durasi, genre, harga_dasar):
        if not isinstance(genre, str) or not genre.strip():
            raise BioskopError("Genre tidak boleh kosong.")

        film = Film(
            judul=judul,
            durasi=durasi,
            genre=genre.strip(),
            harga_dasar=harga_dasar
        )
        return self.film_repo.tambah(film)

    def ubah_film(self, id, judul, durasi, genre, harga_dasar):
        if not isinstance(genre, str) or not genre.strip():
            raise BioskopError("Genre tidak boleh kosong.")

        film = self.film_repo.cari(id)

        film.judul = judul
        film.durasi = durasi
        film.genre = genre.strip()
        film.harga_dasar = harga_dasar

        self.film_repo.ubah(film)
        return film

    def hapus_film(self, id):
        if self.jadwal_repo.ada_jadwal_untuk(id):
            raise BioskopError(
                "Film tidak bisa dihapus karena masih memiliki jadwal."
            )

        self.film_repo.hapus(id)

    # =========================
    # FITUR JADWAL
    # =========================

    def daftar_jadwal(self):
        return self.jadwal_repo.semua()

    def tambah_jadwal(self, film_id, studio, tanggal, jam):
        self.film_repo.cari(film_id)

        jadwal = Jadwal(film_id, studio, tanggal, jam)
        return self.jadwal_repo.tambah(jadwal)

    def ubah_jadwal(self, id, film_id, studio, tanggal, jam):
        self.film_repo.cari(film_id)

        jadwal = self.jadwal_repo.cari(id)
        jadwal.film_id = film_id
        jadwal.studio = studio
        jadwal.tanggal = tanggal
        jadwal.jam = jam

        self.jadwal_repo.ubah(jadwal)
        return jadwal

    def hapus_jadwal(self, id):
        self.jadwal_repo.hapus(id)

    # =========================
    # FITUR PEMESANAN TIKET
    # =========================

    def kursi_kosong(self, jadwal_id):
        # Pastikan jadwal tersedia
        self.jadwal_repo.cari(jadwal_id)

        # Ambil daftar kursi yang sudah dipesan
        kursi_terisi = self.pesanan_repo.kursi_terisi(jadwal_id)

        # Kembalikan kursi yang belum dipesan
        return [
            kursi
            for kursi in self.DAFTAR_KURSI
            if kursi not in kursi_terisi
        ]

    def pesan_tiket(self, jadwal_id, kursi, jenis_tiket, nama_pelanggan):
        # Validasi nama pelanggan
        if not isinstance(nama_pelanggan, str) or not nama_pelanggan.strip():
            raise BioskopError("Nama pelanggan tidak boleh kosong.")

        # Validasi jadwal
        jadwal = self.jadwal_repo.cari(jadwal_id)

        # Validasi kode kursi
        kursi = kursi.strip().upper()

        if kursi not in self.DAFTAR_KURSI:
            raise BioskopError("Kode kursi tidak valid.")

        # Validasi ketersediaan kursi
        kursi_tersedia = self.kursi_kosong(jadwal_id)

        if kursi not in kursi_tersedia:
            raise KursiSudahTerisiError(
                f"Kursi {kursi} sudah dipesan."
            )

        # Ambil data film untuk mengetahui harga dasar
        film = self.film_repo.cari(jadwal.film_id)

        # Tentukan jenis tiket
        jenis = jenis_tiket.strip().lower()

        if jenis == "reguler":
            jumlah_tiket = TiketReguler(film.harga_dasar)

        elif jenis == "vip":
            jumlah_tiket = TiketVIP(film.harga_dasar)

        else:
            raise BioskopError(
                "Jenis tiket harus Reguler atau VIP."
            )

        # Buat pesanan
        pesanan = Pesanan(
            jadwal_id,
            kursi,
            nama_pelanggan.strip(),
            jumlah_tiket
        )

        return self.pesanan_repo.tambah(pesanan)

    def riwayat_pesanan(self):
        return self.pesanan_repo.semua()

    def batalkan_pesanan(self, id):
        pesanan = self.pesanan_repo.cari(id)
        self.pesanan_repo.hapus(pesanan.id)