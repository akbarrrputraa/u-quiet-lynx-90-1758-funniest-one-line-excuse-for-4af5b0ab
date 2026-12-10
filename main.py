"""Write this entry's one-line excuse for being late to /output/entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late — my GPS kept saying 'recalculating,' so I pulled "
    "over to comfort it; it needed a minute, and frankly, so did I."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 200 and "\n" not in EXCUSE
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
