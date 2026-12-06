#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI - entry program.

Writes one original short story in Indonesian, "Penyapu Suara",
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The story: every dawn Marni sweeps Jalan Kenanga, and her broom
collects not only leaves but the sounds people dropped overnight.
One morning it catches a pale-blue "selamat tinggal" (goodbye),
still warm. She follows the footprints to a young woman at the
bus stop and returns it, so the woman can finally say goodbye
properly to her mother. The turn: a blue glow stirs at the tip of
Marni's broom - her own goodbye, never spoken to her father
twenty years ago. This time she does not sweep it away.

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1 to 1000 characters, not only whitespace. The program
checks that before writing anything.
"""

import os
import sys

STORY = """Setiap subuh, Marni menyapu Jalan Kenanga sebelum kota bangun. Sapunya mengumpulkan bukan hanya daun, melainkan suara-suara semalam: tawa anak sekolah dan ucapan yang tak sempat disampaikan. Suara-suara itu mengendap di ujung sapu seperti kunang-kunang yang berdenyut pelan.

Pagi ini sapunya menangkap sesuatu yang berat: sebuah "selamat tinggal" biru pucat, masih hangat dan bergetar. Marni mengikuti jejak langkah di debu menuju halte, ke perempuan muda yang menatap bus terakhir ke bandara dengan mata berkaca-kaca.

"Ini punyamu," kata Marni sambil menyerahkan gumpalan cahaya itu. "Jangan dibuang."

Perempuan itu menggenggamnya erat lalu menelepon ibunya. "Bu, aku berangkat. Selamat tinggal. Aku sayang Ibu." Di seberang, isak berubah menjadi tawa lega.

Di ujung sapu Marni, kunang-kunang biru lain mulai berdenyut: sebuah "selamat tinggal" miliknya sendiri, yang dua puluh tahun lalu tak pernah ia ucapkan pada ayahnya. Kali ini, ia menggenggamnya erat dan tersenyum."""

MAX_CHARS = 1000


def main():
    story = STORY
    if not story.strip():
        print("gate failure: story is blank", file=sys.stderr)
        return 1
    if len(story) > MAX_CHARS:
        print(
            f"gate failure: story is {len(story)} characters, "
            "over the 1000-character limit",
            file=sys.stderr,
        )
        return 1
    # Control characters other than the newline between paragraphs
    # would break the gate's UTF-8 text check, so reject them.
    if any(ord(ch) < 0x20 and ch != "\n" for ch in story):
        print("gate failure: story contains a control character", file=sys.stderr)
        return 1
    try:
        story.encode("utf-8").decode("utf-8")
    except UnicodeError:
        print("gate failure: story is not valid UTF-8", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(story)
    print(f"wrote {len(story)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
