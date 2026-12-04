daftar_tugas = []

def validasi_judul(judul):
    return len(judul.strip()) > 0

def tandai_selesai(nomor):
    if 1 <= nomor <= len(daftar_tugas):
        daftar_tugas[nomor - 1]["selesai"] = True
        print(f"Tugas '{daftar_tugas[nomor - 1]['judul']} ditanda selesai.")
    else:
        print("Error: Nomor tugas tidak valid!")