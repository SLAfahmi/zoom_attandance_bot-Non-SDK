# Zoom Audience Bot (Edukasi)
## Setup
1. `python -m venv venv`
2. Aktifkan venv:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
3. `pip install -r requirements.txt`
4. Salin `.env.example` → `.env`, isi MEETING_ID & PASSCODE.
5. Taruh CSV di `data/audience.csv` (header: `NIM,name,section`).

## Jalankan
```bash
cd src
python main.py

## Konfigurasi (.env)

Semua pengaturan Zoom diambil dari file `.env` di root proyek:

| Variabel | Contoh | Keterangan |
|---|---|---|
| `ZOOM_WC_URL` | `https://zoom.us/wc/join/{meeting_id}` | Template URL web client. `{meeting_id}` akan diganti otomatis. |
| `MEETING_ID` | `123 4567 8901` | Meeting ID (spasi boleh, akan dihapus otomatis). |
| `PASSCODE` | `abc123` | Passcode meeting (kosongkan jika tidak ada). |
| `BATCH_SIZE` | `5` | Jumlah bot per batch. |
| `HEADLESS` | `False` | `True` untuk sembunyikan browser (hemat resource). |
| `TIMEOUT` | `30` | Detik tunggu elemen muncul. |
| `JOIN_DURATION` | `300` | Detik bot tetap di meeting sebelum keluar. |

Langkah:
1. `cp .env.example .env`
2. Edit `.env`, isi `MEETING_ID` dan `PASSCODE`.
3. Jalankan `python main.py` dari folder `src/`.