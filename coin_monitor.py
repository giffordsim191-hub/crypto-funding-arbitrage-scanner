#!/usr/bin/env python3
"""Fetch normalized funding rates for specific symbols across all venues via PerpEdge free API."""
import sys
import requests

API_BASE = "https://getperpedge.com"


def main():
    symbols = [s.upper() for s in sys.argv[1:]] or ["BTC", "ETH", "SOL", "HYPE"]
    for sym in symbols:
        res = requests.get(f"{API_BASE}/api/funding/{sym}", timeout=15)
        res.raise_for_status()
        data = res.json()
        print(f"\n=== {sym} (Updated {data['updatedAt']}) ===")
        for q in data.get("quotes", []):
            apr = (q["fundingRate"] / q["intervalHours"]) * 24 * 365 * 100
            print(
                f"  {q['exchange']:<12} | price=${q['markPrice']:<12.4f} | "
                f"rate={q['fundingRate']*100:+.4f}% ({q['intervalHours']}h) | APR={apr:+.2f}%"
            )


if __name__ == "__main__":
    main()
