import random
import time


class Game:
    def __init__(self):
        self.player = "Asep"
        self.debt = 1000  # target uang untuk melunasi hutang (satuan koin)
        self.jewelry = 5  # gram perhiasan sebagai modal
        self.cash = 0
        self.relationship = 0
        self.day = 1
        self.alive = True

    def print_intro(self):
        print("\n=== THE MYSTERY ADVENTURE BOT ===\n")
        print("Kisah tentang Asep, pemuda dari desa yang merantau ke kota")
        print("Tujuan: bantu orang tua melunasi hutang. Kamu hanya membawa 5 gram perhiasan sebagai modal.")
        print("Permainan berhenti saat hutang lunas. Ketik 'q' kapan saja untuk keluar cepat.\n")

    def status(self):
        print(f"[Hari {self.day}] Uang: {self.cash} koin | Perhiasan: {self.jewelry} g | Sisa hutang: {self.debt} koin | Hubungan: {self.relationship}")

    def sell_jewelry(self):
        print("Perhiasan bisa dijual per gram untuk mendapatkan uang cepat.")
        print(f"Kamu punya {self.jewelry} gram.")
        choice = input("Berapa gram yang ingin kamu jual? (angka) ").strip().lower()
        if choice in ("q","quit"):
            return False
        try:
            g = int(choice)
        except:
            print("Input tidak valid.")
            return True
        if g <= 0 or g > self.jewelry:
            print("Jumlah tidak tersedia.")
            return True
        price_per_gram = random.randint(150, 300)
        gained = g * price_per_gram
        self.jewelry -= g
        self.cash += gained
        print(f"Kamu menjual {g}g perhiasan seharga {price_per_gram} koin/g dan mendapatkan {gained} koin.")
        return True

    def do_job(self):
        jobs = [
            ("Buruh bangunan", (50, 120)),
            ("Ojek/kurir", (40, 100)),
            ("Jualan gorengan", (30, 90)),
            ("Membereskan kosan", (20, 60)),
        ]
        job = random.choice(jobs)
        pay = random.randint(*job[1])
        print(f"Kamu bekerja sebagai {job[0]} hari ini dan mendapatkan {pay} koin.")
        self.cash += pay
        # small chance of meeting someone helpful
        if random.random() < 0.15:
            print("Kamu bertemu penduduk kota yang ramah dan mendapat tip tambahan 20 koin.")
            self.cash += 20
        return True

    def explore(self):
        print("Kamu berjalan keliling kota dan bertemu beberapa karakter:")
        encounters = ["Pak RT", "Ibu kos", "Warga desa di kota", "Gadis kota (Lia)"]
        meet = random.choice(encounters)
        print(f"Kamu bertemu {meet}.")
        if meet == "Pak RT":
            print("Pak RT memberi informasi tentang pekerjaan harian.")
            if random.random() < 0.2:
                print("Pak RT tahu lokasi harta tersembunyi! Tapi dia hanya memberikan petunjuk samar.")
        elif meet == "Ibu kos":
            print("Ibu kos menawarkan pekerjaan membersihkan kamar untuk beberapa hari.")
            if random.random() < 0.2:
                print("Ibu kos jadi mentor kecil dan mengurangi biaya kos selama seminggu.")
        elif meet == "Warga desa di kota":
            print("Mereka rindu kampung halaman dan berbagi kabar serta peluang kerja.")
        else:
            print("Lia, gadis kota yang ramah dan cerdas, tersenyum padamu. Ada kemungkinan romansa berkembang.")
            self.romance_event()
        return True

    def romance_event(self):
        print("Lia menawarkan membantu bila kamu mau membantu tugas kecilnya.")
        choice = input("Mau bantu Lia? (y/n) ").strip().lower()
        if choice in ("q","quit"):
            return False
        if choice == 'y':
            success = random.random() < 0.7
            if success:
                print("Kamu membantu Lia dan kalian semakin dekat. Lia memberimu 50 koin sebagai ucapan terima kasih.")
                self.cash += 50
                self.relationship += 1
            else:
                print("Tugasnya berjalan canggung; Lia tersenyum malu tapi hubungan tak maju.")
        else:
            print("Kamu menolak membantu; Lia menghargai keputusanmu, hubungan netral.")
        return True

    def investigate_mystery(self):
        print("Kamu mencari misteri di kota... ada beberapa rumor: hantu di pohon, harta karun di kuburan.")
        choice = input("Mau periksa (1) Pohon angker, (2) Kuburan, (3) Abaikan? ").strip().lower()
        if choice in ("q","quit"):
            return False
        if choice == '1':
            print("Di pohon itu ada cerita seram. Kamu menelusuri dan menemukan sisa-sisa jimat.")
            if random.random() < 0.4:
                print("Ternyata itu jimat tua berisi koin! Kamu mendapatkan 120 koin.")
                self.cash += 120
            else:
                print("Kamu hanya menemukan tulang ayam dan ketakutan. Pulang dengan tangan hampa.")
        elif choice == '2':
            print("Di kuburan, suasana sunyi. Kamu menggali tempat yang dicurigai...")
            if random.random() < 0.25:
                print("Harta karun kecil ditemukan! Kamu mendapatkan 300 koin dan sedikit perhiasan.")
                self.cash += 300
                self.jewelry += 1
            else:
                print("Tidak ada harta — tapi kamu menemukan cerita lama yang bisa dijual ke penulis lokal.")
                self.cash += 50
        else:
            print("Kamu memilih tidak menyelidiki hari ini.")
        return True

    def pay_debt(self):
        if self.cash <= 0:
            print("Kamu tidak punya cukup uang untuk membayar.")
            return True
        print(f"Sisa hutang: {self.debt} koin. Uangmu: {self.cash} koin.")
        choice = input("Berapa banyak yang mau kamu gunakan untuk membayar? (angka) ").strip().lower()
        if choice in ("q","quit"):
            return False
        try:
            amt = int(choice)
        except:
            print("Input tidak valid.")
            return True
        if amt <= 0 or amt > self.cash:
            print("Jumlah tidak valid.")
            return True
        self.cash -= amt
        self.debt -= amt
        if self.debt <= 0:
            print("Selamat! Hutang telah lunas. Keluargamu di desa terbebas dari beban.")
            self.debt = 0
            return False
        else:
            print(f"Pembayaran diterima. Sisa hutang sekarang {self.debt} koin.")
        return True

    def main_loop(self):
        self.print_intro()
        while self.alive:
            self.status()
            print("Pilih aksi:")
            print("1) Jual perhiasan  2) Bekerja  3) Jelajah & Temui Orang  4) Romansa  5) Selidiki Misteri  6) Bayar Hutang  9) Istirahat/Quit")
            choice = input("Pilihan: ").strip().lower()
            if choice in ('q','9','quit','exit'):
                print("Kamu memilih berhenti sejenak. Sampai jumpa lagi.")
                break
            if choice == '1':
                cont = self.sell_jewelry()
                if cont is False: break
            elif choice == '2':
                cont = self.do_job()
                if cont is False: break
            elif choice == '3':
                cont = self.explore()
                if cont is False: break
            elif choice == '4':
                cont = self.romance_event()
                if cont is False: break
            elif choice == '5':
                cont = self.investigate_mystery()
                if cont is False: break
            elif choice == '6':
                cont = self.pay_debt()
                if cont is False:
                    # debt lunas
                    break
            else:
                print("Pilihan tidak dikenal.")
            # time passes
            self.day += 1
            # small daily expenses
            expense = random.randint(5, 20)
            self.cash = max(0, self.cash - expense)
            if self.day > 365:
                print("Sudah setahun merantau — waktunya pulang bila perlu.")
                # continue game; user decides


def main():
    game = Game()
    game.main_loop()


if __name__ == '__main__':
    main()