
# Simulasi "VM Linux kustom" - pakai base image OS penuh, BUKAN slim/alpine,
# supaya mendekati pengalaman provisioning VM (banyak tool tersedia).
FROM ubuntu:22.04

# TODO 1: install tool yang dibutuhkan script otomasi kalian.
# Menggunakan cron untuk penjadwalan backup dan rsync untuk menyalin data.
RUN apt-get update && apt-get install -y cron rsync curl && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/provision

COPY provision.sh .
RUN chmod +x provision.sh

# TODO 2: menjalankan provision.sh saat container start.
# Simulasi user-data script yang berjalan otomatis saat VM menyala.
ENTRYPOINT ["./provision.sh"]
