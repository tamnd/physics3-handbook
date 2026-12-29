"""Fetch the yearly mean temperature of the surface of the globe from GISTEMP v4 of NASA GISS, 1880 to 2025, and its
95 percent range, 1880 to 2020 (B2 Chapter 3, The greenhouse effect).

Source: the GISS Surface Temperature Analysis version 4 (GISTEMP Team 2026, https://data.giss.nasa.gov/gistemp/),
   https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv
the table of the land and ocean, with the update of 28 December 2026, fetched on 29 December 2026. Each value is the
difference of the mean surface temperature from the mean of 1951 to 1980, in kelvin; the
column J-D is the mean of January to December. The file writes *** for a mean it cannot give yet.
The range: the file of the uncertainty page (Lenssen and others 2024),
   https://data.giss.nasa.gov/gistemp/uncertainty/v2.0/GISTEMP_annual_CI95.csv
fetched on 29 December 2026, the 95 percent uncertainty of each yearly global mean (column Total_CI95), from the
ensemble of 200 members. The page https://data.giss.nasa.gov/gistemp/uncertainty/ asks for a userid and password, and writes
them on the page itself; the script reads them from there.

What the script writes (standard library only):
- extract/gistemp-annual-1880-2025.csv: year, anomaly_k, the J-D column for the 146 years 1880 to 2025, the values
  unchanged (the file writes -.17 for -0.17; the extract writes it as in the file).
- extract/gistemp-ci95-1880-2020.csv: year, ci95_k, the 141 years 1880 to 2020, as in the file.
GISS updates the analysis each month, and late reports change earlier months a little. SHA256SUMS holds the checksums
of the extracts of the update of 28 December 2026; a later fetch will most likely differ, and the script says so.

Run: python -I fetch.py [--raw DIR]. With --raw it reads GLB.Ts+dSST.csv and GISTEMP_annual_CI95.csv from DIR;
otherwise it downloads them into the cache $XDG_CACHE_HOME/physics3/gistemp once.
"""
import base64
import csv
import hashlib
import io
import os
import re
import sys
import urllib.request

TABLE_URL = "https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv"
CI_URL = "https://data.giss.nasa.gov/gistemp/uncertainty/v2.0/GISTEMP_annual_CI95.csv"
PAGE_URL = "https://data.giss.nasa.gov/gistemp/uncertainty/"
FIRST, LAST, LAST_CI = 1880, 2025, 2020
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "gistemp")
UA = "Mozilla/5.0 (data check)"


def get(url: str, auth: tuple[str, str] | None = None) -> bytes:
    headers = {"User-Agent": UA}
    if auth:
        headers["Authorization"] = "Basic " + base64.b64encode(f"{auth[0]}:{auth[1]}".encode()).decode()
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120) as r:
        return r.read()


def login() -> tuple[str, str]:
    page = get(PAGE_URL).decode("utf-8", "replace")
    m = re.search(r'userid\s+"([^"]+)"\s+and\s+password\s+"([^"]+)"', re.sub(r"<[^>]+>", " ", page))
    assert m, "the uncertainty page no longer gives the login"
    return m.group(1), m.group(2)


def fetch(url: str, raw: str | None, need_login: bool = False) -> str:
    name = url.rsplit("/", 1)[1]
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        data = get(url, login() if need_login else None)
        os.makedirs(RAW, exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(name: str, lines: list[str]) -> str:
    text = "\n".join(lines) + "\n"
    path = os.path.join(HERE, "extract", name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main() -> None:
    args = sys.argv[1:]
    raw = args[args.index("--raw") + 1] if "--raw" in args else None
    text = fetch(TABLE_URL, raw)
    assert text.startswith("Land-Ocean: Global Means"), "the table has changed its header"
    rows = list(csv.reader(io.StringIO(text)))
    head = rows[1]
    assert head[0] == "Year" and head[13] == "J-D", head
    years = [(r[0], r[13]) for r in rows[2:] if r and FIRST <= int(r[0]) <= LAST]
    assert [int(y) for y, _ in years] == list(range(FIRST, LAST + 1))
    for y, v in years:
        assert -1.0 < float(v) < 2.0, (y, v)
    ci = list(csv.reader(io.StringIO(fetch(CI_URL, raw, need_login=True))))
    assert ci[0] == ["Year", "Total_CI95"], ci[0]
    ci = [r for r in ci[1:] if r]
    assert [int(r[0]) for r in ci] == list(range(FIRST, LAST_CI + 1))
    for y, v in ci:
        assert 0.0 < float(v) < 0.3, (y, v)
    digests = {
        "extract/gistemp-annual-1880-2025.csv": write("gistemp-annual-1880-2025.csv",
            ["year,anomaly_k"] + [f"{y},{v}" for y, v in years]),
        "extract/gistemp-ci95-1880-2020.csv": write("gistemp-ci95-1880-2020.csv",
            ["year,ci95_k"] + [f"{y},{v}" for y, v in ci]),
    }
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        for line in open(sums, encoding="utf-8"):
            if line.strip():
                h, name = line.split()
                old[name] = h
    for name, digest in digests.items():
        print(f"{name}: {'OK' if old.get(name) == digest else 'differs from SHA256SUMS'}")
    print(len(years), "years,", len(ci), "ranges")


if __name__ == "__main__":
    sys.exit(main())
