# PerpEdge Python Funding Rate Arbitrage Scanner

Zero-API-key Python toolkit for scanning real-time cross-exchange crypto perpetual funding rate arbitrage opportunities across **Hyperliquid, OKX, Gate.io, MEXC, KuCoin, dYdX v4, and Binance**.

Unlike raw funding dashboards, every opportunity is normalized for **1h vs 4h vs 8h** settlement intervals and adjusted for **4x round-trip trading fees + slippage** to compute true **Net APR** and **Break-Even Days**.

- **Live Web Calculator**: https://getperpedge.com
- **Free Public JSON API Docs**: https://getperpedge.com/api-docs

## Quick Start (Zero Dependencies Beyond `requests`)

```bash
pip install requests
python perpedge_scanner.py --notional 10000 --days 7 --order-type maker --max-breakeven 3
```

## Example Output

```text
Live Cross-Exchange Funding Arbs ($10,000/leg, 7d hold, maker):
SYMBOL   LONG          SHORT         GROSS APR   NET APR   BREAK-EVEN   EST 7D NET
UMA      kucoin        hyperliquid   +1109.7%    +1097.1%  0.1d         +$2,103.27
ZETA     hyperliquid   gate          +603.8%     +591.2%   0.2d         +$1,132.97
```

## Monitor Specific Coins

```bash
python coin_monitor.py BTC ETH SOL HYPE
```

## Free JSON API Endpoints

- `GET https://getperpedge.com/api/opportunities?notional=10000&days=7&orderType=maker&limit=20`
- `GET https://getperpedge.com/api/funding/SOL`

## License

MIT
