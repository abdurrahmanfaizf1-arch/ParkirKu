import kendaraan
import parkiran

def menu_utama():
    while True:
        print("\n" + "=" * 45)
        print("                 E-PARKIR\n      SISTEM MANAJEMEN PARKIR DIGITAL")
        print("\n" + "=" * 45 + "\n menu:")
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print(f"3. Data Parkir (aktif dan slot tersedia) ")
        print("4. Cari Kendaraan")
        print("5. Riwayat Parkir")
        print("6. Laporan Pendapatan")
        print("0. Keluar")

        print("=" * 45)


        pilihan = input("Pilih Menu:  ")
        if pilihan == "1":
            print("\n" + "=" * 45 )
            print("            CATAT KENDARAAN MASUK")  
            print("=" *45 )          
            kendaraan.kendaraan_masuk(parkiran.data_parkir)
            print("\n" + "="*45 )
        elif pilihan == "2":
            print("\n" + "=" * 45 )
            print("           TAGIH KENDARAAN KELUAR")  
            print("=" *45 )
            kendaraan.kendaraan_keluar(parkiran.data_parkir)
            print("\n" + "="*45 )
        elif pilihan == "3":
            print("\n" + "=" * 45 )
            print("                DATA PARKIRAN")  
            print("="* 45 )
            parkiran.data_parkiran()
            print("\n" + "=" *45 )
        elif pilihan == "4":
            print("\n" + "=" * 45 )
            print("                DATA PARKIRAN")  
            print("="* 45 )
            parkiran.cari_kendaraan()
            print("\n" + "=" *45 )
        elif pilihan == "5":
            print("Membaca Riwayat Parkir")
        elif pilihan == "6":
            print("Menampilkan Laporan Pendapatan Parkir")
        elif pilihan == "0":
            break
        else:
            print("Pilihan Tidak Tersedia!")

menu_utama()