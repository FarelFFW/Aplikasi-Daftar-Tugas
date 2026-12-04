daftar_tugas = []

# bagian fairuz validasi judul
def validasi_judul(judul):
    return len(judul.strip()) > 0

# bagian fairuz tandai selesai
def tandai_selesai(nomor):
    if 1 <= nomor <= len(daftar_tugas):
        daftar_tugas[nomor - 1]["selesai"] = True
        print(f"Tugas '{daftar_tugas[nomor - 1]['judul']} ditanda selesai.")
    else:
        print("Error: Nomor tugas tidak valid!")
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
        
# bagian fairuz pengujian
tambah_tugas("      ")
tambah_tugas("Mengerjakan laporan praktikum")
tambah_tugas("Push kode ke github")
tampilkan_tugas()
tandai_selesai(1)
tampilkan_tugas()