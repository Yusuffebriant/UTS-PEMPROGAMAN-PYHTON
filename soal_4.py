def jadwal_hari(hari):
    """Menampilkan daftar mata kuliah berdasarkan hari yang diminta."""
    
    jadwal = {
        "Senin": ["Algoritma", "Struktur Data"],
        "Selasa": ["Basis Data", "Matematika Diskrit"],
        "Rabu": ["Pemrograman Python", "Kecerdasan Buatan"],
        "Kamis": ["Jaringan Komputer", "Sistem Operasi"],
        "Jumat": ["Pemrograman Web", "Manajemen Proyek"]
    }
    
    # Mengecek apakah hari ada di dalam dictionary
    if hari in jadwal:
        print(f"Jadwal kuliah hari {hari}:")
        for mata_kuliah in jadwal[hari]:
            print("-", mata_kuliah)
    else:
        print("Hari tidak ditemukan dalam jadwal.")

# pemanggilan 
jadwal_hari("Senin")