"""Fetch the reports of Globe at Night for 2025 and write the extract of the lab of A1 chapter 4 (part D).

Source: Globe at Night, a program of NSF NOIRLab (https://globeatnight.org/maps-data/), the file of the reports of
2025, GaN2025.csv. Fetched on 2026-12-22. Globe at Night makes its data available under the Creative Commons
Attribution 4.0 International License (LICENSE.md quotes the terms).

Each report is one person under the sky on one night: the place, the date and time, the faintest of the magnitude
charts (0 to 7) that matches the sky in a chosen constellation, the cover of cloud and, for some, a reading of a Sky
Quality Meter in magnitudes per square arcsecond. The extract keeps, for each report, the number of the report, the
latitude and longitude rounded to 0.1 degree (about 11 km, so that a report does not point to a home), the local and
the UT date, the chart (limiting magnitude), the reading of the meter, the cloud cover, the constellation and the
country. It leaves out the elevation, the times of day, the serial number of the meter and the two free-text
comments. A chart of 0 means that the sky showed fewer stars than the chart of magnitude 1, often under cloud.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/globe-at-night.
"""
import csv
import hashlib
import io
import os
import urllib.request

URL = "https://globeatnight.org/documents/1190/GaN2025.csv"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "globe-at-night")
OUT = os.path.join(HERE, "extract", "gan2025.csv")
HEADER = ["ID", "ObsType", "Latitude", "Longitude", "Elevation(m)", "LocalDate", "LocalTime", "UTDate", "UTTime",
          "LimitingMag", "SQMReading", "SQMSerial", "CloudCover", "Constellation", "SkyComment", "LocationComment",
          "Country"]
CLOUDS = {"clear", "1/4 of sky", "1/2 of sky", "over 1/2 of sky"}


def fetch() -> list[dict]:
    path = os.path.join(RAW, "GaN2025.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    text = open(path, encoding="utf-8", errors="replace").read()
    reader = csv.DictReader(io.StringIO(text))
    assert reader.fieldnames == HEADER, reader.fieldnames
    rows = list(reader)
    assert len(rows) == 13402, len(rows)
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for r in fetch():
        lat, lon = float(r["Latitude"]), float(r["Longitude"])
        assert -90 <= lat <= 90 and -180 <= lon <= 180, r["ID"]
        assert r["LimitingMag"] in set("01234567") and r["CloudCover"] in CLOUDS, r["ID"]
        sqm = f"{float(r['SQMReading']):.2f}" if r["SQMReading"].strip() else ""
        out.append([r["ID"], f"{lat:.1f}", f"{lon:.1f}", r["LocalDate"], r["UTDate"], r["LimitingMag"], sqm,
                    r["CloudCover"], r["Constellation"], r["Country"]])
    out.sort(key=lambda t: int(t[0]))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        f.write("# Globe at Night 2025 (NSF NOIRLab, CC BY 4.0), by data/A1/globe-at-night/fetch.py; latitude and "
                "longitude rounded to 0.1 degree, no comments\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "lat", "lon", "local_date", "ut_date", "limiting_mag", "sqm", "cloud", "constellation",
                    "country"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the file of Globe at Night")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/gan2025.csv\n")
    print(f"{len(out)} reports, {sum(t[7] == 'clear' and t[5] != '0' for t in out)} clear with a chart of 1 to 7")


if __name__ == "__main__":
    main()
