import sqlite3

conn = sqlite3.connect{"bioskop.py"}
conn.row_factory = sqlite3.Row

