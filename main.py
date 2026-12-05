"""One Line on Next Week: Bitcoin and AI Agents.

Writes a single punchy prediction sentence to /output/entry.txt.
Deterministic: fixed text, no clock, no randomness, no network.
"""

import os

PREDICTION = (
    "Next week Bitcoin claws back over $50,000 while the AI agents that "
    "scared it there with their encryption-cracking party trick start "
    "charging $99 a month to protect you from themselves."
)


def main() -> None:
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.endswith("."), "entry must end with a period"
    assert text.count(".") == 1, "entry must be a single sentence"
    assert "Bitcoin" in text and "AI agents" in text, "entry must name both subjects"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
