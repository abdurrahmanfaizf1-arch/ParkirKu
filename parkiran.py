import time
data_parkir = []
riwayat_parkir = []
kapasitas_pakir = 5

def parkir_tersedia(data_parkir):
    sisa = kapasitas_pakir - len(data_parkir)
    return sisa

def hitung_biaya(kendaraan):
    if kendaraan['jenis'] == "Motor":
                tarif_parkir = 2000
    elif kendaraan['jenis'] == "Mobil":
                tarif_parkir = 4000
            #hitung waktu parkir
    waktu_keluar = time.time()
    jam_keluar = time.strftime("%H:%M:%S", time.localtime(waktu_keluar))
    durasi_parkir = waktu_keluar - kendaraan['waktu masuk']
    #BIAYA PARKIR PER 10DETIK (UNTUK SIMULASI) : +1000 tiap 10detik
    biaya_parkir = tarif_parkir + (durasi_parkir//10 *1000)

     #BIAYA PARKIR PER JAM (UNTUK NYATA) : +1000 tiap jam
    #biaya_parkir = tarif_parkir + (durasi_parkir//3600*1000)

    print(f"\nJenis Kendaraan: {kendaraan['jenis']} \nJam Masuk: {kendaraan['jam masuk']} \nJam Keluar: {jam_keluar} \nDurasi Parkir: {durasi_parkir:.0f} detik \nBiaya Parkir : Rp.{biaya_parkir}")

def data_parkiran():
    sisa = parkir_tersedia(data_parkir)
    print(f"slot parkiran tersisa: {sisa}/{kapasitas_pakir}\n")

    print(" Kendaraan yang terpakir:")
    for kendaraan in data_parkir:
        nopol = kendaraan['nopol']
        jenis = kendaraan['jenis']
        jam_masuk = kendaraan['jam masuk']

        print(f"{nopol} | {jenis} | {jam_masuk}")

def cari_kendaraan():
    find=False
    while True:
        nopol = input("Masukkan Nopol Kendaraan: ").upper().strip()
        if nopol == "0":
            break
        for kendaraan in data_parkir:
            if kendaraan['nopol'] == nopol:
                print(f"kendaraan dengan nopol: {kendaraan['nopol']}, {kendaraan['jenis']}, Ditemukan! \nTerparkir Sejak: {kendaraan['jam masuk']}")
                find= True
                break    
        if find == True:
            break
        else:
            print("tidak ada kendaraan yng dimaksud!")   