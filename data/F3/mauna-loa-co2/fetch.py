"""Fetch the yearly and monthly means of carbon dioxide at Mauna Loa from NOAA GML: the extracts of F3 Chapters 10 and 14.

Source: the Global Monitoring Laboratory (GML) of NOAA, the file of the annual means of the trends page,
https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt. Each value is the mean over a year of the mole
fraction of carbon dioxide in dry air at the Mauna Loa Observatory, Hawaii, in micromol/mol (ppm). The data from
March 1958 to April 1974 are from C. David Keeling of the Scripps Institution of Oceanography. From December 2022 to
4 July 2023, after the eruption of Mauna Loa, the measurements are from a site at the Maunakea Observatories, about
21 miles to the north. The file gives a standard uncertainty for each yearly mean: the standard deviation of the
differences of the yearly means that NOAA and Scripps find independently (0.12 micromol/mol for each year).

The extract keeps the years 1959 to 2025, the complete years in the file of 16 December 2026, and writes
extract/co2-annual.csv with the columns year, co2_umol_mol and unc_umol_mol, as in the file. NOAA may revise the
last year and, rarely, earlier years.

The monthly file, https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt, gives for each month the mean of the
daily means, centred on the middle of the month, with the standard uncertainty of the monthly mean. The extract
keeps the 120 months of 2015 to 2024, none of them filled in by interpolation, and writes extract/co2-monthly.csv
with the columns year, month, decimal_date, co2_umol_mol and unc_umol_mol, as in the file (F3 Chapter 14 fits the
yearly cycle to them).

SHA256SUMS holds the checksums of the extracts. If a new fetch gives another checksum, the file on the server has
changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/mauna-loa-co2.
"""
import hashlib
import io
import os
import urllib.request

URL = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt"
URL_MONTHLY = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt"
FIRST, LAST = 1959, 2025
FIRST_M, LAST_M = 2015, 2024
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "mauna-loa-co2")
OUT = os.path.join(HERE, "extract", "co2-annual.csv")
OUT_MONTHLY = os.path.join(HERE, "extract", "co2-monthly.csv")


def fetch(url: str = URL) -> str:
    path = os.path.join(RAW, url.rsplit("/", 1)[1])
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "physics3-handbook data fetch"})
        with urllib.request.urlopen(req, timeout=120) as r:
            text = r.read().decode("utf-8")
        os.makedirs(RAW, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(path, encoding="utf-8") as f:
        return f.read()


def rows(text: str):
    assert "micromol/mol" in text, "the file no longer gives the unit"
    out = []
    for line in io.StringIO(text):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split()
        if parts[0] == "year":
            continue
        year, mean, unc = int(parts[0]), float(parts[1]), float(parts[2])
        if FIRST <= year <= LAST:
            assert 300.0 < mean < 500.0 and 0.0 < unc < 1.0, line
            out.append((year, parts[1], parts[2]))
    return out


def monthly_rows(text: str):
    assert "monthly" in text and "unc. of" in text, "the monthly file no longer has its columns"
    out = []
    for line in io.StringIO(text):
        if not line.strip() or line.startswith("#"):
            continue
        p = line.split()
        year, month = int(p[0]), int(p[1])
        if FIRST_M <= year <= LAST_M:
            mean, unc, sd = float(p[3]), float(p[7]), float(p[6])
            assert 300.0 < mean < 500.0 and 0.0 < unc < 2.0 and sd > 0.0, line    # no filled-in month
            out.append((year, month, p[2], p[3], p[7]))
    return out


def write(path: str, lines: list[str]) -> str:
    text = "\n".join(lines) + "\n"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main():
    data = rows(fetch())
    years = [r[0] for r in data]
    assert years == list(range(FIRST, LAST + 1)), (years[0], years[-1], len(years))
    digests = {"extract/co2-annual.csv": write(OUT, ["year,co2_umol_mol,unc_umol_mol"]
                                               + [f"{y},{m},{u}" for y, m, u in data])}
    months = monthly_rows(fetch(URL_MONTHLY))
    assert [(y, m) for y, m, *_ in months] == [(y, m) for y in range(FIRST_M, LAST_M + 1) for m in range(1, 13)]
    digests["extract/co2-monthly.csv"] = write(OUT_MONTHLY, ["year,month,decimal_date,co2_umol_mol,unc_umol_mol"]
                                               + [f"{y},{m},{d},{c},{u}" for y, m, d, c, u in months])
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        for line in open(sums, encoding="utf-8"):
            if line.strip():
                h, name = line.split()
                old[name] = h
    for name, digest in digests.items():
        if name in old and old[name] != digest:
            print(f"the extract {name} changed: the file on the server is not the one of SHA256SUMS")
    if any(name not in old for name in digests):
        old.update({k: v for k, v in digests.items() if k not in old})
        with open(sums, "w", encoding="utf-8") as f:
            f.write("".join(f"{old[k]}  {k}\n" for k in sorted(old)))
    print(digests["extract/co2-annual.csv"], "extract/co2-annual.csv", len(data), "years")
    print(digests["extract/co2-monthly.csv"], "extract/co2-monthly.csv", len(months), "months")


if __name__ == "__main__":
    main()
