from abc import ABC, abstractmethod


class Tiket(ABC):

    @abstractmethod
    def hitung_harga(self):
        pass

    @abstractmethod
    def info(self):
        pass


class TiketReguler(Tiket):

    def __init__(self, harga_dasar):
        self.harga_dasar = harga_dasar

    def hitung_harga(self):
        return self.harga_dasar

    def info(self):
        return "Tiket Reguler"


class TiketVIP(Tiket):

    BIAYA_TAMBAHAN = 25000

    def __init__(self, harga_dasar):
        self.harga_dasar = harga_dasar

    def hitung_harga(self):
        return self.harga_dasar + self.BIAYA_TAMBAHAN

    def info(self):
        return "Tiket VIP"



class TiketVIP(Tiket):

    BIAYA_TAMBAHAN = 25000

    def __init__(self, harga_dasar):
        self.harga_dasar = harga_dasar

    def hitung_harga(self):
        return self.harga_dasar + self.BIAYA_TAMBAHAN

    def info(self):
        return "Tiket VIP"