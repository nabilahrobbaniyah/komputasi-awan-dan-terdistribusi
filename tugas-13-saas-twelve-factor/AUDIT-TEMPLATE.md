# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [Kelompok 4]

## Factor I — Codebase

**Temuan:** Pengelolaan kode aplikasi perlu menggunakan satu repository version control agar kode yang sama dapat digunakan untuk berbagai lingkungan deployment, seperti development dan production.

**Perbaikan:** Menggunakan Git dan GitHub untuk menyimpan serta mengelola satu codebase. Setiap perubahan kode dicatat melalui version control sehingga kode dapat digunakan kembali pada berbagai lingkungan deployment.

## Factor II — Dependencies

**Temuan:** Pada bad_app.py terdapat library requests yang diimpor, tetapi belum dicantumkan dalam file dependency dan belum ditentukan versinya. Hal ini dapat menyebabkan aplikasi mengalami error jika library belum terpasang.

**Perbaikan:** Membuat file requirements.txt untuk mencatat dependency beserta versi yang digunakan.
``requests==2.32.3``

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
