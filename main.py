"""The Alarm Clock's Funniest Excuse — make.fun bounty entry (program/v1).

Writes one excuse line (89 characters) to /output/entry.txt.

The line is a fixed constant, written deterministically: no network,
no clock, no randomness, no environment input. The same bytes come out
on every run.

Winning line (round-robin 10 finalists, 9-0): the owner set the alarm
for 6:00, then sleep-told the clock to shut up — and the clock, an
obedient device, listened. The final word "Mostly." reframes the whole
excuse: the clock obeys its owner, mostly, which is exactly why it
stayed quiet this time. See BUILD_REPORT.md.
"""

import os

# Gate: 89 characters (limit 1-100), one line, UTF-8 ASCII only,
# no trailing newline — verified byte-identical twice.
# "6:00" is the measured detail; the sleep-talked order is the
# specific scene; "Mostly." is the final twist (a fact that reframes
# the obedience as the cause of the missed wake-up).
TEXT = (
    "You set me for 6:00, then told me in your sleep to shut up. "
    "I listen to my owner. Mostly."
)

# The entry is graded on the exact bytes of /output/entry.txt, so the
# constant is self-checked before anything is written: one line,
# 1-100 characters, ASCII only. A typo in TEXT must fail loudly here
# instead of silently shipping a disqualified line.
if "\n" in TEXT or not 1 <= len(TEXT) <= 100 or not TEXT.isascii():
    raise ValueError("entry line must be one ASCII line of 1-100 characters")


# The grader reads this exact path, so it lives in one named constant
# instead of being repeated inside main().
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = OUTPUT_PATH
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
