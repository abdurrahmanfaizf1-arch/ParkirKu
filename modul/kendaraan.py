import time
from modul import parkiran

def kendaraan_masuk(data_parkir):
    #Cek Slot Parkir
    sisa = parkiran.parkir_tersedia(data_parkir)
    if sisa <= 0:
        print("               PARKIRAN PENUH!")
        return

    #minta input nopol, lalu cek apakah kendaraan ada di parkiran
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
                break
        if sama==False:
            break      

    #pilih jenis kendaraan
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
        
    #catat waktu masuk
    waktu_masuk = time.time()
    jam_masuk = time.strftime("%H:%M:%S", time.localtime(waktu_masuk))

    #generate nomor karcis
    nomor_karcis = parkiran.generate_nomor_karcis(data_parkir)
    #simpan dalam dict<list
    kendaraan_baru = {
        'nopol': nopol,
        'jenis': jenis_kendaraan,
        'jam masuk':jam_masuk,
        'waktu masuk': waktu_masuk,
        'nomor karcis': nomor_karcis
        }
    data_parkir.append(kendaraan_baru)

    #Cetak Karcis
    print(f"""
{"-"*45}
{"--- KARCIS PARKIR ---".center(45)}

Kendaraan Berhasil Dicatat:
nomor karcis: {f"{nomor_karcis}".center(45)}
jenis kendaraan: {kendaraan_baru['jenis']},
nopol kendaraan: {kendaraan_baru['nopol']},
Masuk Pada Pukul: {jam_masuk}

Tunjukkan karcis ini ke petugas saat keluar!
Jangan tinggalkan barang berharga 
di kendaraan anda!
{"-"*45}
""")

def kendaraan_keluar(data_parkir):
    #minta input nomor karcis
    while True:
        try:
            karcis=int(input("Masukkan Nomor Karcis:  "))
            if karcis == 0:
                print("kembali ke menu utama")
                return
            
            #cek apakah kendaraan ada
            kendaraan_keluar = None
            for kendaraan in data_parkir:
                if kendaraan['nomor karcis'] == karcis:
                    print("Kendaraan Ditemukan!")
                    kendaraan_keluar = kendaraan
                    break

            if kendaraan_keluar is not None:
                break
            else:
                print("Kendaraan Tidak Ditemukan!\n")
        except ValueError:
            print("Nomor Karcis Hanya Berupa Angka!")

    #hitung biaya parkir
    jam_keluar, durasi_parkir, biaya_parkir = parkiran.hitung_biaya(kendaraan_keluar)
    kendaraan_keluar['jam keluar'] = jam_keluar
    kendaraan_keluar['durasi'] = durasi_parkir
    kendaraan_keluar['biaya'] = biaya_parkir

    #cetak struk
    print(f"\n{"-"*45}\n{"STRUK PARKIRAN KENDARAAN KELUAR".center(45)}\n")
    print(f"""
Nomor Karcis   : {kendaraan_keluar['nomor karcis']}
Nomor Polisi   : {kendaraan_keluar['nopol']}
Jenis          : {kendaraan_keluar['jenis']}
Jam Masuk      : {kendaraan_keluar['jam masuk']}
Jam Keluar     : {kendaraan_keluar['jam keluar']}
Durasi         : {kendaraan_keluar['durasi']:.0f} detik
Biaya          : Rp.{kendaraan_keluar['biaya']:,.0f}
""")
    print(f"\n{"----- terimakasih, hati-hati dijalan -----".center(45)}")
    print(f"{"-"*45}\n")
    #simpan riwayat transaksi
    parkiran.riwayat_parkir.append(kendaraan_keluar.copy())

    #hapus kendaraan dari list
    data_parkir.remove(kendaraan_keluar)