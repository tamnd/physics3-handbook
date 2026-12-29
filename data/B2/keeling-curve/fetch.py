"""Fetch the monthly and yearly means of carbon dioxide at Mauna Loa from NOAA GML, the Keeling curve, from March 1958
to December 2025 (B2 Chapter 3, The greenhouse effect).

Source: the Global Monitoring Laboratory (GML) of NOAA, the files of the trends page,
   https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.txt     (monthly means)
   https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt (yearly means)
both created on 16 December 2026 and fetched on 28 December 2026. Each value is the mole fraction of carbon dioxide in
dry air at the Mauna Loa Observatory, Hawaii, in micromol/mol (ppm). The data from March 1958 to April 1974 are from
C. David Keeling of the Scripps Institution of Oceanography; for them the file gives no number of days, standard
deviation or uncertainty, and writes negative numbers instead. NOAA fills a missing month of its own by
interpolation and marks it with a negative standard deviation. From December 2022 to 4 July 2023, after the eruption
of Mauna Loa, the measurements are from a site at the Maunakea Observatories, about 21 miles to the north.

The monthly mean is the mean of the daily means, corrected to the middle of the month with the mean seasonal cycle.
The de-seasonalized value is the monthly mean with the mean seasonal cycle taken away.

What the script writes (standard library only):
- extract/co2-monthly-1958-2025.csv: year, month, decimal_date, co2_umol_mol, deseason_umol_mol, ndays, sd_umol_mol,
  unc_umol_mol, the 814 months from March 1958 to December 2025, as in the file.
- extract/co2-annual-1959-2025.csv: year, co2_umol_mol, unc_umol_mol, the 67 complete years, as in the file.
NOAA may revise the last year and, rarely, earlier years. SHA256SUMS holds the checksums of the extracts; if a new
fetch gives another checksum, the file on the server has changed, and the script says so.

Run: python -I fetch.py [--raw DIR]. With --raw it reads the two files from DIR; otherwise it downloads them into the
cache $XDG_CACHE_HOME/physics3/keeling-curve once.
"""
import hashlib
import io
import os
import sys
import urllib.request

BASE = "https://gml.noaa.gov/webdata/ccgg/trends/co2/"
MONTHLY, ANNUAL = "co2_mm_mlo.txt", "co2_annmean_mlo.txt"
FIRST, LAST = (1958, 3), (2025, 12)
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "keeling-curve")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}


def fetch(name: str, raw: str | None) -> str:
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        with urllib.request.urlopen(urllib.request.Request(BASE + name, headers=UA), timeout=120) as r:
            text = r.read().decode("utf-8")
        os.makedirs(RAW, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(path, encoding="utf-8") as f:
        return f.read()


def table(text: str):
    for line in io.StringIO(text):
        if line.strip() and not line.startswith("#") and not line.split()[0].isalpha():
            yield line.split()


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
    text = fetch(MONTHLY, raw)
    assert "Monthly mean CO2" in text and "Maunakea" in text, "the monthly file has changed its header"
    months = [p for p in table(text) if FIRST <= (int(p[0]), int(p[1])) <= LAST]
    assert len(months) == 12 * (LAST[0] - FIRST[0]) + LAST[1] - FIRST[1] + 1, len(months)
    for p in months:
        assert 300.0 < float(p[3]) < 500.0 and 300.0 < float(p[4]) < 500.0, p
    years = [p for p in table(fetch(ANNUAL, raw)) if FIRST[0] < int(p[0]) <= LAST[0]]
    assert [int(p[0]) for p in years] == list(range(FIRST[0] + 1, LAST[0] + 1))
    digests = {
        "extract/co2-monthly-1958-2025.csv": write("co2-monthly-1958-2025.csv",
            ["year,month,decimal_date,co2_umol_mol,deseason_umol_mol,ndays,sd_umol_mol,unc_umol_mol"]
            + [",".join(p[:8]) for p in months]),
        "extract/co2-annual-1959-2025.csv": write("co2-annual-1959-2025.csv",
            ["year,co2_umol_mol,unc_umol_mol"] + [",".join(p[:3]) for p in years]),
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
    print(len(months), "months,", len(years), "years")


if __name__ == "__main__":
    sys.exit(main())
