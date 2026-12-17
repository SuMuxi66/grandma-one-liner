"""Entry for the make.fun bounty "Grandma's Funniest One-Liner".

Writes one line -- the funniest text message Grandma would send -- to
/output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Your cousin got engaged. No pressure. I just bought a dress, "
    "a hat, and reserved the church hall."
)


def main() -> None:
    # The gate reads UTF-8 text of at most 120 characters; keep the line exact.
    assert 1 <= len(LINE) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
