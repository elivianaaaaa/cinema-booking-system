import sqlite3

from bioskop.exceptions import BioskopError, DataTidakDitemukanError
from bioskop.models.film import Film


class FilmRepository:

    def __init__(self, conn):
        self._conn = conn

    def semua(self):
        daftar = self._conn.execute("SELECT * FROM film ORDER BY id").fetchall()
        return [self._ke_objek(baris) for baris in daftar]

    def cari(self, id):
        # tanda ? = query berparameter, mencegah SQL injection
        baris = self._conn.execute("SELECT * FROM film WHERE id = ?", (id,)).fetchone()
        if baris is None:
            raise DataTidakDitemukanError(f"Film dengan ID {id} tidak ditemukan.")
        return self._ke_objek(baris)

    def tambah(self, film):
        # with: otomatis commit kalau sukses, rollback kalau error
        with self._conn:
            cursor = self._conn.execute(
                "INSERT INTO film (judul, durasi, genre, harga_dasar) VALUES (?, ?, ?, ?)",
                (film.judul, film.durasi, film.genre, film.harga_dasar),
            )
        # ambil id yang baru dibuat database
        film.id = cursor.lastrowid
        return film

    def ubah(self, film):
        with self._conn:
            self._conn.execute(
                "UPDATE film SET judul = ?, durasi = ?, genre = ?, harga_dasar = ? WHERE id = ?",
                (film.judul, film.durasi, film.genre, film.harga_dasar, film.id),
            )

    def hapus(self, id):
        self.cari(id)
        try:
            with self._conn:
                self._conn.execute("DELETE FROM film WHERE id = ?", (id,))
        # error teknis database diubah jadi custom exception aplikasi
        except sqlite3.IntegrityError as error:
            raise BioskopError("Film masih memiliki jadwal.") from error

    # mengubah baris database menjadi objek Film
    def _ke_objek(self, baris):
        film = Film(baris["judul"], baris["durasi"], baris["harga_dasar"], baris["genre"])
        film.id = baris["id"]
        return film