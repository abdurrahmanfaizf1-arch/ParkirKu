import time
import random
import datetime
import os
data_parkir = []
riwayat_parkir = []
kapasitas_pakir = 5

def parkir_tersedia(data_parkir):
    sisa = kapasitas_pakir - len(data_parkir)
    return sisa

def hitung_biaya(kendaraan):
    #tentukan tarif berdasarkan jenis kendaraan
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

    hasil = jam_keluar, durasi_parkir, biaya_parkir
    return hasil

def data_parkiran():
    #tampilkan status parkiran yang tersedia
    sisa = parkir_tersedia(data_parkir)
    print(f"slot parkiran tersisa: {sisa}/{kapasitas_pakir}\n")

    #tampilkan rincian parkiran saat ini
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
            print(" kembali ke menu utama")
            break
        for kendaraan in data_parkir:
            if kendaraan['nopol'] == nopol:
                print(f"\n{"-"*45}")
                print(f" kendaraan dengan nopol: {kendaraan['nopol']},\n jenis: {kendaraan['jenis']}, \n Ditemukan! \nTerparkir Sejak: {kendaraan['jam masuk']}")
                print(f"\n{"-"*45}")
                find=True
                break    
        if find == False:
            print("Kendaraan Tidak Ditemukan")

def generate_nomor_karcis(data_parkir):
    while True:
        #buat 3 digit random
        nomor_karcis = random.randint(100, 999)

        # Periksa apakah nomor karcis sudah digunakan
        sudah_digunakan = False
        for kendaraan in data_parkir:
            if kendaraan['nomor karcis'] == nomor_karcis:
                sudah_digunakan = True
                break
        if sudah_digunakan == False:
            return nomor_karcis 
  
def laporan_pendapatan(riwayat_parkir):
    #cek ada transaksi atau tidak
    if len(riwayat_parkir) == 0:
        print("\nBelum ada transaksi parkir!")
        return

    #informasi waktu laporan
    haritgl = datetime.datetime.now()
    kalender = haritgl.strftime("%d-%m-%Y")

    #hitung ringkasan transaksi
    total_transaksi = len(riwayat_parkir)
    jumlah_motor = 0
    jumlah_mobil = 0
    total_pendapatan = 0

    for kendaraan in riwayat_parkir:
        total_pendapatan += kendaraan['biaya']
        if kendaraan['jenis'] == "Motor":
            jumlah_motor += 1
        elif kendaraan['jenis'] == "Mobil":
            jumlah_mobil += 1

    #nama fiel laporn
    nama_file = f"Laporan Pendapatan {kalender} E-Parkir.txt"
    lokasi_file = os.path.join("data", nama_file)

    #bikin file laporan
    try:
        with open(lokasi_file, "w", encoding="utf-8") as isi:

            # Header laporan
            isi.write("=" * 60 + "\n")
            isi.write("LAPORAN PENDAPATAN PARKIR".center(60))
            isi.write("E-PARKIR".center(60))
            isi.write("=" * 60 + "\n")
            isi.write(f"Tanggal: {kalender}\n")

            # Ringkasan transaksi
            isi.write("\nRINGKASAN TRANSAKSI\n")
            isi.write("-" * 60 + "\n")
            isi.write(f"Total Transaksi  : {total_transaksi}\n")
            isi.write(f"Jumlah Motor     : {jumlah_motor}\n")
            isi.write(f"Jumlah Mobil     : {jumlah_mobil}\n")
            isi.write(f"Total Pendapatan : Rp{total_pendapatan:,.0f}\n")

            # Rincian transaksi
            isi.write("\nRINCIAN TRANSAKSI\n")
            isi.write("-" * 60 + "\n")

            for nomor, kendaraan in enumerate(riwayat_parkir, start=1):
                isi.write(f"\nTransaksi ke-{nomor}\n")
                isi.write(f"    Nomor Polisi   : {kendaraan['nopol']}\n")
                isi.write(f"    Jenis          : {kendaraan['jenis']}\n")
                isi.write(f"    Jam Masuk      : {kendaraan['jam masuk']}\n")
                isi.write(f"    Jam Keluar     : {kendaraan['jam keluar']}\n")
                isi.write(f"    Durasi         : {kendaraan['durasi']:.0f} detik\n")
                isi.write(f"    Biaya          : Rp{kendaraan['biaya']:,.0f}\n")
                isi.write("-" * 60 + "\n")

            #footer
            isi.write("\nLAPORAN SELESAI".center(60) + "\n")
            isi.write("=" * 60 + "\n")

        #tampilkan status pembuatan file di terminal
        print("\nLaporan berhasil dibuat!")
        print(f"Nama file disimpan: {nama_file}")

    except OSError as error:
        print(f"Gagal membuat laporan: {error}")
