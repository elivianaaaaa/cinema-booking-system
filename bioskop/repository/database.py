import sqlite3
from pathlib import Path

DB_PATH = Path("cinebali.db")

# IF NOT EXISTS: tabel hanya dibuat kalau belum ada, jadi data lama aman
SKEMA = """
CREATE TABLE IF NOT EXISTS film (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    judul TEXT NOT NULL,
    durasi INTEGER NOT NULL CHECK (durasi > 0),
    genre TEXT NOT NULL,
    harga_dasar INTEGER NOT NULL CHECK (harga_dasar >= 0)
);

CREATE TABLE IF NOT EXISTS jadwal (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    film_id INTEGER NOT NULL,
    studio TEXT NOT NULL,
    tanggal TEXT NOT NULL,
    jam TEXT NOT NULL,
    FOREIGN KEY (film_id) REFERENCES film(id)
);

CREATE TABLE IF NOT EXISTS pesanan (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    jadwal_id INTEGER NOT NULL,
    kursi TEXT NOT NULL,
    nama_pelanggan TEXT NOT NULL,
    jenis_tiket TEXT NOT NULL CHECK (jenis_tiket IN ('Tiket Reguler', 'Tiket VIP')),
    total_harga INTEGER NOT NULL CHECK (total_harga >= 0),
    waktu TEXT NOT NULL,
    FOREIGN KEY (jadwal_id) REFERENCES jadwal(id),
    UNIQUE (jadwal_id, kursi)
);
"""


def buka_koneksi(path=DB_PATH):
    conn = sqlite3.connect(path)
    # supaya kolom bisa diakses pakai nama, misalnya baris["judul"]
    conn.row_factory = sqlite3.Row
    # SQLite tidak mengecek foreign key kalau ini tidak diaktifkan
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def siapkan_skema(conn):
    conn.executescript(SKEMA)