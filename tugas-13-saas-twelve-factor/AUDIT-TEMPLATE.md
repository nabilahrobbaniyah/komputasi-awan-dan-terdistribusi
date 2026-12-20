# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** [apakah ada masalah terkait satu codebase/version control di sini atau di alur kerja kelompok kalian sendiri?]

**Perbaikan:** [...]

## Factor II — Dependencies

**Temuan:** [dependency apa yang dipakai tapi tidak dideklarasikan/dikunci versinya?]

**Perbaikan:** [tunjukkan isi `requirements.txt` yang kalian buat, dengan versi terkunci]

## Factor III — Config

**Temuan 1:** Kredensial database (DATABASE_URL), API key (PAYMENT_API_KEY), dan endpoint payment gateway ditulis langsung di dalam kode
**Perbaikan 1:** Memindahkan konfigurasi ke environment variable menggunakan os.getenv()

**Temuan 2:** Path log menggunakan direktori lokal /Users/developer-a/foodgo/logs/app.log yang bergantung pada komputer developer
**Perbaikan 2:** Mengubah pencatatan log menggunakan logging sehingga log dikirim ke standard error dan tidak bergantung pada path lokal

## Ringkasan Perubahan di `fixed_app.py`

- Konfigurasi database ke environment variable
- Memindahkan API key dan endpoint payment gateway ke environment variable
- Menghilangkan penggunaan path log lokal
- Menggunakan logging untuk mencatat aktivitas aplikasi
- Menambahkan validasi environment variable
- Menambahkan requirements.txt dengan versi dependency terkunci
