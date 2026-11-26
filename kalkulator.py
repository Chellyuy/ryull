import math


def format_angka(nilai):
    if isinstance(nilai, float):
        if abs(nilai - round(nilai, 12)) < 1e-12:
            nilai = round(nilai, 12)
        if nilai == int(nilai):
            return str(int(nilai))
    return str(nilai).replace(".", ",")


def parse_angka(teks):
    return float(teks.strip().replace(",", "."))


def konversi_satuan():
    print("\n--- KONVERSI SATUAN ---")
    print("1. m -> cm")
    print("2. cm -> m")
    print("3. km -> m")
    print("4. kg -> g")
    print("5. g -> kg")
    print("6. jam -> menit")
    print("7. menit -> detik")
    pilih = input("Pilih (1-7): ").strip()
    try:
        nilai = parse_angka(input("Masukkan nilai: "))
    except ValueError:
        print("Input angka tidak valid.")
        return

    faktor = {
        "1": 100,
        "2": 0.01,
        "3": 1000,
        "4": 1000,
        "5": 0.001,
        "6": 60,
        "7": 60,
    }
    if pilih in faktor:
        hasil = nilai * faktor[pilih]
        print(f"Hasil konversi: {format_angka(hasil)}")
    else:
        print("Pilihan konversi tidak tersedia.")


def kalkulator_hp():
    is_radian = True
    riwayat = []

    print("=== KALKULATOR ILMIAH & SERBAGUNA (HP) ===")
    print("Ketik 'menu' untuk lihat daftar perintah, 'keluar' untuk berhenti.")

    while True:
        mode_str = "RAD" if is_radian else "DEG"
        print(f"\n[Mode Sudut: {mode_str}]")
        print("Dasar   : +  -  *  /  %  ^ (pangkat)")
        print("Ilmiah  : sqrt  abs  sin  cos  tan  ln  log  inv (1/x)  sign (+/-)")
        print("Konstanta: pi, e | Lainnya: mode (Rad/Deg), konversi, riwayat, keluar")

        perintah = input("Pilih operasi: ").strip().lower()

        if perintah == "keluar":
            print("Selesai. Terima kasih!")
            break
        elif perintah == "mode":
            is_radian = not is_radian
            print("Mode diubah ke:", "RAD" if is_radian else "DEG")
            continue
        elif perintah == "riwayat":
            print("\n--- RIWAYAT ---")
            if not riwayat:
                print("Belum ada riwayat.")
            else:
                for i, item in enumerate(riwayat, 1):
                    print(f"{i}. {item}")
            continue
        elif perintah == "konversi":
            konversi_satuan()
            continue

        
        if perintah in ("sqrt", "abs", "sin", "cos", "tan", "ln", "log", "inv", "sign"):
            try:
                x = parse_angka(input("Masukkan angka (bisa pakai 'pi' atau 'e'): "))
            except ValueError:
                raw = input("Masukkan angka lagi (misal 3.14): ").strip().lower()
                if raw == "pi":
                    x = math.pi
                elif raw == "e":
                    x = math.e
                else:
                    print("Input tidak valid.")
                    continue

            try:
                if perintah == "sqrt":
                    if x < 0:
                        print("Error: Akar bilangan negatif.")
                        continue
                    hasil = math.sqrt(x)
                    catatan = f"√({format_angka(x)}) = {format_angka(hasil)}"
                elif perintah == "abs":
                    hasil = abs(x)
                    catatan = f"|{format_angka(x)}| = {format_angka(hasil)}"
                elif perintah == "sin":
                    sudut = x if is_radian else math.radians(x)
                    hasil = math.sin(sudut)
                    catatan = f"sin({format_angka(x)} {mode_str}) = {format_angka(hasil)}"
                elif perintah == "cos":
                    sudut = x if is_radian else math.radians(x)
                    hasil = math.cos(sudut)
                    catatan = f"cos({format_angka(x)} {mode_str}) = {format_angka(hasil)}"
                elif perintah == "tan":
                    sudut = x if is_radian else math.radians(x)
                    hasil = math.tan(sudut)
                    catatan = f"tan({format_angka(x)} {mode_str}) = {format_angka(hasil)}"
                elif perintah == "ln":
                    if x <= 0:
                        print("Error: ln hanya untuk angka > 0.")
                        continue
                    hasil = math.log(x)
                    catatan = f"ln({format_angka(x)}) = {format_angka(hasil)}"
                elif perintah == "log":
                    if x <= 0:
                        print("Error: log hanya untuk angka > 0.")
                        continue
                    hasil = math.log10(x)
                    catatan = f"log({format_angka(x)}) = {format_angka(hasil)}"
                elif perintah == "inv":
                    if x == 0:
                        print("Error: Tidak bisa membagi 1 dengan 0.")
                        continue
                    hasil = 1 / x
                    catatan = f"1/({format_angka(x)}) = {format_angka(hasil)}"
                elif perintah == "sign":
                    hasil = -x
                    catatan = f"+/-({format_angka(x)}) = {format_angka(hasil)}"

                print("Hasil:", catatan)
                riwayat.append(catatan)
            except Exception as e:
                print("Terjadi kesalahan:", e)

        
        elif perintah in ("+", "-", "*", "/", "%", "^"):
            try:
                bil1 = parse_angka(input("Bilangan 1: "))
                bil2 = parse_angka(input("Bilangan 2: "))
            except ValueError:
                print("Input harus berupa angka.")
                continue

            if perintah == "+":
                hasil = bil1 + bil2
            elif perintah == "-":
                hasil = bil1 - bil2
            elif perintah == "*":
                hasil = bil1 * bil2
            elif perintah == "/":
                if bil2 == 0:
                    print("Error: Pembagian dengan nol tidak diperbolehkan.")
                    continue
                hasil = bil1 / bil2
            elif perintah == "%":
                if bil2 == 0:
                    print("Error: Modulus dengan nol tidak diperbolehkan.")
                    continue
                hasil = bil1 % bil2
            elif perintah == "^":
                hasil = bil1 ** bil2

            catatan = f"{format_angka(bil1)} {perintah} {format_angka(bil2)} = {format_angka(hasil)}"
            print("Hasil:", catatan)
            riwayat.append(catatan)
        else:
            print("Operasi tidak dikenali. Silakan coba lagi.")


if __name__ == "__main__":
    kalkulator_hp()