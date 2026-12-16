from bioskop.repository.database import buka_koneksi, siapkan_skema
from bioskop.repository.film_repository import FilmRepository
from bioskop.repository.jadwal_repository import JadwalRepository
from bioskop.repository.pesanan_repository import PesananRepository
from bioskop.services.bioskop_service import BioskopService
from bioskop.ui.menu import menu_utama


def main():
    conn = buka_koneksi()
    siapkan_skema(conn)
    # supervisor dibekali tiga kurir
    service = BioskopService(
        FilmRepository(conn),
        JadwalRepository(conn),
        PesananRepository(conn),
    )
    menu_utama(service)
    conn.close()


if __name__ == "__main__":
    main()