import os
from pathlib import Path

ENTRY = (
    "I didn't refuse your homework — "  # Setup
    "I tasted page one, panicked at how delicious paper is, "  # Turn
    "and hid the rest before I ate your whole education."  # Punchline
)


def main():
    assert 1 <= len(ENTRY) <= 200, "Entry must contain 1–200 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "Entry must be a single line"
    assert ENTRY.strip(), "Entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
