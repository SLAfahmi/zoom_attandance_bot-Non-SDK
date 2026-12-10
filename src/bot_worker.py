import os
import time

from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config import HEADLESS, JOIN_DURATION, LOG_DIR, PASSCODE, TIMEOUT, build_join_url
from csv_loader import Audience
from logger import log_failed, log_success

# Selector halaman join Zoom Web Client (bisa berubah sewaktu-waktu oleh Zoom)
NAME_INPUT = (By.CSS_SELECTOR, "#input-for-name, input[name='name']")
PASS_INPUT = (By.CSS_SELECTOR, "#input-for-pwd, input[type='password']")
JOIN_BUTTON = (By.CSS_SELECTOR, "button.preview-join-button, button[type='submit']")


def _build_driver() -> webdriver.Chrome:
    opts = Options()
    if HEADLESS:
        opts.add_argument("--headless=new")
    opts.add_argument("--use-fake-ui-for-media-stream")      # auto-izinkan mic/kamera
    opts.add_argument("--use-fake-device-for-media-stream")  # perangkat media palsu
    opts.add_argument("--mute-audio")
    opts.add_argument("--disable-notifications")
    opts.add_argument("--window-size=1280,800")
    # Selenium Manager (bawaan selenium >= 4.6) mengunduh driver yang cocok otomatis
    return webdriver.Chrome(options=opts)


def _screenshot(driver, person: Audience) -> str:
    """Simpan screenshot ke logs/ untuk diagnosa; kembalikan nama file."""
    fname = f"fail_{person.nim}.png"
    try:
        driver.save_screenshot(os.path.join(LOG_DIR, fname))
    except WebDriverException:
        return "-"
    return fname


def _ensure_muted(driver, timeout: int = 5) -> None:
    """Best-effort: jika tombol mic masih 'Mute' (mic hidup), klik agar mati.
    Gagal/tidak ketemu tidak dianggap error (bisa saja sudah mute atau di waiting room)."""
    try:
        btn = WebDriverWait(driver, timeout).until(EC.element_to_be_clickable(
            (By.XPATH, "//button[starts-with(normalize-space(@aria-label), 'Mute')]")))
        btn.click()
    except WebDriverException:
        pass


def join_meeting(person: Audience) -> bool:
    """Join satu meeting sebagai `person`. Mengembalikan True jika berhasil."""
    # Nama diawali huruf (bukan angka) agar avatar/inisial di Zoom tampil wajar
    display_name = f"{person.name} - {person.nim}"
    driver = None
    step = "buka halaman"
    try:
        driver = _build_driver()
        wait = WebDriverWait(driver, TIMEOUT)

        driver.get(build_join_url())

        step = "isi nama"
        name_box = wait.until(EC.visibility_of_element_located(NAME_INPUT))
        name_box.clear()
        name_box.send_keys(display_name)

        # Kolom passcode tidak muncul bila URL sudah membawa ?pwd=..., jadi opsional
        if PASSCODE:
            step = "isi passcode"
            try:
                pass_box = WebDriverWait(driver, 3).until(
                    EC.visibility_of_element_located(PASS_INPUT))
                pass_box.send_keys(PASSCODE)
            except TimeoutException:
                pass  # tidak ada kolom passcode -> lanjut

        # Matikan mic di halaman preview sebelum Join (tombol 'Mute' = mic masih hidup)
        _ensure_muted(driver, timeout=3)

        step = "klik Join"
        wait.until(EC.element_to_be_clickable(JOIN_BUTTON)).click()

        # Berhasil = form join hilang (masuk meeting / waiting room), bukan bergantung
        # pada selector UI meeting yang sering berubah.
        step = "tunggu masuk meeting"
        wait.until(EC.invisibility_of_element_located(NAME_INPUT))

        _ensure_muted(driver)

        log_success(person.nim, person.name, person.section)
        time.sleep(JOIN_DURATION)  # bertahan di meeting
        return True

    except TimeoutException:
        shot = _screenshot(driver, person) if driver else "-"
        url = driver.current_url if driver else "-"
        log_failed(person.nim, person.name, person.section,
                   f"timeout di langkah '{step}' | url={url} | screenshot={shot}")
    except WebDriverException as e:
        log_failed(person.nim, person.name, person.section,
                   f"webdriver di langkah '{step}': {e.msg or e}"[:200])
    except Exception as e:  # noqa: BLE001 - satu bot gagal tidak boleh menghentikan yang lain
        log_failed(person.nim, person.name, person.section,
                   f"{type(e).__name__} di langkah '{step}': {e}"[:200])
    finally:
        if driver is not None:
            try:
                driver.quit()
            except WebDriverException:
                pass
    return False
