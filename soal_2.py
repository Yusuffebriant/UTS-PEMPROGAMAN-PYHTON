def hitung_setoran():
    #Meminta tiga angka satu satu
    setoran1 = int(input("Masukkan setoran minggu 1: "))
    setoran2 = int(input("Masukkan setoran minggu 2: "))
    setoran3 = int(input("Masukkan setoran minggu 3: "))

    #Cek validitas input (apakah ada yang <= 0)
    if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
        print("Input tidak valid.")
        return 

    #jumlahkan semuanya
    total_setoran = setoran1 + setoran2 + setoran3
    print(f"\nTotal setoran 3 minggu adalah: {total_setoran}")

    #Menampilkan kategori
    if total_setoran < 300000:
        print("Kategori setoran: rendah")
    elif total_setoran < 600000: 
        print("Kategori setoran: sedang")
    else: # 
        print("Kategori setoran: tinggi")
        
hitung_setoran()