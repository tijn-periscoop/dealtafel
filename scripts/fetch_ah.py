#!/usr/bin/env python3
"""Haalt de Albert Heijn-bonus van deze week op en schrijft data/deals-ah.json.

Gebruikt de (onofficiële) API van de AH-app. Alleen standaardbibliotheek,
dus geen pip install nodig.

    python3 scripts/fetch_ah.py            # schrijft data/deals-ah.json
    python3 scripts/fetch_ah.py --dump     # bewaart ook de ruwe API-antwoorden in data/raw/

Bij een fout of 0 aanbiedingen stopt het script met exitcode 1 en laat het
bestaande deals-ah.json ongemoeid.
"""
import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brands import guess_brand  # noqa: E402

API = "https://api.ah.nl"
HEADERS = {
    "User-Agent": "Appie/8.22.3 Model/phone Android/14",
    "x-application": "AHWEBSHOP",
    "Accept": "application/json",
    "Content-Type": "application/json",
}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "deals-ah.json")
DUMP = "--dump" in sys.argv

# Alleen producten die je gewoon in de winkel kunt kopen. De webshop-bonus
# ("x% volume voordeel", "pakketkorting", voordeelpakketten, AH Voordeelshop)
# bestaat alleen online en wordt overgeslagen.
ONLINE_ONLY = re.compile(r"volume\s*voordeel|pakketkorting|alleen\s+online|online\s*(?:only|bonus|aanbieding)|webshop|bezorg", re.I)
ONLINE_CATS = {"ah voordeelshop"}


def in_store(p, group=None):
    g = group or {}
    for obj in (p, g):
        for k in ("isOnlineOnly", "onlineOnly", "webshopOnly", "isWebshopOnly"):
            if obj.get(k) is True:
                return False
        pt = str(obj.get("promotionType") or obj.get("segmentType") or "").upper()
        if pt == "ONLINE":
            return False
    return True


def request(path, token=None, body=None, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    headers = dict(HEADERS)
    if token:
        headers["Authorization"] = "Bearer " + token
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def dump(name, obj):
    if DUMP:
        os.makedirs(os.path.join(ROOT, "data", "raw"), exist_ok=True)
        with open(os.path.join(ROOT, "data", "raw", name + ".json"), "w", encoding="utf-8") as f:
            json.dump(obj, f, ensure_ascii=False, indent=1)


def num(v):
    if isinstance(v, (int, float)):
        return float(v)
    if isinstance(v, str):
        m = re.search(r"\d+(?:[.,]\d+)?", v)
        if m:
            return float(m.group().replace(",", "."))
    if isinstance(v, dict):
        for k in ("amount", "now", "value", "price"):
            if k in v:
                return num(v[k])
    return None


def unit_price(mechanism, before):
    """Rekent een bonusmechanisme om naar een prijs per stuk."""
    if not mechanism or not before:
        return None
    t = mechanism.lower().replace(",", ".")
    if m := re.search(r"(\d+)\s*voor\s*(?:€\s*)?(\d+(?:\.\d+)?)", t):          # 2 voor 2.49
        return float(m.group(2)) / int(m.group(1))
    if m := re.search(r"(\d+)\s*\+\s*(\d+)\s*gratis", t):                       # 1+1 gratis, 2+1 gratis
        a, b = int(m.group(1)), int(m.group(2))
        return before * a / (a + b)
    if "2e halve prijs" in t or "tweede halve prijs" in t:
        return before * 0.75
    if m := re.search(r"(\d+)\s*%\s*korting", t):                               # 25% korting
        return before * (1 - int(m.group(1)) / 100)
    if m := re.search(r"(\d+)\s*euro\s*korting|(\d+(?:\.\d+)?)\s*korting", t):
        return max(0.0, before - float(m.group(1) or m.group(2)))
    if m := re.search(r"voor\s*(?:€\s*)?(\d+(?:\.\d+)?)", t):                   # voor 1.49
        return float(m.group(1))
    return None


def normalise(p, group=None):
    title = p.get("title") or p.get("name") or (group or {}).get("segmentDescription")
    if not title:
        return None
    before = num(p.get("priceBeforeBonus")) or num((group or {}).get("priceBeforeBonus"))
    mech = p.get("bonusMechanism") or (group or {}).get("discountDescription") or (group or {}).get("bonusMechanism") or ""
    if not mech and p.get("discountLabels"):
        mech = (p["discountLabels"][0] or {}).get("defaultDescription", "")
    now = num(p.get("currentPrice")) or num((group or {}).get("examplePrice"))
    if now is None or (before and now >= before):
        now = unit_price(mech, before) or now
    if not before or not now or now >= before:
        return None
    if not in_store(p, group) or ONLINE_ONLY.search(mech or ""):
        return None
    images = p.get("images") or (group or {}).get("images") or []
    img = images[0].get("url") if images and isinstance(images[0], dict) else None
    return {
        "id": str(p.get("webshopId") or p.get("id") or (group or {}).get("id") or title),
        "title": title.strip(),
        "brand": (p.get("brand") or (group or {}).get("brand") or guess_brand(title, "ah") or "").strip(),
        "unit": (p.get("salesUnitSize") or p.get("unitSize") or "").strip(),
        "category": p.get("mainCategory") or p.get("category") or (group or {}).get("category") or "Overig",
        "price": round(now, 2),
        "was": round(before, 2),
        "pct": round((1 - now / before) * 100),
        "mechanism": mech.strip(),
        "until": p.get("bonusEndDate") or (group or {}).get("bonusEndDate"),
        "image": img,
    }


def walk(obj, found, group=None):
    """Zoekt in elk antwoord naar producten, ook als AH de structuur iets verandert."""
    if isinstance(obj, dict):
        if "bonusGroup" in obj and isinstance(obj["bonusGroup"], dict):
            g = obj["bonusGroup"]
            prods = g.get("products") or g.get("exampleProducts") or []
            if prods:
                for p in prods:
                    walk(p, found, g)
            elif (n := normalise(g, g)):
                found.append(n)
            return
        if ("title" in obj or "name" in obj) and ("priceBeforeBonus" in obj or "bonusMechanism" in obj or "currentPrice" in obj):
            if (n := normalise(obj, group)):
                found.append(n)
            return
        for v in obj.values():
            walk(v, found, group)
    elif isinstance(obj, list):
        for v in obj:
            walk(v, found, group)


def valid_until(deals, today):
    """Meest voorkomende einddatum binnen 3 weken (sommige producten hebben 2999-12-31)."""
    limit = (today + dt.timedelta(days=21)).isoformat()
    dates = [(d["until"] or "")[:10] for d in deals]
    dates = [x for x in dates if today.isoformat() <= x <= limit]
    return max(set(dates), key=dates.count) if dates else None


def main():
    today = dt.date.today()
    token = request("/mobile-auth/v1/auth/token/anonymous", body={"clientId": "appie"})["access_token"]
    found = []
    try:
        meta = request("/mobile-services/bonuspage/v1/metadata", token)
        dump("metadata", meta)
    except Exception as e:
        print("Metadata niet beschikbaar:", e)
    for ptype in ("NATIONAL",):  # ONLINE = alleen webshop, bewust overgeslagen
        try:
            res = request("/mobile-services/bonuspage/v2/section", token,
                          params={"application": "AHWEBSHOP", "promotionType": ptype, "date": today.isoformat()})
            dump("section-" + ptype.lower(), res)
            walk(res, found)
        except Exception as e:
            print(f"Bonussectie {ptype} mislukt:", e)
    if not found:  # reserve: productzoeker met bonusfilter
        for page in range(0, 10):
            try:
                res = request("/mobile-services/product/search/v2", token,
                              params={"sortOn": "RELEVANCE", "page": page, "size": 200, "bonus": "true"})
            except Exception as e:
                print("Productzoeker mislukt:", e)
                break
            dump(f"search-{page}", res)
            before = len(found)
            walk(res.get("products", res), found)
            if len(found) == before or page + 1 >= (res.get("page") or {}).get("totalPages", 1):
                break

    unique = {}
    for d in found:
        if d["id"] not in unique or d["pct"] > unique[d["id"]]["pct"]:
            unique[d["id"]] = d
    deals = sorted((d for d in unique.values() if (d["category"] or "").lower() not in ONLINE_CATS),
                   key=lambda d: -d["pct"])
    if not deals:
        print("Geen aanbiedingen gevonden; bestaand bestand blijft staan.")
        sys.exit(1)

    sunday = today + dt.timedelta(days=(6 - today.weekday()))
    out = {
        "store": "Albert Heijn",
        "fetched": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "week": today.isocalendar()[1],
        "validUntil": valid_until(deals, today) or sunday.isoformat(),
        "count": len(deals),
        "scope": "winkel",
        "deals": deals,
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{len(deals)} aanbiedingen opgeslagen in {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
