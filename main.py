#!/usr/bin/env python3
"""Final entry: one-line excuse in the router's own voice.

Candidates weighed:
1. "Sorry, I panicked: the microwave started screaming, 39 devices
   jumped on, and my little green light decided to blink orange
   and quit." (133 chars) -- concrete, but "and quit" lands flat;
   the apology opening also softens the router's attitude.
2. "I didn't drop your call -- I fainted: 41 devices, your
   neighbor's microwave, and a firmware update all hit me while
   my light was still blinking for help." (152 chars) -- vivid,
   but the list of three causes dilutes the punchline and
   "blinking for help" is a familiar image.
3. "I quit mid-Zoom because the microwave was yelling, 42 devices
   were freeloading, and my blinking light is not a cry for more
   bandwidth." (134 chars) -- "freeloading" is funny, yet the
   Zoom reference narrows it and the ending explains the joke
   instead of twisting it.
4. "I saw 47 devices, a microwave, and your 3 a.m. update queue --
   so I blinked orange and played dead until the screaming
   stopped." (126 chars) -- "played dead" is quotable, but the
   setup reads like an inventory before the joke starts.

Winner (143 chars): keeps the two most router-specific culprits
(a screaming microwave on the same band, dozens of freeloading
devices), turns the blinking orange light every user has stared
at into a deliberate act, and ends on the twist "me tapping out,
not buffering" -- the drop was a choice, not a failure. That
reframe is the quotable beat, and it reads funny on first pass
without a generic "it's not you, it's me" cliche.
"""

import os
import sys

LINE = (
    "I dropped you because the microwave was screaming, 41 devices were "
    "freeloading, and my blinking orange light was me tapping out, "
    "not buffering."
)


def main() -> int:
    if not LINE.strip() or "\n" in LINE or not 1 <= len(LINE) <= 200:
        print("gate check failed", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
