# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi
- Skenario dipilih & alasan: ...

Skenario dipilih: Backup Otomatis Terjadwal.

Alasan: Dipilih karena backup penting untuk menjaga keamanan data perusahaan. Otomatisasi menggunakan Cron untuk menjadwalkan backup setiap satu menit dan Rsync untuk menyalin data.
## Kendala saat build/run
- Mengalami error exec format error saat menjalankan container karena konfigurasi entrypoint script.

- Memperbaikinya dengan mengubah entrypoint Dockerfile agar menjalankan script menggunakan Bash.

- Mengalami konflik nama container, kemudian mengatasinya dengan menghapus container sebelumnya.

## Bukti otomasi berjalan
- Ringkasan hasil (detail lengkap di folder bukti/): 
  Docker berhasil menjalankan container Ubuntu 22.04. Script provisioning berhasil dijalankan, Cron berhasil menjadwalkan backup setiap satu menit, dan Rsync berhasil menyalin file data-perusahaan.txt ke folder backup.

Pengujian menunjukkan beberapa folder backup berhasil dibuat dengan timestamp berbeda.

Detail screenshot hasil pengujian terdapat di folder bukti/.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |
