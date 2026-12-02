# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance
- Kendala saat konfigurasi upstream: ...
* Pada awalnya, aplikasi masih mengembalikan teks TODO sehingga hasil load test belum dapat mengidentifikasi instance yang menerima request. Kendala tersebut diperbaiki dengan mengatur INSTANCE_ID pada file app.py menggunakan environment variable. Selain itu, konfigurasi upstream pada Nginx disesuaikan agar dapat meneruskan request ke app1, app2, dan app3.
  

## Hasil Load Test Horizontal (3 instance)
- Distribusi request per instance: 100
* app1: 100 request
* app2: 100 request
* app3: 100 request
* total request: 300
* concurenncy: 30
* waktu pengujian: 2.78 detik
  
## Hasil Setelah Scale-up (4 instance)
- Distribusi request per instance: 75
* Distribusi request per instance: app1, app2, app3, dan app4 berhasil menerima request.
* app1: 75 request
* app2: 75 request
* app3: 75 request
* app4: 75 request
* Total request: 300
* Concurrency: 30
* waktu pengujian: 1.29 detik

* Analisis: Setelah menambahkan app4 pada konfigurasi Docker Compose dan Nginx, instance baru berhasil dijalankan dan ikut menerima request. Hal ini menunjukkan bahwa kapasitas aplikasi dapat ditingkatkan dengan menambahkan instance baru melalui Horizontal Scaling.

## Hasil Vertical Scaling (1 instance besar)
- Latensi/kegagalan dibanding horizontal: Vertical Scaling sukses menangani total 300 permintaan tanpa ada yang gagal. Namun, waktu yang diperlukan untuk menyelesaikannya lebih lama jika dibandingkan dengan Horizontal Scaling 4 instance. Temuan ini mengindikasikan bahwa dalam pengujian tersebut, Horizontal Scaling 4 instance memberikan kinerja yang lebih baik

  konfigurasi: menggunakan satu instance aplikasi dengan alokasi sumber daya 2 CPU dan memori 1 GB
  latensi/kegagalan dibanding horizontal: belum dilakukan pengujian, sehingga hasil waktu respons dan jumlah request yang gagal masih perlu dicatat

## analisis: 
- Horizontal 3: Ketiga instance menerima masing-masing 100 request. Load balancing berhasil
- Horizontal 4: Keempat instance menerima masing-masing 75 request. Penambahan instance berhasil memperluas distribusi beban
- Vertical 1: Satu instance menerima seluruh 300 request dengan waktu 2,09 detik. satu instance dengan resource lebih besar mampu menangani seluruh beban pengujian

- Horizontal Scaling dapat meningkatkan distribusi beban dan menyediakan beberapa instance layanan, sedangkan Vertical Scaling meningkatkan kapasitas pemrosesan pada satu instance
- horizontal vs vertical: Untuk menghadapi thundering herd seperti TicketGo, Horizontal Scaling lebih tangguh karena beban didistribusikan ke beberapa instance sehingga mengurangi ketergantungan pada satu server. Selain itu, jika satu instance mengalami gangguan, instance lain berpotensi tetap melayani request
- Simulasi ini masih melibatkan penambahan dan pengurangan instance secara manual menggunakan Docker Compose. Tidak seperti AWS Auto Scaling Group yang dapat secara otomatis mengatur jumlah instance mengikuti metrik seperti pemakaian CPU dan jumlah permintaan.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
