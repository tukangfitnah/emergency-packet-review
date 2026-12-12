"""Write the noodle packet's one-line Yelp review to the entry file."""

from pathlib import Path

LINE = (
    "2 stars. I was the emergency packet, saved for an earthquake. "
    "At 2:09 he declared one over a cover letter due at nine: 40 words. "
    "I'm gone. Still 40. Nothing was saved."
)


def main() -> None:
    # Gate: one line, 1-199 characters. Fail loudly rather than ship a dud.
    assert "\n" not in LINE and 1 <= len(LINE) <= 199
    output_dir = Path("/output")
    if not output_dir.is_dir():
        output_dir = Path.cwd()
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
