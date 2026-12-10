"""Write the AgentQuest growth sentence to entry.txt.

The grader writes /output/entry.txt: it is UTF-8, between 1 and 240 characters,
and is not only white space. Two runs must produce the same bytes.

MAKEFUN_OUTPUT_DIR overrides /output, so the run can be checked anywhere.
"""

import os

SENTENCE = (
    "Mint a badge on every daily check-in and a rarer tier every seventh in "
    "a row, showing the locked tier and its days left on the profile, so each "
    "day pays a mint and the seventh pays more."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.strip(), "entry is only white space"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
