import json
import os

class TabunganSantri:
    def __init__(self, nama: str, nis: str, saldo_awal: int = 0):
        self.nama: str = nama
        self.nis: str = nis
        # Encapsulation: Saldo dibuat private dengan dua garis bawah
        self.__saldo: int = saldo_awal 

    def setor(self, jumlah: int) -> bool:
        if jumlah > 0:
            self.__saldo += jumlah
            return True
        return False

    def tarik(self, jumlah: int) -> bool:
        # Validasi: Saldo harus cukup
        if 0 < jumlah <= self.__saldo:
            self.__saldo -= jumlah
            return True
        return False

    def cek_saldo(self) -> int:
        return self.__saldo

    # Method untuk nyimpen data ke JSON
    def to_dict(self) -> dict:
        return {
            "nama": self.nama,
            "nis": self.nis,
            "saldo": self.__saldo
        }

def save_data(data_tabungan: dict):
    with open("database_tabungan.json", "w") as f:
        json.dump(data_tabungan, f, indent=4)

def load_data() -> dict:
    if os.path.exists("database_tabungan.json"):
        with open("database_tabungan.json", "r") as f:
            return json.load(f)
    return {}

def main():
    database = load_data()
    print("=== SISTEM TABUNGAN DIGITAL SANTRI ===")
    
    nis = input("Masukkan NIS: ")
    
    if nis in database:
        user_data = database[nis]
        akun = TabunganSantri(user_data['nama'], user_data['nis'], user_data['saldo'])
        print(f"Selamat datang kembali, {akun.nama}!")
    else:
        nama = input("Data baru! Masukkan Nama: ")
        akun = TabunganSantri(nama, nis)
        print(f"Akun baru berhasil dibuat untuk {nama}.")

    while True:
        print("\n--- MENU ---")
        print("1. Cek Saldo")
        print("2. Setor Tunai")
        print("3. Tarik Tunai")
        print("4. Keluar & Simpan")
        
        pilihan = input("Pilih menu (1-4): ")

        # Validasi Input: Memastikan user memasukkan angka
        try:
            if pilihan == "1":
                print(f"Saldo saat ini: Rp{akun.cek_saldo()}")

            elif pilihan == "2":
                nominal = int(input("Masukkan jumlah setor: "))
                if akun.setor(nominal):
                    print("Setoran berhasil!")
                else:
                    print("Jumlah tidak valid.")

            elif pilihan == "3":
                nominal = int(input("Masukkan jumlah tarik: "))
                if akun.tarik(nominal):
                    print("Penarikan berhasil!")
                else:
                    print("Gagal: Saldo tidak cukup atau nominal salah.")

            elif pilihan == "4":
                # Simpan ke database sebelum keluar
                database[akun.nis] = akun.to_dict()
                save_data(database)
                print("Data tersimpan. Syukron!")
                break
            else:
                print("Pilihan tidak ada.")
        
        except ValueError:
            print("Error: Masukkan angka yang benar!")

if __name__ == "__main__":
    main()