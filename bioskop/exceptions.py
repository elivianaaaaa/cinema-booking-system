class BioskopError(Exception):
    """Exception dasar untuk aplikasi CineBali."""
    pass


class KursiSudahTerisiError(BioskopError):
    """Exception ketika kursi sudah dipesan."""
    pass


class DataTidakDitemukanError(BioskopError):
    """Exception ketika data tidak ditemukan."""
    pass