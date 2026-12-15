#!/usr/bin/env python3
"""Entry for 'One Line, Real Pain: Deploying on a Friday'.

The line names one definite blast radius (4,812 invoices dated
tomorrow, from a single timezone fix shipped at 16:47 on Friday)
and the human cost that followed: Sari voiding every one of them
by hand through Saturday. One small change, one long weekend.
"""

import os

ENTRY = (
    "16:47 Friday: my one-line timezone fix sent 4,812 invoices "
    "dated tomorrow; Sari voided them by hand all Saturday."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
