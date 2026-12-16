import sqlite3

from bioskop.exceptions import BioskopError, DataTidakDitemukanError, KursiSudahTerisiError
from bioskop.models.pesanan import Pesanan
from bioskop.models.tiket import TiketReguler, TiketVIP


class PesananRepository:

    def __init__(self, conn):
        self._conn = conn

    def semua(self):
        daftar = self._conn.execute("SELECT * FROM pesanan ORDER BY id").fetchall()
        return [self._ke_objek(baris) for baris in daftar]

    def cari(self, id):
        baris = self._conn.execute("SELECT * FROM pesanan WHERE id = ?", (id,)).fetchone()
        if baris is None:
            raise DataTidakDitemukanError(f"Pesanan dengan ID {id} tidak ditemukan.")
        return self._ke_objek(baris)

    def tambah(self, pesanan):
        try:
            with self._conn:
                cursor = self._conn.execute(
                    "INSERT INTO pesanan (jadwal_id, kursi, nama_pelanggan, jenis_tiket, total_harga, waktu) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        pesanan.jadwal_id,
                        pesanan.kursi,
                        pesanan.nama_pelanggan,
                        pesanan.jenis_tiket,
                        pesanan.total_harga,
                        pesanan.waktu.strftime("%Y-%m-%d %H:%M"),
                    ),
                )
        # UNIQUE menolak kursi yang sama di jadwal yang sama
        except sqlite3.IntegrityError as error:
            if "UNIQUE" in str(error):
                raise KursiSudahTerisiError(f"Kursi {pesanan.kursi} sudah dipesan.") from error
            raise BioskopError("Pesanan gagal disimpan.") from error
        pesanan.id = cursor.lastrowid
        return pesanan

    def hapus(self, id):
        with self._conn:
            self._conn.execute("DELETE FROM pesanan WHERE id = ?", (id,))

    def kursi_terisi(self, jadwal_id):
        daftar = self._conn.execute(
            "SELECT kursi FROM pesanan WHERE jadwal_id = ?", (jadwal_id,)
        ).fetchall()
        return [baris["kursi"] for baris in daftar]

    def _ke_objek(self, baris):
        # objek tiket dibuat ulang karena gudang cuma menyimpan jenis dan harganya
        if baris["jenis_tiket"] == "Tiket VIP":
            tiket = TiketVIP(baris["total_harga"] - TiketVIP.BIAYA_TAMBAHAN)
        else:
            tiket = TiketReguler(baris["total_harga"])
        pesanan = Pesanan(baris["jadwal_id"], baris["kursi"], baris["nama_pelanggan"], tiket)
        pesanan.id = baris["id"]
        pesanan.waktu = baris["waktu"]
        return pesanan