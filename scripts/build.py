"""Build sanitation by country and year since 2000 from the World Bank's World Development Indicators,
which republish the estimates of the WHO/UNICEF Joint Monitoring Programme (JMP) under CC BY 4.0.

Writes data/sanitation.csv (whole population, with number of people) and data/sanitation-urban-rural.csv.
Standard library only. Run: python3 scripts/build.py
Add --archive to also save the raw API answers, gzipped, in archive/.
"""
import csv
import datetime
import gzip
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.worldbank.org/v2"
MEASURES = {"open_defecation_percent": "SH.STA.ODFC", "at_least_basic_percent": "SH.STA.BASS",
            "safely_managed_percent": "SH.STA.SMSS"}
AREAS = {"Total": ".ZS", "Urban": ".UR.ZS", "Rural": ".RU.ZS"}
# The World Bank has some 80 overlapping country groups. Keep the world, its seven regions and four income groups.
GROUPS = {"WLD": "World", "EAS": "Region", "ECS": "Region", "LCN": "Region", "MEA": "Region", "NAC": "Region",
          "SAS": "Region", "SSF": "Region", "HIC": "Income group", "UMC": "Income group", "LMC": "Income group",
          "LIC": "Income group"}
TYPES = ["World", "Region", "Income group", "Country"]
FIRST_YEAR = 2000


def fetch(path, name):
    url = f"{API}/{path}"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "DataHub (datahub.io)"})
            raw = urllib.request.urlopen(req, timeout=180).read()
            meta, rows = json.loads(raw)
            break
        except (OSError, ValueError):
            if attempt == 3:
                raise
            time.sleep(10 * (attempt + 1))
    assert meta["pages"] == 1 and len(rows) == meta["total"], (url, meta)
    if "--archive" in sys.argv:
        (ROOT / "archive" / f"{name}.json.gz").write_bytes(gzip.compress(raw, 9, mtime=0))
    return rows


def main():
    places, iso3 = {}, {}
    for c in fetch("country?format=json&per_page=1000", "countries"):
        iso3[c["iso2Code"]] = c["id"]
        if c["region"]["value"] != "Aggregates":
            places[c["id"]] = {"code": c["id"], "name": c["name"].strip(), "type": "Country",
                               "region": c["region"]["value"].strip(), "income_group": c["incomeLevel"]["value"]}
        elif c["id"] in GROUPS:
            places[c["id"]] = {"code": c["id"], "name": c["name"].strip(), "type": GROUPS[c["id"]],
                               "region": "", "income_group": ""}
    assert set(GROUPS) <= set(places), set(GROUPS) - set(places)

    def series(indicator):
        # The answer leaves the three-letter code blank for income groups, so match on the two-letter one.
        rows = fetch(f"country/all/indicator/{indicator}?format=json&per_page=30000"
                     f"&date={FIRST_YEAR}:{datetime.date.today().year}", indicator)
        out = {}
        for r in rows:
            assert r["indicator"]["id"] == indicator, r
            code = iso3[r["country"]["id"]]
            if r["value"] is not None and code in places:
                assert (code, r["date"]) not in out, r
                out[code, r["date"]] = r["value"]
        return out

    population = series("SP.POP.TOTL")
    values = {(m, a): series(stem + suffix) for m, stem in MEASURES.items() for a, suffix in AREAS.items()}
    for v in values.values():
        assert v and all(0 <= x <= 100 for x in v.values())
        assert min(y for _, y in v) == str(FIRST_YEAR)

    def order(key):
        p = places[key[0]]
        return TYPES.index(p["type"]), p["name"], key[1]

    total, split = [], []
    for area in AREAS:
        got = {m: values[m, area] for m in MEASURES}
        for key in sorted(set().union(*got.values()), key=order):
            v = {m: got[m].get(key) for m in MEASURES}
            outside, basic, safe = v.values()
            assert basic is None or safe is None or safe <= basic + 0.01, (key, area, v)
            assert basic is None or outside is None or basic + outside <= 100.01, (key, area, v)
            shares = {m: "" if x is None else round(x, 2) for m, x in v.items()}
            p = places[key[0]]
            if area == "Total":
                pop = population[key]
                people = "" if outside is None else int(round(outside / 100 * pop, -2))
                total.append({**p, "year": key[1], **shares, "population": int(pop), "open_defecation_people": people})
            else:
                split.append({"code": p["code"], "name": p["name"], "type": p["type"], "area": area,
                              "year": key[1], **shares})

    countries = {r["code"] for r in total if r["type"] == "Country"}
    assert len(countries) >= 200 and len(total) > 5300 and len(split) > 9000, (len(countries), len(total), len(split))
    assert {"IND", "WLD", "NGA", "NER"} <= {r["code"] for r in total}
    for name, rows, key in [("sanitation", total, ("code", "year")),
                            ("sanitation-urban-rural", split, ("code", "area", "year"))]:
        assert len({tuple(r[k] for k in key) for r in rows}) == len(rows), name
        with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    print(f"{len(countries)} countries, {len(total)} + {len(split)} rows, to {max(r['year'] for r in total)}")


if __name__ == "__main__":
    main()
