# Jurnal Proses — Tugas 13

## Proses audit
- Pelanggaran yang ditemukan pertama kali vs yang baru ketemu setelah diskusi ulang: kredensial database dan API key yang ditulis langsung di kode. Setelah diskusi ulang, ditemukan dependency yang belum dikunci versinya dan penggunaan path lokal pada pencatatan log

## Proses perbaikan
- Kendala saat membuat `fixed_app.py`: memastikan konfigurasi terbaca oleh aplikasi. Perbaikan dilakukan dengan menggunakan os.getenv(), membuat requirements.txt, dan mengganti pencatatan log menggunakan logging. Menguji kondisi ketika DATABASE_URL tersedia dan tidak tersedia

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
