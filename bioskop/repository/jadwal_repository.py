import sqlite3

from bioskop.exceptions import BioskopError, DataTidakDitemukanError
from bioskop.models.jadwal import Jadwal


class JadwalRepository:

    def __init__(self, conn):
        self._conn = conn

    def semua(self):
        daftar = self._conn.execute("SELECT * FROM jadwal ORDER BY tanggal, jam").fetchall()
        return [self._ke_objek(baris) for baris in daftar]

    def cari(self, id):
        baris = self._conn.execute("SELECT * FROM jadwal WHERE id = ?", (id,)).fetchone()
        if baris is None:
            raise DataTidakDitemukanError(f"Jadwal dengan ID {id} tidak ditemukan.")
        return self._ke_objek(baris)

    def tambah(self, jadwal):
        with self._conn:
            cursor = self._conn.execute(
                "INSERT INTO jadwal (film_id, studio, tanggal, jam) VALUES (?, ?, ?, ?)",
                (jadwal.film_id, jadwal.studio, jadwal.tanggal, jadwal.jam),
            )
        jadwal.id = cursor.lastrowid
        return jadwal

    def ubah(self, jadwal):
        with self._conn:
            self._conn.execute(
                "UPDATE jadwal SET film_id = ?, studio = ?, tanggal = ?, jam = ? WHERE id = ?",
                (jadwal.film_id, jadwal.studio, jadwal.tanggal, jadwal.jam, jadwal.id),
            )

    def hapus(self, id):
        self.cari(id)
        try:
            with self._conn:
                self._conn.execute("DELETE FROM jadwal WHERE id = ?", (id,))
        # jadwal yang sudah punya pesanan ditolak oleh foreign key
        except sqlite3.IntegrityError as error:
            raise BioskopError("Jadwal masih memiliki pesanan.") from error

    # dipakai service sebelum menghapus film
    def ada_jadwal_untuk(self, film_id):
        baris = self._conn.execute(
            "SELECT 1 FROM jadwal WHERE film_id = ? LIMIT 1", (film_id,)
        ).fetchone()
        return baris is not None

    # baris dari gudang dibungkus lagi jadi paket (objek Jadwal)
    def _ke_objek(self, baris):
        jadwal = Jadwal(baris["film_id"], baris["studio"], baris["tanggal"], baris["jam"])
        jadwal.id = baris["id"]
        return jadwal