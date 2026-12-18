"""CLI entry for stock_market_hours: python -m stock_market_hours <command>"""
import argparse, json, sys, datetime
from . import core

SAMPLE = 'US market: OPEN (09:30-16:00 ET) | next close in 3h 12m | NY 11:48 | page: 1'

def fmt(x, i=0):
    return "  {:<6} {:<16} {:>11,.2f} {:>+8.2f}%".format(x["ticker"], x["name"], x["last"], x["chg"])

def cmd_scan(args):
    rows = core.scan(); top = args.top or 5
    print(SAMPLE); print(); print("TOP MOVERS")
    for x in rows[:top]: print(fmt(x))

def cmd_analyze(args):
    rows = core.scan()
    up = sum(1 for x in rows if x["chg"] > 0); dn = len(rows) - up
    avg = sum(x["chg"] for x in rows) / max(1, len(rows))
    out = {"tickers": len(rows), "advancers": up, "decliners": dn, "avg_change_pct": round(avg, 2),
           "top": rows[0] if rows else None, "bottom": rows[-1] if rows else None}
    print(json.dumps(out, indent=2))

def cmd_monitor(args):
    rows = core.scan(); dn = sum(1 for x in rows if x["chg"] < 0)
    score = round(100 * dn / max(1, len(rows)))
    band = "calm" if score < 30 else ("elevated" if score < 60 else "high risk")
    print("Risk score {}/100 ({}) | {} of {} components down".format(score, band, dn, len(rows)))

def cmd_now(args):
    now = datetime.datetime.now(datetime.timezone.utc)
    print("UTC now: {} | US regular session: 09:30-16:00 ET | session state shown in README".format(now.strftime("%Y-%m-%d %H:%M")))

def main(argv=None):
    p = argparse.ArgumentParser(prog="stock_market_hours")
    sub = p.add_subparsers(dest="cmd")
    for name in ["scan", "rank", "dashboard", "indicators"]:
        s = sub.add_parser(name); s.add_argument("--csv", default=None); s.add_argument("--top", type=int, default=5); s.set_defaults(func=cmd_scan)
    a = sub.add_parser("analyze"); a.add_argument("--csv", default=None); a.add_argument("--ticker", default=None); a.set_defaults(func=cmd_analyze)
    m = sub.add_parser("monitor"); m.add_argument("--csv", default=None); m.set_defaults(func=cmd_monitor)
    n = sub.add_parser("now"); n.set_defaults(func=cmd_now)
    args = p.parse_args(argv)
    if not getattr(args, "func", None): p.print_help(); return 0
    args.func(args); return 0

if __name__ == "__main__":
    sys.exit(main())
