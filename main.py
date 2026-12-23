from modul import kendaraan, parkiran

def menu_utama():
    while True:
        #Header aplikasi
        print("\n" + "=" * 45)
        print(f"{"E-PARKIR".center(45)}\n{"SISTEM MANAJEMEN PARKIR DIGITAL".center(45)}")
        print("\n" + "=" * 45 + "\n menu:")

        #tampilkan pilihan menu
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print(f"3. Data Parkir (aktif dan slot tersedia) ")
        print("4. Cari Kendaraan")
        print("5. Laporan Pendapatan")
        print("0. Keluar")

        print("=" * 45)

        #minta input menu
        pilihan = input("Pilih Menu:  ")
        print(f"{"-"*45} \n")
        if pilihan == "1":
            print("\n" + "=" * 45 )
            print("CATAT KENDARAAN MASUK".center(45))  
            print("=" *45 )          
            kendaraan.kendaraan_masuk(parkiran.data_parkir)
            print("\n" + "="*45 )
        elif pilihan == "2":
            print("\n" + "=" * 45 )
            print("TAGIH KENDARAAN KELUAR".center(45))  
            print("=" *45 )
            kendaraan.kendaraan_keluar(parkiran.data_parkir)
            print("\n" + "="*45 )
        elif pilihan == "3":
            print("\n" + "=" * 45 )
            print("DATA PARKIRAN".center(45))  
            print("="* 45 )
            parkiran.data_parkiran()
            print("\n" + "=" *45 )
        elif pilihan == "4":
            print("\n" + "=" * 45 )
            print("CARI KENDARAAN".center(45))  
            print("="* 45 )
            parkiran.cari_kendaraan()
            print("\n" + "=" *45 )
        elif pilihan == "5":
            print("\n" + "=" * 45 )
            print("LAPORAN KEUANGAN".center(45))
            print("="* 45 )
            parkiran.laporan_pendapatan(parkiran.riwayat_parkir)
            print("\n" + "=" *45 )
        elif pilihan == "0":
            print("Keluar Dari Aplikasi")
            break
        else:
            print("Pilihan Tidak Tersedia!")

menu_utama()