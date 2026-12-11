"""Produce the AgentQuest entry for the grader.

The grader writes /output/entry.txt: UTF-8 text containing 1 to 240
characters, not only white space. MAKEFUN_OUTPUT_DIR overrides /output
for local runs. The entry is constant so each run writes identical bytes.
"""

import os
from pathlib import Path

SENTENCE = (
    "Mint a badge per daily check-in and a rarer tier per seven in a row, "
    "showing the locked tier's days left on the profile, so every day pays a "
    "mint and every seventh pays a rarer one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text, "entry is only white space"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
