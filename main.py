"""One-line excuse entry: the confession after 'it works on my machine'.

The joke is a specific, damning admission rather than a generic bug
excuse: the author hardcoded their own user ID as the only admin,
tested while logged in as themselves, and then presented that setup
to the client as if it were proper role-based access control. The
2:47 a.m. timestamp is the tell — every on-call engineer knows
exactly what kind of decision gets made at that hour.
"""

import os

ENTRY = (
    "It works on my machine because at 2:47 a.m. I hardcoded my own "
    "user ID as the only admin, tested logged in as me, and sold that "
    "as role-based access control."
)

MAX_CHARS = 200


def main() -> None:
    text = " ".join(ENTRY.split())
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-empty line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
