"""Refresh each provider independently. A failed run never truncates market.js."""
import datetime as dt
import json
import math
import os
import re
import tempfile
import time
import urllib.request as web
from http.client import HTTPException
from pathlib import Path
from zoneinfo import ZoneInfo

import exchange_calendars as xc

SYMBOLS = dict(zip("MSFT GOOGL META AMZN AAPL NVDA".split(), [789019, 1652044, 1326801, 1018724, 320193, 1045810]))
NEW_YORK = ZoneInfo("America/New_York")
SOURCE_ERRORS = (OSError, HTTPException, ValueError, KeyError, TypeError, IndexError, StopIteration, ArithmeticError)
day = dt.date.fromisoformat


def get(symbol, ext, url):
    if os.getenv("KAG_CACHE"):
        path = Path("/tmp/sp.csv" if ext == "csv" else f"/tmp/{symbol}.{ext}")
        raw = path.read_text()
    else:
        time.sleep(0.5)
        request = web.Request(url, headers={"User-Agent": "KAG Stock Intelligence choaalpha-lang@users.noreply.github.com"})
        with web.urlopen(request, timeout=35) as response:
            raw = response.read().decode()
    return raw if ext == "csv" else json.loads(raw)


def require(condition):
    if not condition:
        raise ValueError("Invalid or incomplete data")


def calendar(now):
    # These US stocks follow the same regular sessions as XNYS. Exclude
    # the current bar before 18:00 ET, also on early-closing sessions.
    today = now.date()
    first = today - dt.timedelta(days=850)
    stop = today + dt.timedelta(days=14)
    exchange = xc.get_calendar("XNYS", start=first.isoformat(), end=stop.isoformat())
    dates = [s.date() for s in exchange.sessions]
    cutoff = today if now.hour >= 18 else today - dt.timedelta(days=1)
    # A week is complete ONLY on its final scheduled session. Never infer
    # that day from the last bar a delayed provider happened to deliver.
    weekly = [a.isoformat() for a, b in zip(dates, dates[1:])
              if a <= cutoff and a.isocalendar()[:2] != b.isocalendar()[:2]]
    return [d.isoformat() for d in dates if d <= cutoff], weekly


def financials(t, cik, today):
    payload = get(t, "sec", f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010}.json")
    require(int(payload["cik"]) == cik)
    g = payload["facts"]["us-gaap"]
    tags = ["Revenues" if t in ("GOOGL", "NVDA") else "RevenueFromContractWithCustomerExcludingAssessedTax",
            "NetIncomeLoss", "NetCashProvidedByUsedInOperatingActivities",
            "PaymentsToAcquireProductiveAssets" if t in ("AMZN", "NVDA") else "PaymentsToAcquirePropertyPlantAndEquipment"]

    def available(x):
        return (x["form"] in ("10-K", "10-Q") and x.get("start")
                and x["start"] < x["end"] <= x["filed"] <= today)

    sets = [[x for x in g[k]["units"]["USD"] if available(x)] for k in tags]
    last = max(sets[0], key=lambda x: (x["end"], x["filed"]))
    end = last["end"]
    refs = {}

    def record(x):
        acc = x["accn"]
        require(re.fullmatch(r"\d{10}-\d{2}-\d{6}", acc) and math.isfinite(x["val"]))
        url = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc.replace('-', '')}/{acc}-index.html"
        refs[acc] = [x["form"], x["filed"], url]
        return x["val"]

    record(last)

    def quarter(xs, e, trail=None, label=None):
        candidates = [x for x in xs if x["end"] == e and x["filed"] <= last["filed"]]
        item = max(candidates, key=lambda x: (x["start"], x["filed"]))
        duration = (day(e) - day(item["start"])).days
        require(80 <= duration < 380)
        terms = [item]
        value = record(item)
        if duration > 100:
            prev = max((x for x in xs if x["start"] == item["start"]
                        and 80 <= (day(e) - day(x["end"])).days <= 100
                        and x["filed"] <= last["filed"]), key=lambda x: x["filed"])
            value -= record(prev)
            terms.append(prev)
        if trail is not None:
            trail[label] = {
                "method": "direct" if len(terms) == 1 else "difference",
                "terms": [dict(start=x["start"], end=x["end"], filed=x["filed"],
                               url=refs[x["accn"]][2], usd=x["val"]) for x in terms],
            }
        return value / 1e9

    prior = max(x["end"] for x in sets[0] if 355 <= (day(end) - day(x["end"])).days <= 375)
    provenance = []
    rows = []
    for e in (prior, end):
        trail = {"end": e}
        rows.append([e, quarter(sets[0], e), quarter(sets[1], e),
                     quarter(sets[2], e, trail, "cfo"), quarter(sets[3], e, trail, "capex")])
        provenance.append(trail)

    def annual(xs):
        return {x["end"]: x for x in xs if x["form"] == "10-K" and x["filed"] <= last["filed"]
                and 350 < (day(x["end"]) - day(x["start"])).days < 380}

    sales = annual(sets[0] + [x for key in ("Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax")
                              if key != tags[0] for x in g.get(key, {}).get("units", {}).get("USD", []) if available(x)])
    years = sorted(sales)[-5:]
    require(len(years) == 5 and all(350 < (day(y)-day(x)).days < 380 for x, y in zip(years, years[1:])))
    flows = [(record(annual(sets[2])[y]) - record(annual(sets[3])[y])) / 1e9 for y in years]
    ends = sorted({x["end"] for x in sets[2] if 0 <= (day(end)-day(x["end"])).days < 350})
    require(len(ends) == 4)
    totals = [sum(quarter(xs, e) for e in ends) for xs in sets[1:3]]
    eps = {x["end"]: x for x in g["EarningsPerShareDiluted"]["units"]["USD/shares"]
           if available(x) and x["filed"] <= last["filed"] and 80 <= (day(x["end"])-day(x["start"])).days <= 100}
    fin = [years, flows, totals, [record(sales[y])/1e9 for y in (years[-4], years[-1])],
           [record(eps[e]) if e in eps else None for e in (prior, end)]]
    return last["filed"], rows, list(refs.values()), fin, provenance


def pricing(symbol, sessions, weekly):
    bars = get(symbol, "price", f"https://api.stockanalysis.com/api/symbol/s/{symbol}/history?range=1Y")["data"]
    p = sorted([(day(x["t"]).isoformat(), float(x["c"])) for x in bars if x["t"] <= sessions[-1]], reverse=True)
    require(len(p) >= 220 and len(set(d for d, v in p)) == len(p)
            and all(math.isfinite(v) and v > 0 for d, v in p))
    end = p[0][0]
    expected = [d for d in sessions if d <= end][-220:]
    require([d for d, v in p[:220]] == expected[::-1])
    prices = dict(p)
    weeks = [d for d in weekly if d <= end][-34:]
    require(len(weeks) == 34)

    def ma(count, offset=0):
        return sum(v for _, v in p[offset:offset+count])/count

    def weekly_ma(offset):
        return sum(prices[d] for d in weeks[offset:offset+30])/30

    quote = [end, p[0][1], p[1][1], round(ma(50), 4)]
    extra = [ma(150), ma(200), ma(200, 20), weeks[-1], prices[weeks[-1]], weekly_ma(4), weekly_ma(0), None]
    return quote, extra, prices


def index_prices():
    text = get(None, "csv", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500")
    return {d: float(v) for d, v in (l.split(",") for l in text.splitlines()[1:] if "," in l)
            if v and v != "." and math.isfinite(float(v)) and float(v) > 0}


def status(state, last, reason=""):
    return {"status": state, "reason": reason, "lastGood": last}


def refresh(path=Path("market.js"), now=None):
    now = now or dt.datetime.now(NEW_YORK)
    today = now.date().isoformat()
    sessions, weekly = calendar(now)
    old = {x[0]: x for x in json.loads(path.read_text().split("=", 1)[1])} if path.exists() else {}
    try:
        sp = index_prices()
    except SOURCE_ERRORS:
        sp = {}
    out = []
    for t, cik in SYMBOLS.items():
        cached = old.get(t)
        previous = cached[8] if cached and len(cached) > 8 else {}
        try:
            filed, rows, refs, fin, provenance = financials(t, cik, today)
            require(not cached or (rows[-1][0], filed) >= (cached[3][-1][0], cached[1]))
            sec = status("ok", filed)
        except SOURCE_ERRORS:
            if not cached:
                raise
            filed, rows, refs, fin = cached[1], cached[3], cached[5], cached[6]
            provenance = previous.get("provenance", [])
            sec = status("cached", filed, "provider_unavailable")
        if (day(today) - day(rows[-1][0])).days > 150:
            sec = status("stale", filed, "old_period")

        try:
            quote, extra, prices = pricing(t, sessions, weekly)
            require(not cached or quote[0] >= cached[4][0])
            price = status("ok", quote[0])
        except SOURCE_ERRORS:
            if not cached:
                raise
            quote, extra, prices = cached[4], list(cached[7]), {}
            price = status("cached", quote[0], "provider_unavailable")
        if quote[0] != sessions[-1]:
            price = status("stale", quote[0], "missing_close")

        end = quote[0]
        target = (day(end) - dt.timedelta(days=182)).isoformat()
        base = max((d for d in prices if d <= target and d in sp), default=None)
        previous_rs = cached[7][7] if cached and cached[4][:2] == quote[:2] else None
        if base and end in sp and (day(target)-day(base)).days <= 7:
            extra[7] = [base, prices[base], sp[base], sp[end]]
            index = status("ok", end)
        elif previous_rs:
            extra[7] = previous_rs
            index = status("cached", end, "provider_unavailable")
        else:
            extra[7] = None
            last = max((d for d in sp if d <= end), default=previous.get("index", {}).get("lastGood"))
            index = status("stale", last, "unmatched_dates")
        if end != sessions[-1] and extra[7]:
            index = status("stale", end, "missing_close")
        info = dict(asOf=today, sec=sec, price=price, index=index, expectedClose=sessions[-1],
                    expectedWeek=weekly[-1], provenance=provenance)
        for provider in ("sec", "price", "index"):
            source = info[provider]
            if source["status"] != "ok":
                print(f"::warning::{t} {provider} {source['status']} {source['reason']} {source['lastGood']}")
        out.append([t, filed, refs[0][2], rows, quote, refs, fin, extra, info])

    payload = "const data=" + json.dumps(out, allow_nan=False) + "\n"
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as tmp:
        temp = Path(tmp.name)
        try:
            tmp.write(payload)
            tmp.flush()
            os.fsync(tmp.fileno())
            tmp.close()
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    refresh()
