#!/usr/bin/env python3
"""Haalt de aanbiedingen van Jumbo, Lidl, Aldi en Dirk op en schrijft data/deals-<winkel>.json.

Leest de openbare aanbiedingenpagina's van de supermarkten zelf (de gegevens die
in de pagina zitten). Alleen standaardbibliotheek.

    python3 scripts/fetch_stores.py              # alle winkels
    python3 scripts/fetch_stores.py jumbo dirk   # alleen deze

Een winkel waarvoor minder dan 10 aanbiedingen gevonden worden, wordt niet
overschreven. Het script stopt met exitcode 1 als geen enkele winkel lukte.
"""
import datetime as dt
import html
import json
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brands import guess_brand  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "nl-NL,nl;q=0.9,en;q=0.6",
}
TODAY = dt.date.today()


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def script_by_id(page, sid):
    m = re.search(r'<script[^>]*id="%s"[^>]*>(.*?)</script>' % re.escape(sid), page, re.S)
    return m.group(1) if m else None


def devalue(text):
    """Pakt het Nuxt-formaat (__NUXT_DATA__) uit tot gewone Python-objecten."""
    arr = json.loads(text)
    memo = {}

    def h(i):
        if not isinstance(i, int) or i < 0 or i >= len(arr):
            return None
        if i in memo:
            return memo[i]
        v = arr[i]
        if isinstance(v, list):
            if v and isinstance(v[0], str) and v[0] in ("ShallowReactive", "Reactive", "Ref", "ShallowRef", "EmptyRef", "EmptyShallowRef"):
                out = h(v[1]) if len(v) > 1 else None
            elif v and isinstance(v[0], str) and v[0] == "Date":
                out = v[1]
            elif v and isinstance(v[0], str) and v[0] in ("Set", "Map", "null", "BigInt", "RegExp"):
                out = None
            else:
                out = []
                memo[i] = out
                out.extend(h(x) for x in v)
                return out
        elif isinstance(v, dict):
            out = {}
            memo[i] = out
            for k, x in v.items():
                out[k] = h(x)
            return out
        else:
            out = v
        memo[i] = out
        return out

    return arr, h


def mech_price(mech, was=None):
    """Prijs per stuk en kortingspercentage uit een actietekst."""
    t = (mech or "").lower().replace(",", ".")
    price = pct = None
    if m := re.search(r"(\d+)\s*voor\s*(?:€\s*)?(\d+(?:\.\d+)?)", t):
        price = float(m.group(2)) / int(m.group(1))
    elif m := re.search(r"(\d+)\s*\+\s*(\d+)\s*gratis", t):
        a, b = int(m.group(1)), int(m.group(2))
        pct = round(b / (a + b) * 100)
    elif "2e halve prijs" in t or "tweede halve prijs" in t:
        pct = 25
    elif m := re.search(r"(\d+)\s*%", t):
        pct = int(m.group(1))
    elif m := re.search(r"voor\s*(?:€\s*)?(\d+(?:\.\d+)?)", t):
        price = float(m.group(1))
    if was and price and not pct and price < was:
        pct = round((1 - price / was) * 100)
    if was and pct and not price:
        price = round(was * (1 - pct / 100), 2)
    return price, pct


def deal(store, id_, title, brand, unit, category, price, was, pct, mech, until, image):
    title = html.unescape((title or "").strip())
    if not title:
        return None
    if price and was and was > price and not pct:
        pct = round((1 - price / was) * 100)
    if not pct and not price:
        return None
    return {
        "id": str(id_ or title),
        "title": title,
        "brand": (brand or guess_brand(title, store) or "").strip(),
        "unit": (unit or "").strip(),
        "category": category or "Overig",
        "price": round(price, 2) if price else None,
        "was": round(was, 2) if was else None,
        "pct": pct,
        "mechanism": (mech or "").strip(),
        "until": until,
        "image": image,
    }


def unix_date(ts):
    try:
        return dt.datetime.fromtimestamp(int(ts), dt.timezone(dt.timedelta(hours=1))).date().isoformat()
    except Exception:
        return None


# ---------- Jumbo ----------
def jumbo():
    page = get("https://www.jumbo.com/aanbiedingen/nu")
    raw = script_by_id(page, "__NUXT_DATA__")
    arr, h = devalue(raw)
    out = []
    for i, v in enumerate(arr):
        if isinstance(v, dict) and "volumeDiscounts" in v and "tags" in v and "title" in v:
            p = h(i)
            if not p or p.get("hidden") or p.get("active") is False:
                continue
            tags = [t.get("text") for t in (p.get("tags") or []) if isinstance(t, dict) and t.get("text")]
            mech = " · ".join(tags)
            price, pct = mech_price(mech)
            end = ((p.get("end") or {}).get("iso") or "")[:10] or None
            out.append(deal("jumbo", p.get("id"), p.get("title"), None, p.get("subtitle"), p.get("group"), price, None, pct, mech, end, p.get("image")))
    return out


# ---------- Lidl ----------
class GridParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k == "data-grid-data" and v:
                try:
                    self.items.append(json.loads(v))
                except Exception:
                    pass


def lidl():
    page = get("https://www.lidl.nl/c/aanbiedingen/a10008785")
    gp = GridParser()
    gp.feed(page)
    out = []
    for d in gp.items:
        pr = d.get("price") or {}
        price = pr.get("price")
        disc = pr.get("discount") or {}
        was = pr.get("oldPrice") or disc.get("deletedPrice")
        pct = disc.get("percentageDiscount")
        mech = disc.get("bargainHintText") or ""
        lp = d.get("lidlPlus") or []
        if not was and lp and isinstance(lp, list):
            lpp = ((lp[0] or {}).get("price") or {}).get("price")
            if lpp and price and lpp < price:
                was, price, mech = price, lpp, "Lidl Plus-prijs"
        if not was:
            continue
        brand = (d.get("brand") or {}).get("name") if isinstance(d.get("brand"), dict) else None
        if brand in ("-", ""):
            brand = None
        unit = ((pr.get("packaging") or {}).get("text") or "")
        out.append(deal("lidl", d.get("productId") or d.get("erpNumber"), d.get("fullTitle") or d.get("title"), brand, unit,
                        d.get("category"), price, was, pct, mech, unix_date(d.get("storeEndDate")), d.get("image")))
    return out


# ---------- Aldi ----------
def aldi():
    page = get("https://www.aldi.nl/aanbiedingen.html")
    nd = json.loads(script_by_id(page, "__NEXT_DATA__"))
    api = None

    def walk(o, depth=0):
        nonlocal api
        if api or depth > 14:
            return
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "apiData" and isinstance(v, str):
                    api = v
                    return
                walk(v, depth + 1)
        elif isinstance(o, list):
            for v in o:
                walk(v, depth + 1)

    walk(nd)
    data = json.loads(api)
    offer = next(x for x in data if x and x[0] == "OFFER_GET")[1]["res"]["algoliaDataMap"]
    out = []
    for oid, e in offer.items():
        cp = e.get("currentPrice") or {}
        price = cp.get("priceValue")
        was = (cp.get("strikePrice") or {}).get("strikePriceValue")
        mech = ((cp.get("priceTagLabels") or {}).get("promoText1") or "")
        if not was:
            p2, pct2 = mech_price(mech, None)
            if not pct2:
                continue
        cats = ((e.get("hierarchicalCategories") or {}).get("lvl0") or ["Overig"])
        img = next((a.get("url") for a in (e.get("assets") or []) if isinstance(a, dict) and a.get("url")), None)
        brand = (e.get("brandName") or "").title() if (e.get("brandName") or "").isupper() else e.get("brandName")
        out.append(deal("aldi", oid, e.get("name"), brand, e.get("salesUnit"), cats[0], price, was, None, mech, unix_date(cp.get("validUntil")), img))
    return out


# ---------- Dirk ----------
def dirk():
    page = get("https://www.dirk.nl/aanbiedingen")
    arr, h = devalue(script_by_id(page, "__NUXT_DATA__"))
    out = []
    for i, v in enumerate(arr):
        if isinstance(v, dict) and "actionPrice" in v and "offerId" in v:
            o = h(i)
            arts = o.get("articles") or o.get("products") or []
            a0 = arts[0] if arts and isinstance(arts[0], dict) else {}
            info = a0.get("productInformation") or {}
            price = o.get("actionPrice") or a0.get("offerPrice")
            was = a0.get("normalPrice") or o.get("maxPrice") or None
            if was and price and was <= price:
                was = o.get("maxPrice") if (o.get("maxPrice") or 0) > price else None
            mech = o.get("bannerText") or ""
            p2, pct = mech_price(mech, was)
            if not was and not pct:
                continue
            img = "https://web-fileserver.dirk.nl/" + o["imageFilename"] if o.get("imageFilename") else None
            out.append(deal("dirk", o.get("offerId"), o.get("description") or info.get("headerText"), info.get("brand"),
                            o.get("packagingDescription") or info.get("packaging"), info.get("department"), price, was, pct, mech,
                            o.get("disclaimerEndDate"), img))
    return out


STORES = {"jumbo": ("Jumbo", jumbo), "lidl": ("Lidl", lidl), "aldi": ("Aldi", aldi), "dirk": ("Dirk", dirk)}


def valid_until(deals):
    limit = (TODAY + dt.timedelta(days=21)).isoformat()
    dates = [(d.get("until") or "")[:10] for d in deals]
    dates = [x for x in dates if TODAY.isoformat() <= x <= limit]
    return max(set(dates), key=dates.count) if dates else (TODAY + dt.timedelta(days=(6 - TODAY.weekday()))).isoformat()


def main():
    want = [a for a in sys.argv[1:] if a in STORES] or list(STORES)
    ok = 0
    for slug in want:
        name, fn = STORES[slug]
        try:
            deals = [d for d in fn() if d]
        except Exception as e:
            print(f"{name}: mislukt ({type(e).__name__}: {e})")
            continue
        uniq = {}
        for d in deals:
            if d["id"] not in uniq or (d["pct"] or 0) > (uniq[d["id"]]["pct"] or 0):
                uniq[d["id"]] = d
        deals = sorted(uniq.values(), key=lambda d: -(d["pct"] or 0))
        if len(deals) < 10:
            print(f"{name}: maar {len(deals)} aanbiedingen gevonden, bestand niet overschreven")
            continue
        out = {"store": name, "fetched": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "week": TODAY.isocalendar()[1],
               "validUntil": valid_until(deals), "count": len(deals), "deals": deals}
        path = os.path.join(ROOT, "data", f"deals-{slug}.json")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"{name}: {len(deals)} aanbiedingen, {sum(1 for d in deals if d['brand'])} met merk")
        ok += 1
    if not ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
