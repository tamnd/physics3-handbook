"""Fetch geocentric positions of the Sun, the Moon and five planets from JPL Horizons, to test the program skychart.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api), with the planetary ephemeris DE441 [Park et al. 2021]. Fetched on
2026-12-21.

The query, for each body: the centre of the Earth (500@399), observer tables with the astrometric right ascension and
declination of J2000 (quantity 1) and the apparent ones of the date (quantity 2), in degrees, at five instants of
2027 given in UT: 1 January 13:00 (20:00 in Hanoi), 20 March 0:00, 21 June 12:00, 23 September 18:00 and
22 December 6:00. Chapter 3 adds more bodies and dates to this data set.

The answer of Horizons has a header with the date of the request, so it changes from one fetch to the next. The script
keeps the answers in a cache outside the repository, keeps the numbers as Horizons prints them with EXTRA_PREC
(1e-9 degree) and writes extract/geocentric-2027.csv. SHA256SUMS holds the checksum of the extract.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-sky.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
BODIES = [("Sun", "10"), ("Moon", "301"), ("Mercury", "199"), ("Venus", "299"), ("Mars", "499"), ("Jupiter", "599"),
          ("Saturn", "699")]
# 2027-01-01 13:00, 03-20 0:00, 06-21 12:00, 09-23 18:00, 12-22 6:00 UT, as Julian dates.
TIMES = ["2461407.041666667", "2461484.5", "2461578.0", "2461672.25", "2461761.75"]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-sky")
OUT = os.path.join(HERE, "extract", "geocentric-2027.csv")


def fetch(name: str, code: str) -> str:
    path = os.path.join(RAW, f"{name.lower()}-2027.txt")
    if not os.path.exists(path):
        query = {"format": "text", "COMMAND": f"'{code}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'",
                 "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'", "TLIST": " ".join(TIMES), "TLIST_TYPE": "'JD'",
                 "TIME_TYPE": "'UT'", "QUANTITIES": "'1,2'", "ANG_FORMAT": "'DEG'", "EXTRA_PREC": "'YES'",
                 "CSV_FORMAT": "'YES'"}
        url = API + "?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "physics3-handbook data"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def main():
    os.makedirs(RAW, exist_ok=True)
    rows = []
    for name, code in BODIES:
        text = fetch(name, code)
        assert "DE441" in text, f"{name}: the answer does not name the ephemeris DE441"
        body = text.split("$$SOE")[1].split("$$EOE")[0]
        lines = [ln for ln in body.strip().splitlines() if ln.strip()]
        assert len(lines) == len(TIMES), (name, len(lines))
        for jd, ln in zip(TIMES, lines):
            p = [s.strip() for s in ln.split(",")]
            # date, solar presence, lunar presence, RA, DEC (J2000), APP RA, APP DEC (of date)
            nums = [s for s in p[3:] if s]
            ra, dec, ara, adec = nums[:4]
            rows.append((name, jd, p[0], ra, dec, ara, adec))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), geocentric, by data/A1/horizons-sky/fetch.py; degrees\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "jd_ut", "date_ut", "ra_j2000", "dec_j2000", "ra_app", "dec_app"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the ephemeris of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/geocentric-2027.csv\n")
    print(f"{len(rows)} rows")


if __name__ == "__main__":
    main()
