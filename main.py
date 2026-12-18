"""The pillow's alibi for why you were late, in one line."""
import os
from pathlib import Path

ALIBI = (
    "He wasn't late, officer — he was trapped under me during an emergency "
    "cuddle, and the alarm never stood a chance."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ALIBI + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
