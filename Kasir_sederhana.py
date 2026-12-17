from dataclasses import dataclass
from datetime import datetime


@dataclass
class ItemBelanja:
    nama: str
    harga: int
    qty: int

    @property
    def subtotal(self) -> int:
        return self.harga * self.qty


def format_rp(nominal: int) -> str:
    """Memformat angka menjadi format Rupiah seperti Rp15.000."""
    return f"Rp{nominal:,.0f}".replace(",", ".")


def input_teks_wajib(pesan: str) -> str:
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("[Error] Nama item tidak boleh kosong.")


def input_int_positif(pesan: str, minimal: int = 1) -> int:
    while True:
        mentah = input(pesan).strip().replace(".", "").replace(",", "")
        try:
            angka = int(mentah)
            if angka < minimal:
                print(f"[Error] Nilai minimal adalah {minimal}.")
                continue
            return angka
        except ValueError:
            print("[Error] Masukkan angka bulat yang valid.")


def tambah_item(keranjang: list[ItemBelanja]) -> None:
    print("\n--- TAMBAH ITEM BELANJA ---")
    nama = input_teks_wajib("Nama Item: ")
    harga = input_int_positif("Harga Satuan (Rp): ", minimal=1)
    qty = input_int_positif("Qty: ", minimal=1)

    # Jika nama item sama (case-insensitive) dan harga sama, gabungkan qty
    for item in keranjang:
        if item.nama.lower() == nama.lower() and item.harga == harga:
            item.qty += qty
            print(f"[Info] Qty '{item.nama}' diperbarui menjadi {item.qty}.")
            return

    keranjang.append(ItemBelanja(nama=nama, harga=harga, qty=qty))
    print(f"[Sukses] '{nama}' berhasil ditambahkan ke keranjang.")


def hitung_total(keranjang: list[ItemBelanja]) -> int:
    total = 0
    for item in keranjang:
        total += item.subtotal
    return total


def tampilkan_daftar_belanja(keranjang: list[ItemBelanja]) -> None:
    print("\nNo | Item         | Qty | Harga   | Subtotal")
    print("-" * 48)

    if not keranjang:
        print("Keranjang belanja masih kosong.")
        print("Total Bayar: Rp0")
        return

    for idx, item in enumerate(keranjang, start=1):
        nama_tampil = f"{item.nama:<12}" if len(item.nama) <= 12 else item.nama[:12]
        print(
            f"{idx:<2} | {nama_tampil} | {item.qty:<3} | "
            f"{format_rp(item.harga):<7} | {format_rp(item.subtotal)}"
        )

    print(f"Total Bayar: {format_rp(hitung_total(keranjang))}")


def proses_pembayaran(keranjang: list[ItemBelanja]) -> None:
    if not keranjang:
        print("\n[Error] Keranjang belanja kosong. Tambahkan item terlebih dahulu (Menu 1).")
        return

    tampilkan_daftar_belanja(keranjang)
    total_bayar = hitung_total(keranjang)

    while True:
        uang_bayar = input_int_positif("Masukkan Jumlah Uang Bayar (Rp): ", minimal=1)
        if uang_bayar < total_bayar:
            kurang = total_bayar - uang_bayar
            print(f"[Error] Uang bayar kurang {format_rp(kurang)}. Masukkan nominal yang cukup.")
        else:
            kembalian = uang_bayar - total_bayar
            cetak_struk(keranjang, total_bayar, uang_bayar, kembalian)
            keranjang.clear()
            print("[Info] Transaksi selesai. Keranjang telah dikosongkan.")
            break


def cetak_struk(
    keranjang: list[ItemBelanja],
    total_bayar: int,
    uang_bayar: int,
    kembalian: int,
) -> None:
    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\n" + "=" * 46)
    print("           STRUK PEMBAYARAN KASIR")
    print("=" * 46)
    print(f"Waktu : {waktu}")
    print("-" * 46)
    print("No | Item         | Qty | Harga   | Subtotal")
    print("-" * 46)

    for idx, item in enumerate(keranjang, start=1):
        nama_tampil = f"{item.nama:<12}" if len(item.nama) <= 12 else item.nama[:12]
        print(
            f"{idx:<2} | {nama_tampil} | {item.qty:<3} | "
            f"{format_rp(item.harga):<7} | {format_rp(item.subtotal)}"
        )

    print("-" * 46)
    print(f"Total Bayar : {format_rp(total_bayar)}")
    print(f"Uang Bayar  : {format_rp(uang_bayar)}")
    print(f"Kembalian   : {format_rp(kembalian)}")
    print("=" * 46)
    print("     Terima kasih telah berbelanja!")
    print("=" * 46)


def jalankan_kasir() -> None:
    keranjang: list[ItemBelanja] = []

    while True:
        print("\n=== SISTEM KASIR SEDERHANA (TERMINAL) ===")
        print("1. Tambah Item (Nama, Harga, Qty)")
        print("2. Tampilkan Daftar Belanja & Total")
        print("3. Proses Pembayaran & Cetak Struk")
        print("4. Keluar")

        pilihan = input("Pilih menu [1-4]: ").strip()

        if pilihan == "1":
            tambah_item(keranjang)
        elif pilihan == "2":
            tampilkan_daftar_belanja(keranjang)
        elif pilihan == "3":
            proses_pembayaran(keranjang)
        elif pilihan == "4":
            print("Keluar dari aplikasi kasir. Sampai jumpa!")
            break
        else:
            print("[Error] Pilihan tidak valid. Silakan pilih angka 1 sampai 4.")


if __name__ == "__main__":
    jalankan_kasir()