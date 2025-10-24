def hitung_ongkir(berat_kg, kota, asuransi=False):
    """Layanan kirim “RapidSend”."""
    
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Surakarta": 13000
    }
    
    # Hitung ongkir dasar
    total = tarif_dasar[kota] + 2000 * berat_kg
    
    # Tambahkan biaya asuransi jika True
    if asuransi:
        total += 3000
        
    return total

# --- Contoh pemanggilan ---
print(hitung_ongkir(3, "Jakarta"))              # Tanpa asuransi
print(hitung_ongkir(5, "Surakarta", asuransi=True))  # Dengan asuransi
