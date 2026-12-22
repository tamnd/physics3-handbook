"""Fetch the employment of musical instrument repairers and tuners and the population of large metro areas (F1 Chapter 1).

Employment: U.S. Bureau of Labor Statistics, Occupational Employment and Wage Statistics (OEWS), May 2025 estimates,
the occupation 49-9063 "Musical Instrument Repairers and Tuners" (all industries). The script asks the public BLS API,
version 1 (https://api.bls.gov/publicAPI/v1/timeseries/data/), which needs no key and allows about 25 queries a day; it
makes one query. An OEWS series id is OEU + the area type (N for the nation, M for a metro area) + the area code (7
digits) + the industry (000000, all) + the occupation (499063) + the data type (01 the employment, 02 the relative
standard error of the employment in percent). The BLS web pages refuse scripts, so the API is the only way in.

OEWS counts the employees of firms, not the self-employed, and the occupation also holds the repairers of guitars,
violins, wind instruments and so on, not only the piano tuners. BLS rounds the employment to the nearest 10. Four of
the 15 largest metro areas (Houston, Miami, Phoenix, San Francisco) have no published value for this occupation.

Population: U.S. Census Bureau, Population Estimates Program, Vintage 2024, "Annual Resident Population Estimates for
Metropolitan and Micropolitan Statistical Areas" (cbsa-est2024-alldata.csv), the estimate for 1 July 2024. The file
is 0.7 MB; the script keeps it in a cache outside the repository and checks its SHA-256. The population of the nation,
340,110,988 on 1 July 2024, is from the national and state estimates of the same
vintage (NST-EST2024-ALLDATA.csv), typed here.

The extract lists the area code, the name, the population on 1 July 2024, the employment of May 2025 and its relative
standard error. The script asserts the employment of the nation (5380) and of Chicago (150).

Run: python fetch.py           queries BLS, writes extract/tuners.csv and SHA256SUMS
     python fetch.py --check   checks extract/tuners.csv against SHA256SUMS and writes nothing
The script needs only the Python standard library. The cache is $XDG_CACHE_HOME/physics3/bls-oews-tuners.
"""
import csv
import hashlib
import io
import json
import os
import sys
import urllib.request

API = "https://api.bls.gov/publicAPI/v1/timeseries/data/"
CENSUS = "https://www2.census.gov/programs-surveys/popest/datasets/2020-2024/metro/totals/cbsa-est2024-alldata.csv"
CENSUS_SHA256 = "8bb9e59c3193ce1fc4f1bd08308fe435b2840d0a80a521f51db99b4185d28ea0"
US_POPULATION_2024 = 340110988
YEAR = "2025"
# The 11 metro areas with a published value, largest first, with the short names of the book.
METROS = [
    ("35620", "New York"), ("31080", "Los Angeles"), ("16980", "Chicago"), ("19100", "Dallas"),
    ("47900", "Washington"), ("37980", "Philadelphia"), ("12060", "Atlanta"), ("14460", "Boston"),
    ("40140", "Riverside"), ("19820", "Detroit"), ("42660", "Seattle"),
]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "bls-oews-tuners")
OUT = os.path.join(HERE, "extract", "tuners.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")


def series(area_type: str, area: str, datatype: str) -> str:
    return f"OEU{area_type}{area:0>7}000000499063{datatype}"


def census() -> dict:
    path = os.path.join(RAW, "cbsa-est2024-alldata.csv")
    if not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(CENSUS, timeout=120) as r:
            data = r.read()
        with open(path, "wb") as fh:
            fh.write(data)
    with open(path, "rb") as fh:
        raw = fh.read()
    got = hashlib.sha256(raw).hexdigest()
    if got != CENSUS_SHA256:
        sys.exit(f"the Census file has the SHA-256 {got}, not {CENSUS_SHA256}: the source has changed")
    pop = {}
    for row in csv.DictReader(io.StringIO(raw.decode("latin-1"))):
        if row["LSAD"] == "Metropolitan Statistical Area":
            pop[row["CBSA"]] = (row["NAME"], int(row["POPESTIMATE2024"]))
    return pop


def bls() -> dict:
    ids = [series("N", "0", "01"), series("N", "0", "02")]
    for code, _ in METROS:
        ids += [series("M", code, "01"), series("M", code, "02")]
    body = json.dumps({"seriesid": ids, "startyear": YEAR, "endyear": YEAR}).encode()
    req = urllib.request.Request(API, data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        reply = json.load(r)
    if reply.get("status") != "REQUEST_SUCCEEDED":
        sys.exit(f"BLS answered {reply.get('status')}: {reply.get('message')}")
    values = {}
    for s in reply["Results"]["series"]:
        for point in s["data"]:
            if point["year"] == YEAR and point["period"] == "A01":
                values[s["seriesID"]] = point["value"]
    missing = [i for i in ids if i not in values]
    if missing:
        sys.exit(f"BLS gave no value for {missing}")
    return values


def write():
    pop = census()
    val = bls()
    rows = [("0000000", "United States", "United States", US_POPULATION_2024,
             int(val[series("N", "0", "01")]), float(val[series("N", "0", "02")]))]
    for code, short in METROS:
        name, p = pop[code]
        rows.append((code, short, name, p, int(val[series("M", code, "01")]), float(val[series("M", code, "02")])))
    assert rows[0][4] == 5380, rows[0]
    assert rows[3][1] == "Chicago" and rows[3][4] == 150 and rows[3][3] == 9408576, rows[3]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Musical instrument repairers and tuners (SOC 49-9063), OEWS May 2025, U.S. Bureau of Labor Statistics,\n")
        fh.write("# and the population on 1 July 2024, U.S. Census Bureau, Vintage 2024 (data/F1/bls-oews-tuners).\n")
        fh.write("# employment: employees only, rounded to 10; rse: the relative standard error of the employment, in percent.\n")
        fh.write("area,short_name,name,population_2024,employment_2025,rse_percent\n")
        for code, short, name, p, n, rse in rows:
            fh.write(f'{code},{short},"{name}",{p},{n},{rse:.1f}\n')
    with open(OUT, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(SUMS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{digest}  extract/tuners.csv\n")
    print(f"wrote {OUT} ({len(rows)} rows), SHA-256 {digest}")


def check():
    with open(SUMS, encoding="utf-8") as fh:
        want = fh.read().split()[0]
    with open(OUT, "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    if got != want:
        sys.exit(f"extract/tuners.csv has the SHA-256 {got}, not {want}")
    with open(OUT, encoding="utf-8") as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
    assert len(rows) == 12 and rows[0]["employment_2025"] == "5380" and rows[3]["employment_2025"] == "150"
    print("extract/tuners.csv agrees with SHA256SUMS")


if __name__ == "__main__":
    check() if "--check" in sys.argv[1:] else write()
