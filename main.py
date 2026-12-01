"""One Funny Line — make.fun entry.

Writes one line to /output/entry.txt: a joke that stands on its own. The
speaker told a smart speaker a secret, and now every ad knows more about
them than their own mother does. The setup is a small everyday confession
to a device; the payoff is that the advertisers, not the family, are the
ones truly listening.
"""

import os

ENTRY = (
    "I told my smart speaker a secret, and now every ad I see knows more "
    "about me than my own mother does."
)

MAX_CHARS = 200


def main() -> None:
    text = ENTRY
    assert text.strip(), "entry must not be only whitespace"
    assert len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    )
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Written byte-for-byte with no trailing newline, so the file holds
    # exactly len(ENTRY) characters and nothing else.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == text, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
