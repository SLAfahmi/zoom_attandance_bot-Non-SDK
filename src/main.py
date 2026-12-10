import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

# Agar import antar-modul di src/ jalan dari working directory mana pun
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot_worker import join_meeting  # noqa: E402
from config import BATCH_SIZE, CSV_PATH  # noqa: E402
from csv_loader import load_audience  # noqa: E402

LIMIT = 10       # None = semua; isi 1 / 3 / 5 untuk uji bertahap
BATCH_PAUSE = 60      # detik jeda antar batch
START_STAGGER = 3     # detik jeda antar start bot dalam satu batch


def run_batch(batch, batch_idx: int):
    print(f"\n=== Batch {batch_idx} | {len(batch)} bot (paralel) ===")
    with ThreadPoolExecutor(max_workers=len(batch)) as pool:
        futures = []
        for person in batch:
            futures.append(pool.submit(join_meeting, person))
            time.sleep(START_STAGGER)  # cegah lonjakan CPU/RAM saat Chrome start serentak
        results = [f.result() for f in futures]
    print(f"[INFO] Batch {batch_idx}: {sum(results)}/{len(batch)} berhasil")


def main():
    audience = load_audience()
    if not audience:
        print(f"[ERROR] Tidak ada data audience. Cek {CSV_PATH}")
        return

    if LIMIT:
        audience = audience[:LIMIT]

    total_batch = (len(audience) + BATCH_SIZE - 1) // BATCH_SIZE
    for idx in range(total_batch):
        batch = audience[idx * BATCH_SIZE:(idx + 1) * BATCH_SIZE]
        run_batch(batch, idx + 1)
        if idx < total_batch - 1:
            print(f"[INFO] Jeda {BATCH_PAUSE} detik sebelum batch berikutnya...")
            time.sleep(BATCH_PAUSE)

    print("\n[DONE] Semua batch selesai. Cek logs/success.log & logs/failed.log")


if __name__ == "__main__":
    main()
