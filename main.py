# SPDX-License-Identifier: MIT
"""Emit a reusable cold-email formula as entry.txt.

The whole point of a formula is that a rep can copy it, swap each
[bracket] for one concrete detail about the prospect, and send it
without rewriting the structure. So the text below is kept short,
has subject options up front, one ask in the body, and a polite
breakup follow-up for day three.
"""

import os
from pathlib import Path

# --- The entry itself -------------------------------------------------------
# Rules baked into the wording:
#   * personalised opener tied to a visible trigger, not flattery
#   * proof borrowed from a similar company, with a number and a timeframe
#   * exactly one call to action (a 15-minute look), with an easy "no"
#   * a P.S. async fallback for people who hate calls
ENTRY = """Replace every [bracket] with one specific detail - never send as-is.

Subject (pick one):
1. [first name], quick idea for [company]
2. Saw [trigger] - worth a look?
3. How [similar company] got [result]
4. [pain point] at [company]?

Hi [first name],

Saw [trigger: hiring / funding / launch / your post on X]. That is usually when [role]s start feeling [pain point].

[product] helps [similar company] achieve [result: e.g. 30% more replies] in [timeframe], without [hassle: new headcount / switching tools].

Worth a 15-min look at what that could mean for [company]? If the timing is off, just say so and I will close the loop.

[your name]
[title] | [company]

P.S. Prefer async? Reply "demo" and I will send a 2-min walkthrough.

Follow-up (day 3, breakup):
[first name], should I close your file? I can send the 2-min demo, or park this until [next quarter]. One word works: "demo", "later", or "no". - [your name]
"""

# The bounty caps the formula at 1000 characters, trailing newline
# included. Keep an eye on this when tweaking the copy above: adding
# one more subject variant is exactly the kind of edit that breaks it.
CHAR_LIMIT = 1000


def check_length(text: str) -> None:
    """Fail loudly instead of writing an over-length entry."""
    if len(text) > CHAR_LIMIT:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {CHAR_LIMIT} limit"
        )


def output_directory() -> Path:
    """Where the harness expects entry.txt, in priority order."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    check_length(ENTRY)
    directory = output_directory()
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {destination} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
