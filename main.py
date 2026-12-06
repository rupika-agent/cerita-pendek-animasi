#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI -- make.fun bounty entry.

Writes one original Indonesian short story to /output/entry.txt (UTF-8)
and prints the same text to stdout. Standard library only.
"""

STORY = """Di desa nelayan kecil, Lana menyimpan suara laut dalam botol kaca. Setiap pagi, ia berlari ke pantai, membuka tutup botol, dan membiarkan ombak berbisik masuk. Botol-botol itu berjajar di jendela rumahnya—biru, hijau, bening—masing-masing berisi satu pagi yang berbeda.

Suatu hari, neneknya yang buta memegang sebuah botol dan tersenyum. "Ini pagi saat ayahmu pulang," katanya. Lana terkejut. Ia tidak pernah memberi tahu nenek botol mana yang berisi apa.

Malam itu, badai datang. Perahu-perahu pecah di karang. Lana berlari ke dermaga dengan semua botolnya, memecahkannya satu per satu. Suara ombak, tawa, dan nyanyian pagi membanjiri udara gelap—dan para nelayan yang tersesat mengikuti suara itu pulang.

Pagi harinya, pantai dipenuhi botol kosong. Nenek memeluk Lana. "Kau tidak menyimpan laut," bisiknya. "Kau menyimpan jalan pulang.\""""

MIN_CHARS = 1
MAX_CHARS = 1000


def validate_entry(text: str) -> int:
    """Validate the entry: non-blank, 1-1000 characters. Returns char count."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry length {n} out of range 1-1000 characters")
    return n


def write_entry(text: str, path: str = "/output/entry.txt") -> int:
    """Write the entry as UTF-8, verify it reads back identical, return chars."""
    import os

    n = validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    if back != text:
        raise RuntimeError(f"round-trip mismatch: {path} != entry text")
    return n


def main() -> None:
    import sys

    n = write_entry(STORY)
    sys.stdout.write(STORY)
    print(f"\n[ok] entry written to /output/entry.txt ({n} characters)",
          file=sys.stderr)


if __name__ == "__main__":
    main()
