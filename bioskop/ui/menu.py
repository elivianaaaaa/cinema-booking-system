from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table
from rich.theme import Theme
from bioskop.exceptions import BioskopError
from datetime import datetime

console = Console()

# komponen warna
BURGUNDY = "#541C2B"
MIDNIGHT = "#101B2D"
GOLD = "#C9A45C"

# console untuk menyimpan komponen warna
console_utama = Console(theme=Theme({"prompt.choices": f"bold {GOLD}"}))
console_jadwal = Console(style="bold", theme=Theme({"prompt.choices": "bold yellow"}))

# pengaturan menu utama
MENU_UTAMA = """[bold]1[/] Kelola Film
[bold]2[/] Kelola Jadwal
[bold]3[/] Pesan Tiket
[bold]4[/] Riwayat Pesanan
[bold]5[/] Batalkan Pesanan
[bold]0[/] Keluar"""

# pengaturan menu film
MENU_FILM = """[bold]1[/] Lihat Film
[bold]2[/] Tambah Film
[bold]3[/] Ubah Film
[bold]4[/] Hapus Film
[bold]0[/] Kembali"""

# pengaturan menu jadwal
MENU_JADWAL = """[bold yellow]1[/] Lihat Jadwal
[bold yellow]2[/] Tambah Jadwal
[bold yellow]3[/] Ubah Jadwal
[bold yellow]4[/] Hapus Jadwal
[bold yellow]0[/] Kembali"""

# pesan berhasil di terminal
def pesan_berhasil(teks):
    console.print(Panel(teks, title="Berhasil", border_style="green"))

# ====================== function film =============================
# function lihat film
def lihat_film(service):
    daftar = service.daftar_film()
    if not daftar:
        console.print("[yellow]Belum ada film.[/]")
        return daftar

    tabel = Table(title="Daftar Film", header_style="bold cyan")
    tabel.add_column("ID")
    tabel.add_column("Judul")
    tabel.add_column("Durasi", justify="right")
    tabel.add_column("Genre")
    tabel.add_column("Harga", justify="right")

    for film in daftar:
        tabel.add_row(
            str(film.id),
            film.judul,
            f"{film.durasi} menit",
            film.genre,
            f"Rp{film.harga_dasar:,}",
        )
    console.print(tabel)
    return daftar

# function pilih film
def pilih_film(service):
    daftar = lihat_film(service)
    if not daftar:
        return None
    # choices membuat user hanya bisa memilih ID yang ada
    pilihan = [str(film.id) for film in daftar]
    return int(Prompt.ask("ID film", choices=pilihan))

# function input film
def input_film():
    judul = Prompt.ask("Judul")
    durasi = IntPrompt.ask("Durasi (menit)")
    genre = Prompt.ask("Genre")
    harga = IntPrompt.ask("Harga dasar")
    return judul, durasi, genre, harga

# function tambah film
def tambah_film(service):
    # tanda * membongkar empat data jadi empat argumen
    service.tambah_film(*input_film())
    pesan_berhasil("Film tersimpan")

# function ubah film
def ubah_film(service):
    id_film = pilih_film(service)
    if id_film is None:
        return
    service.ubah_film(id_film, *input_film())
    pesan_berhasil("Film diperbarui")

# function hapus film
def hapus_film(service):
    id_film = pilih_film(service)
    if id_film is None:
        return
    if Confirm.ask("Yakin hapus film ini?"):
        service.hapus_film(id_film)
        pesan_berhasil("Film dihapus")

# ====================== akhir function film =============================


# ====================== function jadwal =============================
# function lihat jadwal 
def lihat_jadwal(service):
    daftar = service.daftar_jadwal()
    if not daftar:
        console.print("[yellow]Belum ada jadwal.[/]")
        return daftar

    judul_film = {film.id: film.judul for film in service.daftar_film()}

    tabel = Table(title="Daftar Jadwal", header_style="bold yellow")
    tabel.add_column("ID")
    tabel.add_column("Film")
    tabel.add_column("Studio")
    tabel.add_column("Tanggal")
    tabel.add_column("Jam")

    for jadwal in daftar:
        tabel.add_row(
            str(jadwal.id),
            judul_film.get(jadwal.film_id, "-"),
            jadwal.studio,
            jadwal.tanggal,
            jadwal.jam,
        )
    console.print(tabel)
    return daftar

# function pilih jadwal 
def pilih_jadwal(service):
    daftar = lihat_jadwal(service)
    if not daftar:
        return None
    pilihan = [str(jadwal.id) for jadwal in daftar]
    return int(Prompt.ask("ID jadwal", choices=pilihan, console=console))

# function input waktu jadwal 
def input_waktu(label, format_waktu):
    while True:
        nilai = Prompt.ask(label, console=console).strip()
        try:
            return datetime.strptime(nilai, format_waktu).strftime(format_waktu)
        except ValueError:
            console.print("[red]Format tidak sesuai, coba lagi.[/]")

# function masukin jadwal 
def input_jadwal(service):
    id_film = pilih_film(service)
    if id_film is None:
        return None
    studio = Prompt.ask("Studio", console=console)
    tanggal = input_waktu("Tanggal (YYYY-MM-DD)", "%Y-%m-%d")
    jam = input_waktu("Jam (HH:MM)", "%H:%M")
    return id_film, studio, tanggal, jam

# function tambah jadwal 
def tambah_jadwal(service):
    data = input_jadwal(service)
    if data is None:
        return
    service.tambah_jadwal(*data)
    pesan_berhasil("Jadwal tersimpan")

# function ubah jadwal 
def ubah_jadwal(service):
    id_jadwal = pilih_jadwal(service)
    if id_jadwal is None:
        return
    data = input_jadwal(service)
    if data is None:
        return
    service.ubah_jadwal(id_jadwal, *data)
    pesan_berhasil("Jadwal diperbarui")

# function hapus jadwal 
def hapus_jadwal(service):
    id_jadwal = pilih_jadwal(service)
    if id_jadwal is None:
        return
    if Confirm.ask("Yakin hapus jadwal ini?", console=console):
        service.hapus_jadwal(id_jadwal)
        pesan_berhasil("Jadwal dihapus")

# function TAMPILKAN KURSI  
def tampilkan_kursi(service, kosong):
    baris_kursi = {}
    for kursi in service.DAFTAR_KURSI:
        if kursi in kosong:
            teks = f"[green]{kursi}[/]"
        else:
            teks = "[red]XX[/]"
        baris_kursi.setdefault(kursi[0], []).append(teks)

    isi = "\n".join("  ".join(deret) for deret in baris_kursi.values())
    console.print(Panel(isi, title="LAYAR", border_style="white", expand=False))

# function pesan tiket  
def pesan_tiket(service):
    id_jadwal = pilih_jadwal(service)
    if id_jadwal is None:
        return

    kosong = service.kursi_kosong(id_jadwal)
    if not kosong:
        console.print("[yellow]Semua kursi sudah terisi.[/]")
        return

    tampilkan_kursi(service, kosong)

    while True:
        teks = Prompt.ask("Kursi (pisahkan koma, contoh A1,A2)", console=console)
        # "d4, d5" dipecah jadi ["D4", "D5"], spasi dibuang dan dibuat huruf besar
        daftar_kursi = [k.strip().upper() for k in teks.split(",") if k.strip()]
        # membuang kursi dobel (A1,A1) tanpa mengubah urutan
        daftar_kursi = list(dict.fromkeys(daftar_kursi))
        tidak_tersedia = [k for k in daftar_kursi if k not in kosong]

        # keluar dari loop hanya kalau ada kursi dan semuanya tersedia
        if daftar_kursi and not tidak_tersedia:
            break
        if not daftar_kursi:
            console.print("[red]Pilih minimal satu kursi.[/]")
        else:
            console.print(f"[red]Tidak tersedia: {', '.join(tidak_tersedia)}[/]")

    jenis = Prompt.ask("Jenis tiket", choices=["reguler", "vip"], default="reguler", console=console)
    nama = Prompt.ask("Nama pemesan", console=console)

    # satu kursi = satu pesanan, jadi service dipanggil sekali per kursi
    for kursi in daftar_kursi:
        service.pesan_tiket(id_jadwal, kursi, jenis, nama)

    pesan_berhasil(f"{len(daftar_kursi)} tiket tersimpan: {', '.join(daftar_kursi)}")

# function lihat riwayat 
def lihat_riwayat(service):
    daftar = service.riwayat_pesanan()
    if not daftar:
        console.print("[yellow]Belum ada pesanan.[/]")
        return daftar

    tabel = Table(title="Riwayat Pesanan", header_style="bold blue")
    tabel.add_column("ID")
    tabel.add_column("Jadwal")
    tabel.add_column("Kursi")
    tabel.add_column("Pemesan")
    tabel.add_column("Jenis")
    tabel.add_column("Total", justify="right")
    tabel.add_column("Waktu")

    for pesanan in daftar:
        tabel.add_row(
            str(pesanan.id),
            str(pesanan.jadwal_id),
            pesanan.kursi,
            pesanan.nama_pelanggan,
            pesanan.jenis_tiket,
            f"Rp{pesanan.total_harga:,}",
            str(pesanan.waktu),
        )
    console.print(tabel)
    return daftar

# function batalkan pesanan 
def batalkan_pesanan(service):
    daftar = lihat_riwayat(service)
    if not daftar:
        return
    pilihan = [str(pesanan.id) for pesanan in daftar]
    id_pesanan = int(Prompt.ask("ID pesanan", choices=pilihan, console=console))
    if Confirm.ask("Yakin batalkan pesanan ini?", console=console):
        service.batalkan_pesanan(id_pesanan)
        pesan_berhasil("Pesanan dibatalkan, kursi kembali tersedia")




# ============ MENU =======================

def menu_film(service):
    aksi = {"1": lihat_film, "2": tambah_film, "3": ubah_film, "4": hapus_film}

    while True:
        console.print(Panel(MENU_FILM, title="[bold {GOLD}}]Kelola Film[/]", style=f" {GOLD} on {MIDNIGHT}"))
        pilihan = Prompt.ask(f"[bold {GOLD}]Pilih menu[/]", choices=["1", "2", "3", "4", "0"], console=console_utama)
        if pilihan == "0":
            return
        try:
            aksi[pilihan](service)
        except (BioskopError, ValueError) as error:
            console.print(Panel(str(error), title="Gagal", border_style="red"))

def menu_jadwal(service):
    aksi = {"1": lihat_jadwal, "2": tambah_jadwal, "3": ubah_jadwal, "4": hapus_jadwal}

    while True:
        console.print(Panel(MENU_JADWAL,  title="[bold white] Kelola Jadwal[/]", style=f"white on {MIDNIGHT}"))
        pilihan = Prompt.ask("[bold white]Pilih menu[/]", choices=["1", "2", "3", "4", "0"], console=console_utama)
        if pilihan == "0":
            return
        try:
            aksi[pilihan](service)
        except (BioskopError, ValueError) as error:
            console.print(Panel(str(error), title="Gagal", border_style="red"))

def menu_utama(service):
    while True:
        console.print(Panel(MENU_UTAMA, title=f"[bold {GOLD}]CineBali[/]", style=f"{GOLD} on {BURGUNDY}"))
        pilihan = Prompt.ask(f"[bold {GOLD}]Pilih menu[/]", choices=["1", "2", "3", "4", "5", "0"], console=console_utama, )
        if pilihan == "0":
            break
        try:
            if pilihan == "1":
                menu_film(service)
            elif pilihan == "2":
                menu_jadwal(service)
            elif pilihan == "3":
                pesan_tiket(service)
            elif pilihan == "4":
                lihat_riwayat(service)
            else:
                batalkan_pesanan(service)
        except (BioskopError, ValueError) as error:
            console.print(Panel(str(error), title="Gagal", border_style="red"))
