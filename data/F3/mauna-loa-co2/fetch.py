"""Fetch the yearly means of carbon dioxide at Mauna Loa from NOAA GML and write the extract of F3 Chapter 10.

Source: the Global Monitoring Laboratory (GML) of NOAA, the file of the annual means of the trends page,
https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt. Each value is the mean over a year of the mole
fraction of carbon dioxide in dry air at the Mauna Loa Observatory, Hawaii, in micromol/mol (ppm). The data from
March 1958 to April 1974 are from C. David Keeling of the Scripps Institution of Oceanography. From December 2022 to
4 July 2023, after the eruption of Mauna Loa, the measurements are from a site at the Maunakea Observatories, about
21 miles to the north. The file gives a standard uncertainty for each yearly mean: the standard deviation of the
differences of the yearly means that NOAA and Scripps find independently (0.12 micromol/mol for each year).

The extract keeps the years 1959 to 2025, the complete years in the file of 16 December 2026, and writes
extract/co2-annual.csv with the columns year, co2_umol_mol and unc_umol_mol, as in the file. NOAA may revise the
last year and, rarely, earlier years. SHA256SUMS holds the checksum of the extract. If a new fetch gives another
checksum, the file on the server has changed, and the script says so.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/mauna-loa-co2.
"""
import hashlib
import io
import os
import urllib.request

URL = "https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt"
FIRST, LAST = 1959, 2025
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "mauna-loa-co2")
OUT = os.path.join(HERE, "extract", "co2-annual.csv")


def fetch() -> str:
    path = os.path.join(RAW, "co2_annmean_mlo.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "physics3-handbook data fetch"})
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


def main():
    data = rows(fetch())
    years = [r[0] for r in data]
    assert years == list(range(FIRST, LAST + 1)), (years[0], years[-1], len(years))
    lines = ["year,co2_umol_mol,unc_umol_mol"] + [f"{y},{m},{u}" for y, m, u in data]
    text = "\n".join(lines) + "\n"
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums, encoding="utf-8").read().split()[0]
        if old != digest:
            print("the extract changed: the file on the server is not the one of SHA256SUMS")
    else:
        with open(sums, "w", encoding="utf-8") as f:
            f.write(f"{digest}  extract/co2-annual.csv\n")
    print(digest, "extract/co2-annual.csv", len(data), "years")


if __name__ == "__main__":
    main()
