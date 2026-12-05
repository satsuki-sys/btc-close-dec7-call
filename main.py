"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call and one sentence of reasoning to
/output/entry.txt. Deterministic, standard library only, no network.

Grounding (researched 2026-12-06, before the 7 December close):
- BTC/USDT crashed from ~$59,000 on 2 December to a $45,500 close on
  4 December, then flushed intraday to $40,833 on 5 December.
- The driver was the quantum-computing panic: warnings from major US
  tech companies and cybersecurity officials that quantum advances
  threaten current encryption, plus heavy spot ETF outflows.
- $42,000 was the exact daily low printed on 4 December, a tested
  level; price recovered back above it after the 5 December flush.
- Price was trading near $43,200 late on 5 December, stabilising
  above the $42,000 low as the panic leg exhausted.

Revision note: the first draft said only that selling was exhausted.
This version names the flow behind the stabilisation — spot ETF
outflows pausing into the weekend — and moves the call to $42,317,
still pinned just above the tested $42,000 low.
"""

import os

ENTRY_TEXT = (
    "Bitcoin closes at $42,317 on 7 December as buyers defend the $42,000 "
    "low printed on 4 December after the quantum-computing panic flush to "
    "$40,833, with spot ETF outflows pausing into the weekend."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
