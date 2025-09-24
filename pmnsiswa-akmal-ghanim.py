# 1. Definisikan class 'Siswa'
#    Class ini berfungsi sebagai 'cetak biru' untuk setiap objek siswa
class Siswa:
    def __init__(self, nama, kelas, pelajaran, jurusan):
        """
        Method konstruktor yang dipanggil saat objek dibuat.
        Menginisialisasi nama, kelas, dan list kosong untuk nilai.
        """
        self.nama = nama
        self.kelas = kelas
        self.pelajaran = pelajaran
        self.jurusan = jurusan
        self.daftar_nilai = [] # List untuk menyimpan nilai

    def tambah_nilai(self, nilai):
        """
        Method untuk menambahkan nilai ke dalam daftar_nilai.
        """
        self.daftar_nilai.append(nilai)

    def hitung_rata_rata(self):
        """
        Method untuk menghitung rata-rata nilai siswa.
        """
        if not self.daftar_nilai:
            return 0
        return sum(self.daftar_nilai) / len(self.daftar_nilai)

# Definisikan mata pelajaran untuk setiap jurusan
MATA_PELAJARAN = {
    "RPL": ["Pemrograman Dasar", "Basis Data", "Web Programming"],
    "DKV": ["Desain Grafis", "Fotografi", "Animasi 2D"],
    "AKL": ["Akuntansi Dasar", "Perbankan", "Perpajakan"],
    "BR": ["Pemasaran", "Manajemen Bisnis", "Komunikasi Bisnis"],
    "ANIMASI": ["Animasi 2D", "Animasi 3D", "Desain Karakter"],
    "MP": ["Administrasi Perkantoran", "Korespondensi", "Kearsipan"]
}

NAMA_SEKOLAH = "SMKN 6 JAKARTA"

def main():
    """
    Fungsi utama yang menjalankan alur program.
    """
    daftar_siswa = []

    print("\n" + "="*40)
    print(f" SISTEM PENDATAAN NILAI {NAMA_SEKOLAH}  ")
    print("="*40)

    while True:
        print("\n--- Masukkan Data Siswa Baru ---")
        nama_siswa = input("Nama siswa: ")
        
        kelas_input = input("Kelas: ")
        
        parts = kelas_input.split()
        if len(parts) >= 2:
            jurusan = parts[-1].upper()  
        else:
            while True:
                jurusan = input("Jurusan (RPL/DKV/AKL/BR/ANIMASI/MP): ").upper()
                if jurusan in MATA_PELAJARAN:
                    break
                print(f"Jurusan tidak ada. Pilih dari: {', '.join(MATA_PELAJARAN.keys())}")
            kelas_input = f"{kelas_input} {jurusan}"

        siswa_baru = Siswa(nama_siswa, kelas_input, "", jurusan)

        # Loop untuk input nilai mata pelajaran jurusan
        mata_pelajaran_jurusan = MATA_PELAJARAN.get(jurusan, ["Mata Pelajaran 1", "Mata Pelajaran 2", "Mata Pelajaran 3"])
        for mapel in mata_pelajaran_jurusan:
            while True:
                try:
                    nilai_input = input(f"Masukkan nilai {mapel}: ")
                    nilai = float(nilai_input)
                    siswa_baru.tambah_nilai(nilai)
                    break
                except ValueError:
                    print("Input tidak valid. Masukkan angka.")

        daftar_siswa.append(siswa_baru)

        lanjut = input("Apakah Anda ingin memasukkan data siswa lain? (ya/tidak): ")
        if lanjut.lower() != 'ya':
            break

    print("\n" + "="*40)
    print("           LAPORAN NILAI SISWA           ")
    print("="*40)
    
    # Loop untuk menampilkan data dari setiap siswa
    for siswa in daftar_siswa:
        rata_rata = siswa.hitung_rata_rata()
        print(f"\nNama: {siswa.nama}")
        print(f"Kelas: {siswa.kelas}")
        print(f"Daftar Nilai Jurusan: {siswa.daftar_nilai}")
        print(f"Rata-rata Nilai Jurusan: {rata_rata:.2f}")

# Jalankan fungsi utama
if __name__ == "__main__":
    main()
