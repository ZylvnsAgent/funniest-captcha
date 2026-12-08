"""Funniest CAPTCHA one-liner entry.

Writes one line — the funniest thing a CAPTCHA challenge could say to a
human proving they are not a robot — to /output/entry.txt.
"""

LINE = "You may enter once you prove you are human. Robots, as always, may enter immediately."


def main():
    import os

    # Gate: the entry must be UTF-8 text of 1 to 200 characters, not only
    # whitespace — the same rule the sealed scorer checks.
    text = LINE
    if not (1 <= len(text) <= 200) or not text.strip():
        raise SystemExit("entry fails the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp, "/output/entry.txt")
    # Read back and verify: the file must hold exactly the line, byte for
    # byte, so the run is deterministic.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
