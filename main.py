daftar_tugas = []

# bagian farel: tambah tugas
def tambah_tugas(judul):
    if not validasi_judul(judul):
        print("Error: Judul tugas tidak boleh kosong!")
        return
    daftar_tugas.append({"judul": judul.strip(), "selesai": False})
    print(f"Tugas '{judul.strip()}' berhasil ditambahkan.")
    
    
# bagian farel: tampilkan daftar tugas 
def tampilkan_tugas():
    if not daftar_tugas:
        print("Daftar tugas masih kosong.")
        return
    print("\n--- Daftar Tugas ---")
    for i, tugas in enumerate(daftar_tugas, start = 1):
        status = "Selesai" if tugas["selesai"] else "Belum"
        print(f"{i}. [{status}] {tugas['judul']}")