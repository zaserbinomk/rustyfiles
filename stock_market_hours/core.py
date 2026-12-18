"""Core calculations for stock-market-hours."""
from __future__ import annotations
import csv, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data" / "stock-market-hours.csv"

def load(path=None):
    p = pathlib.Path(path) if path else DATA
    rows = []
    with open(p, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows

def pct_change(a, b):
    return (b - a) / a * 100 if a else 0.0

def sma(vals, n):
    if len(vals) < n: return sum(vals) / len(vals) if vals else 0.0
    return sum(vals[-n:]) / n

def rsi(vals, n=14):
    if len(vals) <= n: return 50.0
    gains = losses = 0.0
    for i in range(-n, 0):
        d = vals[i] - vals[i-1]
        if d >= 0: gains += d
        else: losses -= d
    if losses == 0: return 100.0
    rs = (gains / n) / (losses / n)
    return round(100 - 100 / (1 + rs), 1)

def summarize(rows):
    closes = [float(r["close"]) for r in rows]
    return {
        "last": closes[-1],
        "change_1d": round(pct_change(closes[-2], closes[-1]), 2) if len(closes) > 1 else 0.0,
        "change_30d": round(pct_change(closes[0], closes[-1]), 2) if len(closes) > 1 else 0.0,
        "sma20": round(sma(closes, 20), 2),
        "sma50": round(sma(closes, 50), 2),
        "rsi14": rsi(closes),
    }

def scan(rows=None):
    rows = rows if rows is not None else load()
    out = []
    for r in rows:
        out.append({"ticker": r["ticker"], "name": r.get("name", r["ticker"]),
                     "last": float(r["last"]), "chg": float(r["change_pct"])})
    out.sort(key=lambda x: -x["chg"])
    return out
