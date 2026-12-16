from bioskop.repository.database import buka_koneksi, siapkan_skema
from bioskop.repository.film_repository import FilmRepository
from bioskop.repository.jadwal_repository import JadwalRepository
from bioskop.repository.pesanan_repository import PesananRepository
from bioskop.services.bioskop_service import BioskopService

conn = buka_koneksi(":memory:")
siapkan_skema(conn)
service = BioskopService(FilmRepository(conn), JadwalRepository(conn), PesananRepository(conn))

film = service.tambah_film("Your Name", 90, "Animasi", 60000)
jadwal = service.tambah_jadwal(film.id, "Studio 1", "2026-12-20", "14:00")
service.pesan_tiket(jadwal.id, "A1", "vip", "Ani")

for pesanan in service.riwayat_pesanan():
    print(pesanan.nama_pelanggan, pesanan.kursi, pesanan.jenis_tiket, pesanan.total_harga)