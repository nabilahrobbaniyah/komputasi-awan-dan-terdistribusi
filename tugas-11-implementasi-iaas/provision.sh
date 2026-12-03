
#!/bin/bash
# Tugas 11 - Implementasi IaaS
# Skenario: Backup Otomatis Terjadwal
# Menggunakan Cron dan Rsync

set -euo pipefail

# Konfigurasi direktori
LOG_FILE="/opt/provision/provision.log"
SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"

# Fungsi untuk mencatat aktivitas
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

log "Provisioning dimulai - simulasi VM baru menyala"

# Membuat folder sumber data dan folder backup
mkdir -p "$SOURCE_DIR" "$BACKUP_DIR"

# Membuat data contoh jika folder sumber masih kosong
if [ -z "$(ls -A "$SOURCE_DIR")" ]; then
    echo "Data penting perusahaan untuk simulasi backup" > "$SOURCE_DIR/data-perusahaan.txt"
    log "File contoh perusahaan berhasil dibuat"
fi

# Fungsi untuk menjalankan proses backup
backup_data() {
    TIMESTAMP=$(date '+%Y%m%d-%H%M%S')
    DESTINATION="$BACKUP_DIR/backup-$TIMESTAMP"

    mkdir -p "$DESTINATION"

    rsync -av "$SOURCE_DIR/" "$DESTINATION/" >> "$LOG_FILE" 2>&1

    log "Backup berhasil disimpan di $DESTINATION"
}

# Menjalankan backup pertama saat container dinyalakan
backup_data

# Membuat script backup otomatis untuk Cron
cat > /usr/local/bin/backup-otomatis.sh <<'EOF'
#!/bin/bash

SOURCE_DIR="/data/penting"
BACKUP_DIR="/data/backup"
LOG_FILE="/opt/provision/provision.log"

TIMESTAMP=$(date '+%Y%m%d-%H%M%S')
DESTINATION="$BACKUP_DIR/backup-$TIMESTAMP"

mkdir -p "$DESTINATION"

rsync -av "$SOURCE_DIR/" "$DESTINATION/" >> "$LOG_FILE" 2>&1

echo "$(date '+%Y-%m-%d %H:%M:%S') - Backup otomatis berhasil disimpan di $DESTINATION" >> "$LOG_FILE"
EOF

# Memberikan izin eksekusi pada script backup
chmod +x /usr/local/bin/backup-otomatis.sh

# Menjadwalkan backup otomatis setiap satu menit
echo "* * * * * root /usr/local/bin/backup-otomatis.sh" > /etc/cron.d/backup-otomatis
chmod 0644 /etc/cron.d/backup-otomatis

# Menjalankan layanan Cron
service cron start

log "Cron berhasil dijalankan"
log "Backup otomatis dijadwalkan setiap satu menit"
log "Provisioning selesai"

# Menjaga container tetap berjalan dan menampilkan log
exec tail -F "$LOG_FILE"
