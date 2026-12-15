"""Tiny Parade Day: one tiny invented holiday, written to /output/entry.txt."""

import os

ENTRY = (
    "Tiny Parade Day: March one lap around your kitchen, spoon held "
    "high, humming your own fanfare. Dignity optional."
)


def validated_entry() -> str:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1 to 140 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def write_entry(text: str) -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)


def main() -> None:
    write_entry(validated_entry())


if __name__ == "__main__":
    main()
