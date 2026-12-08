"""Write the Solana research formula entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "06:00 WIB cron: 1) Helius RPC+webhooks: SOL/DEX volume, large transfers; "
    "Birdeye/DexScreener: new pairs, liquidity, holders; Jito tip floor + Solana status for congestion. "
    "2) Alert only if liquidity ≥$50k, 1h volume ≥3× 24h average, top-10 holders <35%, mint/freeze authority revoked. "
    "3) Claude writes a 5-line brief citing source+timestamp; no source, no claim. "
    "4) Telegram: P1 immediate, P2 hourly digest; dedupe by mint+rule, 6h cooldown. "
    "5) Cache, backoff on 429, stale banner if any feed >10m old; log alerts for next-day hit-rate review."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
