"""Fetch the daily water use of New York City and its population, year by year (F1 Chapter 1).

Source: NYC Open Data, "Water Consumption in the City of New York" (data set ia2d-e54m), published by the New York
City Department of Environmental Protection (DEP). Each row is one year: the population of the city (from the Census
and its estimates), the mean water use of the city in millions of US gallons per day, and the use per person in US
gallons per person per day. The use is the water that the supply system sends into the city: homes, businesses,
public use and the water lost from leaks, all together.

The script asks the Socrata API of the portal (https://data.cityofnewyork.us/resource/ia2d-e54m.csv), which needs no
key; the old export rows.csv is no longer served. It keeps the years 1979 to 2024, so that a new year on the portal
does not change the extract, and it asserts the row of 2024 (8,478,000 people, 1002.0 million gallons a day, 118.19
gallons per person a day). One US gallon is 3.785411784 L.

Run: python fetch.py           writes extract/water.csv and SHA256SUMS
     python fetch.py --check   checks extract/water.csv against SHA256SUMS and writes nothing
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import os
import sys
import urllib.request

URL = "https://data.cityofnewyork.us/resource/ia2d-e54m.csv?$limit=500&$order=year"
FIRST, LAST = 1979, 2024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "water.csv")
SUMS = os.path.join(HERE, "SHA256SUMS")


def write():
    with urllib.request.urlopen(URL, timeout=120) as r:
        text = r.read().decode("utf-8")
    rows = []
    for row in csv.DictReader(io.StringIO(text)):
        year = int(row["year"])
        if FIRST <= year <= LAST:
            rows.append((year, int(float(row["new_york_city_population"])),
                         float(row["nyc_consumption_million_gallons_per_day"]),
                         float(row["per_capita_gallons_per_person_per_day"])))
    rows.sort()
    assert [r[0] for r in rows] == list(range(FIRST, LAST + 1)), "a year is missing"
    assert rows[-1] == (2024, 8478000, 1002.0, 118.19), rows[-1]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# Water Consumption in the City of New York, NYC Open Data (ia2d-e54m), NYC DEP (data/F1/city-water).\n")
        fh.write("# use: million US gallons per day; per_person: US gallons per person per day; 1 US gallon = 3.785411784 L.\n")
        fh.write("year,population,use_mgd,per_person_gpd\n")
        for year, pop, use, per in rows:
            fh.write(f"{year},{pop},{use:.1f},{per:.2f}\n")
    with open(OUT, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    with open(SUMS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"{digest}  extract/water.csv\n")
    print(f"wrote {OUT} ({len(rows)} rows), SHA-256 {digest}")


def check():
    with open(SUMS, encoding="utf-8") as fh:
        want = fh.read().split()[0]
    with open(OUT, "rb") as fh:
        got = hashlib.sha256(fh.read()).hexdigest()
    if got != want:
        sys.exit(f"extract/water.csv has the SHA-256 {got}, not {want}")
    print("extract/water.csv agrees with SHA256SUMS")


if __name__ == "__main__":
    check() if "--check" in sys.argv[1:] else write()
