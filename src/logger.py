import os
import logging
from config import LOG_DIR, SUCCESS_LOG, FAILED_LOG

os.makedirs(LOG_DIR, exist_ok=True)

def _make_logger(name, filepath):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        fh = logging.FileHandler(filepath, encoding="utf-8")
        fmt = logging.Formatter("%(asctime)s | %(message)s", "%Y-%m-%d %H:%M:%S")
        fh.setFormatter(fmt)
        logger.addHandler(fh)
    return logger

success_logger = _make_logger("success", SUCCESS_LOG)
failed_logger  = _make_logger("failed",  FAILED_LOG)

def log_success(nim, name, section):
    success_logger.info(f"SUCCESS | {nim} | {name} | {section}")

def log_failed(nim, name, section, reason):
    failed_logger.info(f"FAILED  | {nim} | {name} | {section} | {reason}")