"""Photosynthesizing Your Excuses: one line, checked, written to the output directory."""
import os
from pathlib import Path

BASE = Path(__file__).resolve().parent
MAX_CHARS = 160


def run() -> None:
    line = (BASE / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line
    assert len(line) <= MAX_CHARS, f"line over {MAX_CHARS} chars"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    run()
