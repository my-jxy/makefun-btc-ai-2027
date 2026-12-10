"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt. Pure standard library, deterministic: the
same line on every run, no clock, no network, no randomness.
"""

import os

LINE = (
    "By end of 2027, I give ~60% odds that at least one public agent "
    "marketplace prices API calls in sats on Lightning, and one AI agent "
    "loses over $1M in BTC to a prompt-injection theft."
)


def main() -> None:
    # Gate check, mirroring the competition's own gate: 1-200 chars, not
    # only whitespace. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} chars, outside 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
