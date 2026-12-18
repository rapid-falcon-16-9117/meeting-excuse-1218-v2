"""Entry for 'The Funniest Excuse for Missing a Meeting' (make.fun).

Writes one English sentence -- an excuse you could actually say to your
boss -- to entry.txt inside the output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — I joined the wrong call at 9:00, presented for eleven "
    "minutes, and got promoted by strangers."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(configured) if configured else Path("/output")


def check_limits(text: str) -> None:
    """Guard the brief's hard limits: one sentence, <=20 words, <=150 chars."""
    words = len(text.split())
    if words > 20:
        raise ValueError(f"excuse is {words} words; limit is 20")
    if not 1 <= len(text) <= 150:
        raise ValueError(f"excuse is {len(text)} chars; gate is 1-150")


def main() -> None:
    check_limits(EXCUSE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
