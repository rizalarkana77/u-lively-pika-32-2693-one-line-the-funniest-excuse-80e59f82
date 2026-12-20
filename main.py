#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Calling in Sick.

Prints the entry: a single line, well under the 160-character limit.
"""

ENTRY = (
    "Sorry, I can't come in today \u2014 I sneezed so hard my soul "
    "logged out, and IT says the password reset takes 24 hours."
)


def main() -> None:
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    assert "\n" not in ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
