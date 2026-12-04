"""SOL Tomorrow: The Sharpest Call Wins.

Writes one short Solana price call for tomorrow (Sat 5 Dec 2026) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

Call (checked against live SOL price ~$67 on Fri 4 Dec 2026, after a
sharp sell-off to a $62.35 intraday low): a modest oversold bounce
toward $69, capped by $71 overhead supply, invalidated below $64.
"""

import os

CALL = (
    "SOL closes tomorrow near $69. The $62.35 sweep flushed leveraged "
    "longs and dip buyers are stepping in, but $71 overhead supply caps "
    "the bounce. Wrong if SOL closes below $64 - that breaks the bounce "
    "and reopens $60."
)


def main() -> None:
    # Gate check: the entry must be 1-300 chars of non-whitespace text.
    if not 1 <= len(CALL.strip()) <= 300:
        raise ValueError(
            f"call is {len(CALL.strip())} chars, outside the 1-300 gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(CALL)


if __name__ == "__main__":
    main()
