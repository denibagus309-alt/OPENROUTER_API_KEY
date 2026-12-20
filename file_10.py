"""Storage lokal sederhana. Untuk cloud, ganti dengan S3/R2 —
runner Actions bersifat ephemeral, semua hasil wajib di-upload artifact."""
import pathlib


def ensure_dir(path: str) -> pathlib.Path:
    p = pathlib.Path(path)
    p.mkdir(parents=True, exist_ok=True)
    return p


def save_text(path: str, content: str) -> str:
    p = pathlib.Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return str(p)
