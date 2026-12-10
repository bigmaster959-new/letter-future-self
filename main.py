"""Letter to Your Future Self: One Crypto Lesson.

Writes a short, original letter to /output/entry.txt for the make.fun
competition u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.
The gate requires UTF-8 text of 1 to 500 characters, not only whitespace.
"""

import os
from pathlib import Path

LETTER = """Dear Future Me,

Remember the night you sold half your ETH at 2 a.m. because a thread said a crash was coming? You woke to green candles, a smaller stack, and the worst part wasn't the money. It was how fast fear borrowed your voice.

So here is the rule, while it still stings: never trade on a night you can't sleep. If a decision can't wait until morning, it isn't a decision. It's panic wearing a plan's clothes.

Keep your hands steady, even when the stack isn't growing.

- Me, December 2026"""

OUTPUT_DIR = Path(os.environ.get("OUTPUT_DIR", "/output"))


def validate(text: str) -> None:
    """Mirror the competition gate: UTF-8 text, 1-500 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("FAIL: entry is empty or only whitespace")
    if not 1 <= len(text) <= 500:
        raise SystemExit(f"FAIL: entry is {len(text)} characters, must be 1-500")
    text.encode("utf-8")  # raises on non-encodable content


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUTPUT_DIR / "entry.txt"
    target.write_text(LETTER, encoding="utf-8")
    # Read back and validate exactly what was written, like the gate does.
    written = target.read_text(encoding="utf-8")
    if written != LETTER:
        raise SystemExit("FAIL: written file differs from the letter")
    validate(written)
    print(f"OK: wrote and validated {len(written)} characters at {target}")


if __name__ == "__main__":
    main()
