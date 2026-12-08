"""Entrypoint for 'The Daily Solana Research Formula' (make.fun).

Writes the daily Solana research + alerting formula to /output/entry.txt.
The formula is a 5-step loop: pull named feeds, gate on liquidity, score
signals 0-100 with fixed rules, alert once per token per 4h to Telegram,
and fail safe and loud. Standard library only.
"""

import os

TEXT = (
    "1) 06:55 UTC cron pulls Jupiter price, Helius on-chain (tx count, wallets, whales >10k SOL), "
    "Dexscreener pairs/liq, Santiment sentiment. 2) Gate liq >$100k, then rules score 0-100: token +/-5%/1h=25, vol 3x 7d med=25, "
    "whale >10k SOL=25, sentiment z>2=25; GPT-5-mini writes each alert. 3) Alert >=70 to Telegram, 1/token/4h, dedup key token+signal+4h in SQLite. "
    "4) Quiet Sunday: digest only. Violent day (SOL >3%/1h): 15-min loop, cap 10/day, $0.50 max. "
    "5) Any 429: backoff 60s x3 then page; missing feed: tag STALE, use last <2h else freeze"
)

# The gate requires UTF-8 text of 1-600 characters, not only whitespace.
# Final text is 540 chars: 90.0% of the gate.
GATE_MIN = 1
GATE_MAX = 600


def entry_text():
    """Return the formula, refusing to hand in text the gate would reject."""
    text = TEXT
    if not (GATE_MIN <= len(text) <= GATE_MAX) or not text.strip():
        raise SystemExit("entry text violates the 1-600 char gate")
    if len(text.encode("utf-8")) != len(text):
        raise SystemExit("entry text must be plain ASCII under the gate")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry_text())


if __name__ == "__main__":
    main()
