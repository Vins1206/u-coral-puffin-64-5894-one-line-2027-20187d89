"""One Line, 2027 — u-coral-puffin-64-5894-one-line-2027-20187d89.

Writes one bold sentence (<=200 chars) predicting Bitcoin / gold / AI in
2027 to /output/entry.txt. Deterministic, stdlib only, no network.

Candidates drafted (judge weighs boldness first, then wit, then punch):
1. "In 2027, Bitcoin crosses $500,000 as AI agents become its biggest
   buyers, and gold watches from $5,000 an ounce."
2. "Bitcoin hits $500,000 in 2027, bought mostly by AI agents who never
   sleep, never panic, and never ask your permission."
3. "By December 2027, gold passes $5,000 while Bitcoin passes $500,000 -
   the old money and the new money both fleeing the dollar."
4. "In 2027, your AI assistant will own more Bitcoin than you do, and it
   will sell yours first when the market turns."
5. "Bitcoin closes 2027 above $1 million after the first AI-run fund flips
   gold's market cap in a single quarter."
6. "In 2027, Bitcoin hits $300,000 - not because humans bought it, but
   because AI agents stopped asking permission."
7. "Gold hits $6,000 in 2027, Bitcoin hits $500,000, and the dollar becomes
   the only asset nobody brags about holding."

PICKED: #2. Boldest specific number ($500,000, well above the crowded
$250k-$300k lines), a concrete mechanism (AI agents as the marginal buyers),
and a memorable triple punch (never sleep / never panic / never ask
permission) that rewards a second read. Single sentence, no hedging.
"""

import os

ENTRY = (
    "Bitcoin hits $500,000 in 2027, bought mostly by AI agents who never "
    "sleep, never panic, and never ask your permission."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} out of gate"
    assert "\n" not in text, "entry must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    # No trailing newline: the gate counts every character in entry.txt,
    # so the file holds exactly this sentence and nothing else.
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
