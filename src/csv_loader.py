import csv
from dataclasses import dataclass
from config import CSV_PATH

@dataclass
class Audience:
    nim: str
    name: str
    section: str

def load_audience(path: str = CSV_PATH) -> list[Audience]:
    rows: list[Audience] = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # dukung header 'NIM' atau 'id'
        for i, r in enumerate(reader, start=2):
            nim = (r.get("NIM") or r.get("id") or "").strip()
            name = (r.get("name") or "").strip()
            section = (r.get("section") or "").strip()

            if not nim or not name:
                print(f"[WARN] Baris {i} dilewati (NIM/nama kosong)")
                continue
            if len(nim) != 12 or not nim.isdigit():
                print(f"[WARN] Baris {i}: NIM '{nim}' bukan 12 digit, dilewati")
                continue

            rows.append(Audience(nim=nim, name=name, section=section))

    print(f"[INFO] Total audience valid: {len(rows)}")
    return rows