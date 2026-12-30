#!/usr/bin/env python3
"""Tulis alasan sopir bus yang melewati halte ke entry.txt."""

import os
from pathlib import Path


SENTENCE = (
    "I saw you waving, I swear, but the woman in seat four was "
    "mid-story and the plot twist was due right at your stop, "
    "and braking would have spoiled it for the whole bus."
)


def check_sentence(text: str) -> None:
    """Pastikan kalimat memenuhi batas format yang diminta."""
    if not 1 <= len(text) <= 200:
        raise ValueError("panjang kalimat harus 1-200 karakter")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("kalimat harus diakhiri tepat satu titik")
    if "\n" in text or "\r" in text:
        raise ValueError("kalimat tidak boleh mengandung newline")
    if "  " in text:
        raise ValueError("kalimat tidak boleh mengandung spasi ganda")
    if text != text.strip():
        raise ValueError("kalimat tidak boleh diawali/diakhiri spasi")
    if not text[0].isupper():
        raise ValueError("kalimat harus diawali huruf kapital")


def main() -> None:
    check_sentence(SENTENCE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (SENTENCE + "\n").encode("utf-8")
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise RuntimeError("isi entry.txt tidak sama dengan kalimat final")


if __name__ == "__main__":
    main()
