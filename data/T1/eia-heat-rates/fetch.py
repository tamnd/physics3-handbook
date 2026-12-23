"""Fetch the heat rates of the power stations of the United States from the Electric Power Annual of the EIA.

Source: U.S. Energy Information Administration, Electric Power Annual 2025 (data for 2025, released on
2026-10-21), https://www.eia.gov/electricity/annual/. Two tables, fetched on 2026-12-23:

  Table 8.1  Average Operating Heat Rate for Selected Energy Sources, 2015 through 2025 (Btu per kilowatthour),
             https://www.eia.gov/electricity/annual/html/epa_08_01.html  ->  extract/operating.csv
  Table 8.2  Average Tested Heat Rates by Prime Mover and Energy Source, 2015 - 2025 (Btu per kilowatthour),
             https://www.eia.gov/electricity/annual/html/epa_08_02.html  ->  extract/tested.csv

A heat rate is the energy of the fuel, in British thermal units, that a station burns for each kilowatt hour that it
sends out. The efficiency is 3412.14 Btu (one kilowatt hour) divided by the heat rate. The extract keeps the numbers
as the tables print them, without the thousands separators. "W" (withheld by the EIA) and "--" (no such plant) are
kept as they are printed.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/eia-heat-rates. With
--check the script compares the extract with its checksums and does not go online.
"""
import csv
import hashlib
import html
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "eia-heat-rates")
BASE = "https://www.eia.gov/electricity/annual/html/"
FUELS = ["coal", "petroleum", "natural_gas", "nuclear"]
MOVERS = ["Steam Generator", "Gas Turbine", "Internal Combustion", "Combined Cycle"]


def fetch(name: str) -> list[str]:
    """The cells of the table, in order, as text."""
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        # No User-Agent header is set: the site serves the standard Python client.
        with urllib.request.urlopen(BASE + name, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    s = open(path, encoding="utf-8", errors="replace").read()
    s = re.sub(r"<script.*?</script>|<style.*?</style>", "", s, flags=re.S | re.I)
    cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", s, flags=re.S | re.I)
    return [re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", c))).strip() for c in cells]


def num(s: str) -> str:
    return s.replace(",", "")


def operating() -> list[list[str]]:
    c = fetch("epa_08_01.html")
    rows = []
    for i, x in enumerate(c):
        if re.fullmatch(r"20\d\d", x) and all(re.fullmatch(r"[\d,]+", y) for y in c[i + 1:i + 5]):
            rows.append([x] + [num(y) for y in c[i + 1:i + 5]])
    return rows


def tested() -> list[list[str]]:
    c = fetch("epa_08_02.html")
    rows, year = [], None
    for i, x in enumerate(c):
        if re.fullmatch(r"20\d\d", x):
            year = x
        elif x in MOVERS and year:
            rows.append([year, x] + [num(y) for y in c[i + 1:i + 5]])
    return rows


def write(name: str, header: list[str], rows: list[list[str]]) -> None:
    with open(os.path.join(HERE, "extract", name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def sha256(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def check() -> int:
    bad = 0
    for line in open(os.path.join(HERE, "SHA256SUMS")):
        h, name = line.split()
        if sha256(os.path.join(HERE, name)) != h:
            print("checksum differs:", name)
            bad += 1
    rows = list(csv.DictReader(open(os.path.join(HERE, "extract", "tested.csv"))))
    for r in rows:
        if r["year"] == "2025" and r["prime_mover"] == "Combined Cycle":
            print("2025, combined cycle on natural gas:", r["natural_gas"], "Btu/kWh, efficiency",
                  round(3412.14 / float(r["natural_gas"]), 3))
    if len(rows) != 44:
        print("tested.csv has", len(rows), "rows, not 44")
        bad += 1
    return bad


def main() -> int:
    if "--check" not in sys.argv:
        op, te = operating(), tested()
        assert len(op) == 11 and len(te) == 44, (len(op), len(te))
        write("operating.csv", ["year"] + FUELS, op)
        write("tested.csv", ["year", "prime_mover"] + FUELS, te)
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main())
