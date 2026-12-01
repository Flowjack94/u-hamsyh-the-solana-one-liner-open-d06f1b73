#!/usr/bin/env python3
"""The Solana One-Liner Open — make.fun entry by @flowjack94.

Candidates (drafted fresh in this session, judged against the 5 criteria):
  A. "Solana settles a payment in under a second for less than a penny
      — the world's cash register, minus the queue."
  B. "Send money on Solana and it's settled before you blink,
      for less than a cent."
  C. "Solana moves money in under a second for less than a penny
      — faster than your card, cheaper than your coffee."

Picked A. Why it wins:
  1. Names TWO real things the network does well (sub-second settlement,
     sub-cent fees) — no other chain's slogan could claim both so plainly.
  2. Specific and surprising: a concrete image ("the world's cash register,
     minus the queue") instead of a generic "fast and cheap" slogan.
  3. Few words, one breath, repeatable to a friend.
  4. About the network (settlement), not a coin, price or promised return.
  5. Plain English — no jargon a non-crypto reader would trip over.
"""

import os

ENTRY = (
    "Solana settles a payment in under a second for less than a penny "
    "\u2014 the world's cash register, minus the queue."
)


def main() -> None:
    # Enforce the competition gate locally: 1-200 chars, not only whitespace.
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry fails gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")


if __name__ == "__main__":
    main()
