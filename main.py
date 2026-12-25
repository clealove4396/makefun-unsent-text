#!/usr/bin/env python3
"""Write one unsent text message to /output/entry.txt (local fallback: ./output/entry.txt)."""
from pathlib import Path

# Draft 1: "mom told me you had the baby — i bought a card three weeks ago and
# it's still sitting on my dashboard because i don't know if you want to hear from me"
# (too explanatory; the reason spelled out kills the restraint)
LINE = "hey, mom told me you had your daughter, i bought you a card three weeks ago and it's still sitting on my dashboard"


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
