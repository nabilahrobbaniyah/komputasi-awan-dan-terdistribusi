"""
Tugas 13 - Contoh Aplikasi "Sebelum" Audit Twelve-Factor App

JANGAN diubah file ini - ini adalah bukti "before" untuk laporan audit kalian.
Buat perbaikannya di file terpisah: fixed_app.py

(Kode ini sengaja tidak lengkap secara fungsional - fokus tugas adalah
menemukan pelanggaran prinsip Twelve-Factor App di dalamnya, bukan
menjalankan aplikasi ini sebagai aplikasi produksi.)
"""
import os
import logging
import requests  # dipakai tapi tidak pernah dicantumkan di file dependency manapun

DATABASE_URL = os.getenv("DATABASE_URL")
PAYMENT_API_KEY = os.getenv("PAYMENT_API_KEY")

LOG_PATH = os.getenv(
    "PAYMENT_API_URL",
    "https://api.paymentgateway.example.com/v1/notify"
)

logging.basicConfig(level=logging.INFO)

def kirim_notifikasi_pembayaran(user_id, jumlah):
    """Kirim notifikasi ke payment gateway eksternal (contoh saja, tidak benar-benar dipanggil)."""
    response = requests.post(
        PAYMENT_API_URL,
        headers={"Authorization": f"Bearer {PAYMENT_API_KEY}"},
        json={"user_id": user_id, "jumlah": jumlah},
        timeout=15
    )
    response.raise_for_status()
    return response.status_code


def catat_log(pesan):
    logging.info(pesan)


if __name__ == "__main__":
    if not DATABASE_URL:
        raise ValueError("DATABASE_URL belum diatur")
    if not PAYMENT_API_KEY:
        logging.warning("PAYMENT_API_KEY belum diatur")
    print(f"Menghubungkan ke database: {DATABASE_URL}")
    catat_log("Aplikasi dimulai")
