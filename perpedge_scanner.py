#!/usr/bin/env python3
"""Scan live cross-exchange crypto perpetual funding rate arbitrage via PerpEdge free API."""
import argparse
import requests

API_BASE = "https://getperpedge.com"


def main():
    parser = argparse.ArgumentParser(description="PerpEdge Live Funding Rate Arbitrage Scanner")
    parser.add_argument("--notional", type=float, default=10000, help="Position size per leg in USD")
    parser.add_argument("--days", type=float, default=7, help="Expected holding period in days")
    parser.add_argument("--order-type", choices=["taker", "maker"], default="taker")
    parser.add_argument("--max-breakeven", type=float, default=5.0, help="Max break-even days")
    parser.add_argument("--limit", type=int, default=20)
    args = parser.parse_args()

    res = requests.get(
        f"{API_BASE}/api/opportunities",
        params={
            "notional": args.notional,
            "days": args.days,
            "orderType": args.order_type,
            "limit": args.limit,
        },
        timeout=15,
    )
    res.raise_for_status()
    data = res.json()

    rows = [
        o for o in data.get("opportunities", [])
        if o.get("breakEvenDays") is not None and o["breakEvenDays"] <= args.max_breakeven
    ]

    print(f"PerpEdge Live Arbs (${args.notional:,.0f}/leg, {args.days}d, {args.order_type}) | Updated {data['updatedAt']}")
    print(f"{'SYMBOL':<10} {'LONG':<13} {'SHORT':<13} {'GROSS APR':>10} {'NET APR':>10} {'BE DAYS':>8} {'NET USD':>10}")
    print("-" * 80)
    for o in rows:
        print(
            f"{o['symbol']:<10} {o['longExchange']:<13} {o['shortExchange']:<13} "
            f"{o['grossAprPct']:>+9.1f}% {o['netAprPct']:>+9.1f}% "
            f"{o['breakEvenDays']:>7.1f}d {o['netProfitUsd']:>+10.2f}"
        )


if __name__ == "__main__":
    main()
