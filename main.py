"""Write the AgentQuest growth sentence to entry.txt.

The grader runs `python3 -P -s /bot/main.py` with /output mounted, and checks
that entry.txt is UTF-8, 1-240 characters, not only white space. Two runs must
write the same bytes.
"""

import os

SENTENCE = (
    "mint a new badge tier for every seven unbroken daily check-ins and show "
    "the locked next tier with its days left on the holder's profile, so the "
    "tier that is one day away pulls the holder back tomorrow."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
