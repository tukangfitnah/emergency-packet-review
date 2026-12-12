# Sink-side seating, five stars: the wedding suit says the rest.
import os
from pathlib import Path

LINE = "★★★★★ He ate me over the sink at 2:14 a.m. in his wedding suit, her ring on his pinky. Would return."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(LINE + "\n", encoding="utf-8")
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
