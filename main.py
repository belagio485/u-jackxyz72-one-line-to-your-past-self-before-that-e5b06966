"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to a past self
moments before a regretted trade. Deterministic, no network, no secrets.
"""

from pathlib import Path

ENTRY = (
    "Past me, put the phone down \u2014 that $612 leveraged long at 2:13 a.m., "
    "'researched' for 90 seconds off a Telegram call, liquidates in 4 minutes "
    "and you'll still be calling it 'almost' next year."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars, {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
