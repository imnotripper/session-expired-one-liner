#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

One line, at most 199 characters: the 'your session has expired, please
log in again' notice, rewritten as funny and as painful as possible.

The joke: a triple list of everything the user just lost (cart, form,
forty minutes of careful typing) builds the setup without telegraphing
the punchline, which lands on the final words — the session didn't time
out because of anything the user did wrong, but because they dared to
blink. The laugh comes with a wince: everyone has lost work to a login
screen exactly like this.
"""

import os

LINE = (
    "Your session has expired. Your cart, your form, your forty minutes "
    "of careful typing \u2014 all of it, gone, because you dared to blink."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be exactly one line"
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
