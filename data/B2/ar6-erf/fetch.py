"""Fetch the effective radiative forcings of 1750 to 2019 of the Sixth Assessment Report of the IPCC, Working Group I,
Chapter 7 (B2 Chapter 3, The greenhouse effect).

Source: the repository of the code and data of Chapter 7, IPCC-WG1/Chapter-7 on GitHub (Smith and others 2021,
doi:10.5281/zenodo.5211357, MIT licence), at the commit 2f948c862dbc158182ba47b863395ec1a4aa7998, the files
   data_output/AR6_ERF_1750-2019.csv       (best estimate)
   data_output/AR6_ERF_1750-2019_pc05.csv  (5th percentile)
   data_output/AR6_ERF_1750-2019_pc95.csv  (95th percentile)
fetched on 28 and 29 December 2026. Each row is a year from 1750 to 2019; each column is the effective radiative
forcing of one cause in W/m^2, counted from 1750: co2, ch4, n2o, other_wmghg, o3, h2o_stratospheric, contrails,
aerosol-radiation_interactions, aerosol-cloud_interactions, bc_on_snow, land_use, volcanic, solar, and the sums
nonco2_wmghg, aerosol, chapter2_other_anthro, total_anthropogenic, total_natural and total. The percentiles come from
the ensemble of the chapter, one cause at a time; the percentile of a sum is not the sum of the percentiles.

What the script writes (standard library only):
- extract/erf-best-1750-2019.csv: the best estimate, all 270 years and all columns, the values unchanged.
- extract/erf-2019-range.csv: cause, best_w_m2, pc05_w_m2, pc95_w_m2, one row for each column, for 2019 only.
SHA256SUMS holds the checksums of the extracts; if a new fetch gives another checksum, the file has changed, and the
script says so.

Run: python -I fetch.py [--raw DIR]. With --raw it reads the three files from DIR; otherwise it downloads them into
the cache $XDG_CACHE_HOME/physics3/ar6-erf once.
"""
import csv
import hashlib
import io
import os
import sys
import urllib.request

COMMIT = "2f948c862dbc158182ba47b863395ec1a4aa7998"
BASE = f"https://raw.githubusercontent.com/IPCC-WG1/Chapter-7/{COMMIT}/data_output/"
BEST, PC05, PC95 = "AR6_ERF_1750-2019.csv", "AR6_ERF_1750-2019_pc05.csv", "AR6_ERF_1750-2019_pc95.csv"
COLUMNS = ["year", "co2", "ch4", "n2o", "other_wmghg", "o3", "h2o_stratospheric", "contrails",
           "aerosol-radiation_interactions", "aerosol-cloud_interactions", "bc_on_snow", "land_use", "volcanic", "solar",
           "nonco2_wmghg", "aerosol", "chapter2_other_anthro", "total_anthropogenic", "total_natural", "total"]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ar6-erf")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}


def fetch(name: str, raw: str | None) -> str:
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(BASE + name, headers=UA), timeout=120) as r:
            data = r.read()
        os.makedirs(RAW, exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    with open(path, encoding="utf-8") as f:
        return f.read()


def table(text: str) -> list[list[str]]:
    rows = list(csv.reader(io.StringIO(text)))
    assert rows[0] == COLUMNS, rows[0]
    body = [r for r in rows[1:] if r]
    assert [int(r[0]) for r in body] == list(range(1750, 2020))
    assert all(len(r) == len(COLUMNS) for r in body)
    return body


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
    best, lo, hi = (table(fetch(n, raw)) for n in (BEST, PC05, PC95))
    last = {name: [t[-1][i] for t in (best, lo, hi)] for i, name in enumerate(COLUMNS) if i}
    for name, (b, l, h) in last.items():
        assert float(l) <= float(b) <= float(h), (name, b, l, h)
    co2 = float(last["co2"][0])
    assert 2.0 < co2 < 2.3, co2
    digests = {
        "extract/erf-best-1750-2019.csv": write("erf-best-1750-2019.csv",
            [",".join(COLUMNS)] + [",".join(r) for r in best]),
        "extract/erf-2019-range.csv": write("erf-2019-range.csv",
            ["cause,best_w_m2,pc05_w_m2,pc95_w_m2"] + [",".join([k] + v) for k, v in last.items()]),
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
    print(len(best), "years; 2019: co2", last["co2"], "total", last["total"])


if __name__ == "__main__":
    sys.exit(main())
