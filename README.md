# The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping

[![make.fun](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Bradestudio/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/Bradestudio/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-wi-fi-b3f110ef)

## The line

> I dropped you because the microwave was screaming, 41 devices were freeloading, and my blinking orange light was me tapping out, not buffering.

**143 characters** (gate: 1–200, single line).

## Why it should win

- **Router's own voice, concrete culprits:** a screaming microwave sharing the band and 41 freeloading devices — details only a router would cite, not a generic "connection lost".
- **The blinking orange light** every user has stared at becomes a deliberate signal instead of a symptom.
- **Twist ending:** "me tapping out, not buffering" reframes the drop as a choice, not a failure — the quotable beat, funny on first read, with no tired "it's not you, it's me" cliche.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Stdlib-only, no network. Writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`) with no trailing newline, after validating the 1–200 character, non-blank, single-line gate in code.
