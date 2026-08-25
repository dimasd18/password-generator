import secrets
import string

def generate_password(panjang, pakai_huruf_besar, pakai_angka, pakai_simbol):
    """Generate password berdasarkan pilihan pengguna."""
    karakter = string.ascii_lowercase

    if pakai_huruf_besar:
        karakter += string.ascii_uppercase
    if pakai_angka:
        karakter += string.digits
    if pakai_simbol:
        karakter += "!@#$%^&*()-_=+[]{}|;:,.<>?"

    if not karakter:
        return None

    password = ''.join(secrets.choice(karakter) for _ in range(panjang))
    return password


def cek_kekuatan(password):
    """Cek kekuatan password."""
    skor = 0
    if len(password) >= 8:
        skor += 1
    if len(password) >= 12:
        skor += 1
    if any(c.isupper() for c in password):
        skor += 1
    if any(c.isdigit() for c in password):
        skor += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password):
        skor += 1

    if skor <= 2:
        return "🔴 Lemah"
    elif skor <= 3:
        return "🟡 Sedang"
    else:
        return "🟢 Kuat"


def tanya_ya_tidak(pertanyaan):
    """Tanya pengguna ya/tidak."""
    while True:
        jawaban = input(pertanyaan + " (y/n): ").lower().strip()
        if jawaban in ["y", "n"]:
            return jawaban == "y"
        print("⚠️  Masukkan y atau n!\n")


def main():
    print("=" * 35)
    print("   🔐 PASSWORD GENERATOR")
    print("=" * 35)

    while True:
        print("\n1. Buat password baru")
        print("2. Keluar")

        pilihan = input("\nPilihan: ").strip()

        if pilihan == "1":
            try:
                panjang = int(input("\nPanjang password (8-32): "))
                if panjang < 8 or panjang > 32:
                    print("⚠️  Panjang harus antara 8-32!\n")
                    continue
            except ValueError:
                print("⚠️  Masukkan angka yang valid!\n")
                continue

            print()
            huruf_besar = tanya_ya_tidak("Pakai huruf besar (A-Z)?")
            angka = tanya_ya_tidak("Pakai angka (0-9)?")
            simbol = tanya_ya_tidak("Pakai simbol (!@#$...)?")

            password = generate_password(panjang, huruf_besar, angka, simbol)
            kekuatan = cek_kekuatan(password)

            print(f"\n✅ Password kamu:")
            print(f"   {password}")
            print(f"   Kekuatan: {kekuatan}\n")

        elif pilihan == "2":
            print("\n👋 Sampai jumpa!")
            break

        else:
            print("⚠️  Pilihan tidak valid!\n")


if __name__ == "__main__":
    main()
