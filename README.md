<p align="center">
  <a href="https://zaserbinomk.github.io/stock-market-hours/">
    <img src="docs/assets/banner.svg" alt="Stock Market Hours" width="840">
  </a>
</p>

<a href="https://zaserbinomk.github.io/stock-market-hours/">⬆️ Open the Stock Market Hours website</a>

<h1 align="center">Stock Market Hours</h1>

<p align="center"><em>Stock market hours CLI: US pre-market, regular and after-hours sessions, holidays and local time for NYSE/Nasdaq.</em></p>

---

## What it does

- US session state: pre-market / open / after-hours / closed
- NYSE & Nasdaq holiday calendar
- Timezone conversion for any city

## Quick start

```bash
git clone https://github.com/zaserbinomk/stock-market-hours
cd stock-market-hours
pip install -r requirements.txt
python -m stock_market_hours now
```

## Sample output

```text
US market: OPEN (09:30-16:00 ET) | next close in 3h 12m | NY 11:48 | page: 1
```

## Markets & indices

Covers NYSE and Nasdaq trading hours (and early closes) in US Eastern time; also reports local market hours for the Hang Seng Index (Hong Kong), Nikkei 225 (Tokyo) and FTSE 100 (London).

## FAQ

**What are US stock market hours?** — Regular session 09:30–16:00 ET; pre-market 04:00–09:30 and after-hours 16:00–20:00 ET.
**Are holidays included?** — Yes — the bundled NYSE/Nasdaq holiday list is used.
**Is this investment advice?** — No. Educational use only.

## Citation

```bibtex
@software{stock_market_hours,
  title = {Stock Market Hours},
  author = {zaserbinomk},
  year = {2026},
  url = {https://github.com/zaserbinomk/stock-market-hours}
}
```

Code: https://github.com/zaserbinomk/stock-market-hours

## Disclaimer

Educational and informational use only. Not investment advice.
