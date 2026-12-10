# 📋 Project Plan: Zoom Audience Automation


## 1. Tujuan Proyek

Mengotomatiskan proses *join* ke sebuah meeting Zoom menggunakan **100 identitas audience** (nama + NIM + section) yang tersimpan dalam file CSV, menggunakan pendekatan **Selenium browser automation**.

**Output yang diharapkan:**
- 100 instance browser (atau batch) yang bergabung ke meeting dengan nama sesuai CSV.
- Log keberhasilan/gagal per peserta.
- File laporan kehadiran (opsional).

---

## 2. Ruang Lingkup

| Termasuk | Tidak Termasuk |
|---|---|
| Setup environment Python + Selenium | Integrasi Zoom API resmi |
| Parsing CSV (NIM, name, section) | Kontrol interaktif audience (chat, angkat tangan) |
| Multi-instance browser (headless opsional) | Deployment ke server cloud |
| Logging & error handling | Manajemen lisensi Zoom |
| Batch processing (chunk) | GUI aplikasi |

---

## 3. Prasyarat

### 3.1 Hardware
- RAM minimal **8 GB** (disarankan 16 GB) — 1 instance Chrome ±300–500 MB.
- CPU 4 core ke atas.
- Koneksi internet stabil (minimal 20 Mbps).

### 3.2 Software
- Python 3.10+
- Google Chrome versi terbaru
- ChromeDriver (otomatis via `webdriver-manager`)
- Git (untuk clone repo)

### 3.3 Akun & Izin
- Link Meeting Zoom (Meeting ID + Passcode).
- Izin dari host meeting (jika meeting bukan milik sendiri).
- **Jangan gunakan akun Zoom utama** untuk login bot.

---

## 4. Arsitektur Solusi
┌─────────────────┐
│ data.csv │ (NIM, name, section)
└────────┬────────┘
│
▼
┌─────────────────┐
│ CSV Parser │ → validasi & normalisasi nama
└────────┬────────┘
│
▼
┌─────────────────┐
│ Batch Scheduler │ → pecah 100 → batch 5–10
└────────┬────────┘
│
▼
┌─────────────────┐
│ Selenium Worker │ → buka Chrome, isi nama, join
└────────┬────────┘
│
▼
┌─────────────────┐
│ Logger / Report │ → success.log / failed.log
└─────────────────┘

---

## 5. Struktur Folder Proyek
tes zoom bot/
├── data/
│ └── audience.csv # NIM,name,section
├── src/
│ ├── main.py # entry point
│ ├── config.py # konfigurasi (link, batch size, headless)
│ ├── csv_loader.py # parsing & validasi CSV
│ ├── bot_worker.py # logika Selenium per instance
│ └── logger.py # logging ke file
├── logs/
│ ├── success.log
│ └── failed.log
├── requirements.txt
├── .env.example # MEETING_ID, PASSCODE (jangan commit .env)
└── README.md

---

## 6. Rencana Kerja (Timeline)

| Fase | Aktivitas | Estimasi |
|---|---|---|
| **Fase 0** | Audit kode sumber (jika dari GitHub) — cek dependensi, izin file, network call | 1 hari |
| **Fase 1** | Setup environment & install dependensi | 0.5 hari |
| **Fase 2** | Buat parser CSV + validasi (12 digit NIM, nama unik) | 0.5 hari |
| **Fase 3** | Buat worker Selenium 1 instance (uji 1 bot) | 1 hari |
| **Fase 4** | Implementasi batch scheduler (5–10 bot/batch) | 0.5 hari |
| **Fase 5** | Logging & error handling (timeout, captcha, kick) | 0.5 hari |
| **Fase 6** | Uji coba bertahap: 1 → 3 → 5 → 10 bot | 1 hari |
| **Fase 7** | Dokumentasi & cleanup | 0.5 hari |
| **Total** | | **±5.5 hari kerja** |

> **Catatan:** Jangan langsung uji 100 bot. Uji bertahap untuk melihat apakah Zoom mendeteksi anomali.

---

## 7. Detail Implementasi

### 7.1 Format CSV (Input)
```csv
NIM,name,section
101032300147,Adi Nugroho,Telkom
101012300284,Budi Santoso,Telkom University
...