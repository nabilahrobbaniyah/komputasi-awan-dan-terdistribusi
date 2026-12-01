
"""
Tugas 10 - Load Test Sederhana

Mengirim banyak request konkuren ke Load Balancer (http://localhost:8080)
dan menghitung berapa kali masing-masing instance app menangani request,
untuk membuktikan distribusi beban.
"""

import urllib.request
import threading
import time
from collections import Counter

TARGET_URL = "http://localhost:8080/"
TOTAL_REQUESTS = 300
CONCURRENCY = 30

hasil = Counter()
lock = threading.Lock()
semaphore = threading.Semaphore(CONCURRENCY)


def kirim_request():
    with semaphore:
        try:
            with urllib.request.urlopen(TARGET_URL, timeout=5) as resp:
                body = resp.read().decode()

                # Mengambil ID instance dari response
                instance_id = body.strip().split(": ")[-1]

                # Memperbarui Counter dengan aman
                with lock:
                    hasil[instance_id] += 1

        except Exception as e:
            with lock:
                hasil["ERROR"] += 1


def main():
    print(f"Mengirim {TOTAL_REQUESTS} request dengan concurrency {CONCURRENCY} ...")
    start = time.time()

    threads = []
    for _ in range(TOTAL_REQUESTS):
        t = threading.Thread(target=kirim_request)
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    durasi = time.time() - start
    print(f"\nSelesai dalam {durasi:.2f} detik")
    print("Distribusi beban per instance:")
    for instance_id, jumlah in hasil.most_common():
        print(f"  {instance_id}: {jumlah} request")


if __name__ == "__main__":
    main()
