#!/usr/bin/env python3
"""Write the fridge-light one-liner to /output/entry.txt (stdlib only)."""
import os

# Final line, picked over the birthday-cake draft (see CANDIDATES.md): a
# labeled leftover makes the mumbled excuse itself the joke, and the last
# clause reframes the breakfast blame — the brother was chosen because he
# is asleep and cannot defend himself.
LINE = (
    "Fridge light here: 3 a.m., you're eating Dad's cold labeled ribs"
    "\u2014'labels expire at midnight'\u2014and breakfast blames your "
    "brother, asleep and defenseless."
)


def main() -> None:
    if not (1 <= len(LINE) <= 160) or not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-empty line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    # Read-back validation: exactly what was written, valid UTF-8, in gate.
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8")
    if text != LINE or not (1 <= len(text) <= 160) or not text.strip():
        raise ValueError("read-back validation failed")


if __name__ == "__main__":
    main()
