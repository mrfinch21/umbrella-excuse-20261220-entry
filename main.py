"""Umbrella excuse entry: write one funny line to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I didn't vanish in the rain; I filed for divorce in the back of that taxi "
    "— two ribs broken by the wind, and you still called it 'holding me up.'"
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) + 1 <= 280
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    # Read-back integrity check: exactly one line, byte-for-byte.
    assert out.read_text(encoding="utf-8") == LINE + "\n"


if __name__ == "__main__":
    main()
