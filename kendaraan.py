import time
import parkiran

def kendaraan_masuk(data_parkir):
    #Cek Slot Parkir
    sisa = parkiran.parkir_tersedia(data_parkir)
    if sisa <= 0:
        print("               PARKIRAN PENUH!")
        return

    #input data yang dibutuhkan
    while True:
        nopol = input("Masukkan Plat Nomor Kendaraan:  ").upper().strip()
        if nopol == "0":
            print("kembali ke menu utama")
            return
        sama= False
        for kendaraan in parkiran.data_parkir:
            if kendaraan['nopol'] == nopol:
                print("Kendaraan Sudah di Parkiran!\n")
                sama=True
            elif kendaraan['nopol'] != nopol:
                sama=False
        if sama==False:
            break      

    while True:
        try:
            print (" Pilih Jenis Kendaraan:  \n1. Mobil \n2. Motor")
            pilih_kendaraan = int(input("Masukkan Jenis Kendaraan: "))
            if pilih_kendaraan == 1:
                jenis_kendaraan = "Mobil"
                break
            elif pilih_kendaraan == 2:
                jenis_kendaraan = "Motor"
                break
            else:
                print("Pilihan Tidak Tersedia!\n")
        except ValueError:
            print("Input Pilihan Berupa Angka\n")
        
    
    waktu_masuk = time.time()
    jam_masuk = time.strftime("%H:%M:%S", time.localtime(waktu_masuk))

    #simpan dalam dict<list
    kendaraan_baru = {
        'nopol': nopol,
        'jenis': jenis_kendaraan,
        'jam masuk':jam_masuk,
        'waktu masuk': waktu_masuk
        }
    data_parkir.append(kendaraan_baru)

    print(f"\nKendaraan Berhasil Dicatat:\n{kendaraan_baru['jenis']}, {kendaraan_baru['nopol']}, Masuk Pada Pukul: {jam_masuk}")

def kendaraan_keluar(data_parkir):
    #cari kendaraan
    while True:
        print("Masukkan Plat Nomor Kendaraan yang Keluar!")
        nopol_keluar = input("Nopol Kendaraan:  ").upper().strip()
        if nopol_keluar == "0":
            print("kembali ke menu utama")
            return

        kendaraan_keluar = None
        for kendaraan in data_parkir:
            if kendaraan['nopol'] == nopol_keluar:
                print("Kendaraan Ditemukan!")
                kendaraan_keluar = kendaraan
                break

        if kendaraan_keluar is not None:
            break
        else:
            print("Kendaraan Tidak Ditemukan!\n")

    #hitung biaya parkir
    biaya= parkiran.hitung_biaya(kendaraan_keluar)

    #hapus kendaraan dari list
    data_parkir.remove(kendaraan)
    print("\nTerimakasih, Hati-Hati di Jalan!\n")
