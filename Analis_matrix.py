def baca_int(pesan: str, min_val: int | None = None, max_val: int | None = None) -> int:
    """Membaca input bilangan bulat dengan validasi tipe data dan batas nilai."""
    while True:
        raw = input(pesan).strip()
        try:
            nilai = int(raw)
            if min_val is not None and nilai < min_val:
                print(f"Error: Nilai minimal adalah {min_val}.")
                continue
            if max_val is not None and nilai > max_val:
                print(f"Error: Nilai maksimal adalah {max_val}.")
                continue
            return nilai
        except ValueError:
            print("Error: Input harus berupa bilangan bulat valid.")


def baca_angka(pesan: str) -> float:
    """Membaca input angka (int/float) dengan penanganan kesalahan input."""
    while True:
        raw = input(pesan).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Error: Input elemen harus berupa angka valid.")


def format_angka(nilai: float) -> str:
    """Menampilkan bilangan bulat tanpa .0 jika memang bulat."""
    return str(int(nilai)) if nilai.is_integer() else f"{nilai:.2f}"


def input_matriks(baris: int, kolom: int) -> list[list[float]]:
    """Mengisi matriks 2D sesuai format baris pada contoh tampilan."""
    matriks: list[list[float]] = []
    for i in range(baris):
        row: list[float] = []
        bagian_prompt: list[str] = []
        for j in range(kolom):
            nilai = baca_angka(f"Input elemen [{i}][{j}]: ")
            row.append(nilai)
            bagian_prompt.append(f"Input elemen [{i}][{j}]: {format_angka(nilai)}")
        print(" | ".join(bagian_prompt))
        matriks.append(row)
    return matriks


def hitung_statistik(matriks: list[list[float]]) -> tuple[float, float, float]:
    """Menghitung total, rata-rata, dan nilai maksimum dari array 2D."""
    total = 0.0
    jumlah_elemen = 0
    maksimum = matriks[0][0]

    for baris in matriks:
        for elemen in baris:
            total += elemen
            jumlah_elemen += 1
            if elemen > maksimum:
                maksimum = elemen

    rata_rata = total / jumlah_elemen
    return total, rata_rata, maksimum


def tampilkan_hasil(total: float, rata_rata: float, maksimum: float) -> None:
    """Menampilkan ringkasan perhitungan sesuai contoh terminal."""
    print(
        f"Total = {format_angka(total)} | "
        f"Rata-rata = {rata_rata:.2f} | "
        f"Nilai Maksimum = {format_angka(maksimum)}"
    )


def jalankan_analisis() -> None:
    print("=== APLIKASI ANALISIS NILAI MATRIK / ARRAY (CLI) ===")
    baris = baca_int("Masukkan jumlah baris (1-5): ", min_val=1, max_val=5)
    kolom = baca_int("Masukkan jumlah kolom (1-5): ", min_val=1, max_val=5)

    matriks = input_matriks(baris, kolom)
    total, rata_rata, maksimum = hitung_statistik(matriks)
    tampilkan_hasil(total, rata_rata, maksimum)


def main() -> None:
    while True:
        print("\n--- MENU UTAMA ---")
        print("1. Analisis Matriks / Array 2D")
        print("2. Keluar")
        pilihan = input("Pilih menu (1/2): ").strip()

        if pilihan == "1":
            jalankan_analisis()
        elif pilihan == "2":
            print("Program selesai. Terima kasih.")
            break
        else:
            print("Error: Pilihan menu tidak valid. Masukkan 1 atau 2.")


if __name__ == "__main__":
    main()