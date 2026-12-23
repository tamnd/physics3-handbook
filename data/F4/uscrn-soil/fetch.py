"""Fetch one year of hourly soil temperature at five depths from the U.S. Climate Reference Network (USCRN).

Source: NOAA National Centers for Environmental Information (NCEI), U.S. Climate Reference Network, hourly product
hourly02, https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/, file 2024/CRNH0203-2024-NE_Lincoln_11_SW.txt,
the station Lincoln 11 SW, Nebraska (WBAN 94996, 40.70 N, 96.85 W), for the year 2024 in UTC. The fields are described
in the readme.txt and HEADERS.txt of that folder. The data are a work of the United States Government and are in the
public domain. Fetched on 2026-12-23.

The extract keeps the hours at which all five soil temperatures are present: the UTC date and time of the end of the
hour, and the mean soil temperature in degC at 5, 10, 20, 50 and 100 cm below the surface, as the file gives them.
Each value is the mean of the co-located sensors of the station (Note K of the readme).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/uscrn-soil.
"""
import csv
import hashlib
import os
import urllib.request

URL = "https://www.ncei.noaa.gov/pub/data/uscrn/products/hourly02/2024/CRNH0203-2024-NE_Lincoln_11_SW.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "uscrn-soil")
OUT = os.path.join(HERE, "extract", "lincoln-2024-soil.csv")
RAW_SHA = "5adef0cd30b0a41d6b339245413c8abec3508e5006538c991b67f26a865c413a"


def fetch() -> bytes:
    path = os.path.join(RAW, os.path.basename(URL))
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != RAW_SHA:
        print(f"the raw file changed: SHA-256 {got}, before {RAW_SHA}; NCEI may have reprocessed it")
    return data


def rows(text: str) -> list[list[str]]:
    out = []
    for line in text.splitlines():
        f = line.split()
        assert len(f) == 38 and f[0] == "94996", line[:40]
        temps = f[33:38]
        if any(float(x) <= -99 for x in temps):
            continue
        out.append([f[1], f[2]] + temps)
    return out


def main():
    os.makedirs(RAW, exist_ok=True)
    table = rows(fetch().decode("ascii"))
    assert table[0][:2] == ["20240101", "0100"] and table[-1][:2] == ["20250101", "0000"], (table[0], table[-1])
    assert len(table) == 8778, len(table)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Hourly soil temperature at Lincoln 11 SW, Nebraska (USCRN WBAN 94996), 2024, NOAA NCEI, public domain,"
                " by data/F4/uscrn-soil/fetch.py; UTC end of the hour; degC at 5, 10, 20, 50, 100 cm\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["utc_date", "utc_time", "t5", "t10", "t20", "t50", "t100"])
        w.writerows(table)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the source")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/lincoln-2024-soil.csv\n")
    print(f"{len(table)} hours from {table[0][0]} {table[0][1]} to {table[-1][0]} {table[-1][1]} UTC")


if __name__ == "__main__":
    main()
