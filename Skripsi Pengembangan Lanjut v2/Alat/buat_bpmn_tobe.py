"""Bangkitkan draf BPMN to-be (BPMN 2.0 + DI, dapat dibuka di Camunda Modeler).

Pemakaian (dari folder "Skripsi Pengembangan Lanjut v2"):
    python Alat/buat_bpmn_tobe.py
    python Alat/render_bpmn_png.py TO-BE-1-Pelaporan-Progres TO-BE-2-Pencatatan-Pembayaran TO-BE-3-Koreksi-Penghapusan
Keluaran: Proposal/Gambar/BPMN/TO-BE-*.bpmn

Isi mengikuti Draf Bab 4 (4.3-4.5) dan matriks hak akses usulan. Bagian yang masih
menunggu jawaban kunjungan 1 ditandai "[konfirmasi Axx]" agar terlihat saat tinjauan daring.
"""
from buat_bpmn import build


def main():
    # -------------------------------------------------------- 1. Pelaporan progres
    build(
        "TO-BE-1-Pelaporan-Progres", "Pelaporan progres pembangunan (to-be)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Tek", "Tim teknis (akun perorangan, proyek yang ditugaskan)", 230),
                ("L_Sys", "PodoRukun Track", 270),
                ("L_Rev", "Pemeriksa [konfirmasi A2.2]", 170),
            ]),
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
        ],
        nodes=[
            ("S1", "start", "Pekerjaan tahap di lapangan berjalan", "L_Tek", 0, 25),
            ("T1", "task", "Memeriksa lapangan dan memotret", "L_Tek", 1, 25),
            ("T2", "task", "Masuk dengan akun perorangan", "L_Tek", 2, 25),
            ("T3", "task", "Mengisi ajuan progres dan mengunggah foto", "L_Tek", 3, 25),
            ("F1", "task", "Memperbaiki ajuan sesuai catatan", "L_Tek", 7, 25),
            ("Y1", "task", "Memeriksa hak peran dan penugasan proyek", "L_Sys", 4, -50),
            ("Y2", "task", "Menyimpan ajuan (belum terbit) dan mencatat audit", "L_Sys", 5, -50),
            ("Y4", "task", "Mengubah status menjadi dikembalikan dan mencatat audit", "L_Sys", 7, -50),
            ("G2", "xor", "Penyetuju sama dengan pengaju?", "L_Sys", 9, -50),
            ("Y5", "task", "Menerbitkan progres dan mencatat audit", "L_Sys", 10, -50),
            ("Y6", "task", "Mengirim notifikasi ke pembeli unit", "L_Sys", 11, -50),
            ("E1", "end", "Progres terbit di aplikasi pembeli", "L_Sys", 12, -50),
            ("E2", "end", "Persetujuan ditolak dan dicatat", "L_Sys", 10, 75),
            ("R1", "task", "Memeriksa isi dan foto ajuan", "L_Rev", 6),
            ("G1", "xor", "Keputusan pemeriksa?", "L_Rev", 7),
            ("R2", "task", "Menyetujui ajuan", "L_Rev", 8),
            ("B1", "task", "Menerima notifikasi dan melihat progres terbit", "L_Beli", 11),
        ],
        flows=[("S1", "T1", ""), ("T1", "T2", ""), ("T2", "T3", ""), ("T3", "Y1", ""), ("Y1", "Y2", ""),
               ("Y2", "R1", ""), ("R1", "G1", ""), ("G1", "Y4", "kembalikan"), ("G1", "R2", "setujui"), ("R2", "G2", ""),
               ("Y4", "F1", ""), ("F1", "T3", ""), ("G2", "Y5", "tidak"), ("G2", "E2", "ya"),
               ("Y5", "Y6", ""), ("Y6", "E1", "")],
        msgs=[("Y6", "B1", "notifikasi progres")],
        notes=[
            ("N1", "Revisi atas progres terbit melewati alur yang sama; pembeli tetap melihat versi terbit terakhir", "T3", "right"),
            ("N2", "Aksi di luar hak atau di luar proyek yang ditugaskan ditolak dan dicatat", "Y1", "below"),
            ("N3", "Tindak lanjut ajuan yang ditolak [konfirmasi A2.3]", "F1", "right"),
        ],
        label_below=("G1",),
    )

    # -------------------------------------------------------- 2. Pencatatan pembayaran
    build(
        "TO-BE-2-Pencatatan-Pembayaran", "Pencatatan pembayaran (to-be)",
        pools=[
            ("P_Beli", "Pembeli", [("L_Beli", "Pembeli")]),
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Keu", "Keuangan (akun perorangan, proyek yang ditugaskan)", 240),
                ("L_Sys", "PodoRukun Track", 260),
            ]),
        ],
        nodes=[
            ("B1", "task", "Membayar dan mengirim bukti pembayaran", "L_Beli", 0),
            ("B2", "task", "Melihat riwayat pembayaran", "L_Beli", 5),
            ("S1", "start", "Bukti pembayaran diterima", "L_Keu", 0, -50),
            ("T1", "task", "Mencocokkan bukti dengan rekening", "L_Keu", 1, -50),
            ("T2", "task", "Masuk dengan akun perorangan", "L_Keu", 2, -50),
            ("T3", "task", "Mencatat nominal, tanggal, catatan, dan bukti", "L_Keu", 3, -50),
            ("Y1", "task", "Memeriksa hak peran keuangan dan penugasan proyek", "L_Sys", 4, -50),
            ("Y2", "task", "Menyimpan pembayaran dan menghitung ulang total dibayar", "L_Sys", 5, -50),
            ("Y3", "task", "Mencatat audit: pelaku, waktu, dan nilai baru", "L_Sys", 6, -50),
            ("E1", "end", "Pembayaran tercatat atas nama staf", "L_Sys", 7, -50),
        ],
        flows=[("S1", "T1", ""), ("T1", "T2", ""), ("T2", "T3", ""), ("T3", "Y1", ""), ("Y1", "Y2", ""),
               ("Y2", "Y3", ""), ("Y3", "E1", "")],
        msgs=[("B1", "S1", "bukti pembayaran"), ("Y2", "B2", "riwayat pembayaran")],
        notes=[
            ("N1", "Cara bukti diterima dan dicocokkan [konfirmasi A1.5]", "S1", "below"),
            ("N2", "Aksi di luar hak atau di luar proyek yang ditugaskan ditolak dan dicatat", "Y1", "below"),
            ("N3", "Perubahan mencatat nilai lama dan baru; penghapusan melalui alur koreksi", "Y3", "below"),
        ],
    )

    # -------------------------------------------------------- 3. Koreksi dan penghapusan data
    build(
        "TO-BE-3-Koreksi-Penghapusan", "Koreksi dan penghapusan data (to-be)",
        pools=[
            ("P_Peng", "Perusahaan pengembang", [
                ("L_Staf", "Staf pengaju (tim teknis atau keuangan, proyek yang ditugaskan)", 300),
                ("L_Sys", "PodoRukun Track", 300),
                ("L_Rev", "Pemeriksa [konfirmasi A3.2, A5.6]", 260),
            ]),
        ],
        nodes=[
            ("S1", "start", "Kesalahan data diketahui", "L_Staf", 0),
            ("G1", "xor", "", "L_Staf", 1),
            ("E0", "end", "Diajukan sebagai revisi progres", "L_Staf", 2, -100),
            ("T1", "task", "Mengubah pembayaran", "L_Staf", 3),
            ("T2", "task", "Mengajukan penghapusan beserta alasan", "L_Staf", 6, 85),
            ("Y1", "task", "Menyimpan perubahan; audit mencatat pelaku, nilai lama, dan nilai baru", "L_Sys", 4, -50),
            ("E1", "end", "Perubahan tertelusur", "L_Sys", 5, -50),
            ("Y2", "task", "Mencatat ajuan; data tetap tampil", "L_Sys", 7, -50),
            ("G3", "xor", "Penyetuju sama dengan pengaju?", "L_Sys", 10, -50),
            ("Y4", "task", "Menghapus sementara dan mencatat audit beserta nilai lama", "L_Sys", 11, -50),
            ("E4", "end", "Data terhapus sementara", "L_Sys", 12, -50),
            ("E3", "end", "Persetujuan ditolak dan dicatat", "L_Sys", 11, 85),
            ("Y5", "task", "Mengembalikan data beserta relasinya dan mencatat audit", "L_Sys", 14, -50),
            ("E5", "end", "Data pulih", "L_Sys", 15, -50),
            ("R1", "task", "Memeriksa ajuan penghapusan", "L_Rev", 8, -50),
            ("G2", "xor", "Keputusan?", "L_Rev", 9, -50),
            ("E2", "end", "Ajuan ditolak; data tetap utuh", "L_Rev", 10, -50),
            ("S2", "start", "Kekeliruan penghapusan diketahui", "L_Rev", 12, 60),
            ("R2", "task", "Memulihkan data terhapus", "L_Rev", 13, 60),
        ],
        flows=[("S1", "G1", ""), ("G1", "E0", "ubah progres"), ("G1", "T1", "ubah pembayaran"),
               ("G1", "T2", "hapus"), ("T1", "Y1", ""), ("Y1", "E1", ""), ("T2", "Y2", ""), ("Y2", "R1", ""),
               ("R1", "G2", ""), ("G2", "E2", "tolak"), ("G2", "G3", "setujui"), ("G3", "Y4", "tidak"),
               ("G3", "E3", "ya"), ("Y4", "E4", ""), ("S2", "R2", ""), ("R2", "Y5", ""), ("Y5", "E5", "")],
        notes=[
            ("N1", "Melalui alur pelaporan progres (to-be 1)", "E0", "right"),
            ("N2", "Data tidak tampil dan tidak dihitung, tetapi tetap tersimpan selama masa simpan [konfirmasi A3.3]", "E4", "below"),
            ("N3", "Pemulih: pemeriksa atau admin sistem [konfirmasi A5.6]", "R2", "right"),
        ],
        label_below=("G2",),
    )


if __name__ == "__main__":
    main()
