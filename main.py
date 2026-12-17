#!/usr/bin/env python3
"""Write one reply that ends any heated group chat to /output/entry.txt."""
from pathlib import Path

ENTRY = (
    "Referee ruling: next person to type must explain this whole argument "
    "to Grandma out loud, from the top, including their own messages."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) <= 25, len(ENTRY.split())
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY), "chars,", len(ENTRY.split()), "words")


if __name__ == "__main__":
    main()
