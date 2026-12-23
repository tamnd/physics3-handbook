"""Fetch the Sun and the Moon from the centre of the Earth from JPL Horizons, for A1 Chapter 2.

Source: JPL Horizons, the API of the Solar System Dynamics group of the Jet Propulsion Laboratory
(https://ssd.jpl.nasa.gov/api/horizons.api), with the planetary ephemeris DE441 [Park et al. 2021]. Fetched on
2026-12-21.

The query, for the Sun (10) and the Moon (301): the centre of the Earth (500@399), observer tables in UT with the
apparent right ascension and declination of the date (quantity 2) and the distance (quantity 20). For the Moon also
the lit fraction of the disk (quantity 10), the elongation from the Sun (quantity 23, Sun-observer-target) and the
phase angle (quantity 24, Sun-target-observer). Four runs:

- year: every 6 hours from 2026-01-01 0:00 to 2028-01-01 0:00, for the phases, the months, the distance and the
  angular size of the Moon, and the eclipse seasons;
- le2025: every 2 minutes from 2025-09-07 15:00 to 21:30, the total eclipse of the Moon of 7 September 2025;
- se2026: every minute from 2026-08-12 15:30 to 19:30, the total eclipse of the Sun of 12 August 2026;
- se2027: every minute from 2027-08-02 7:30 to 12:30, the total eclipse of the Sun of 2 August 2027.

The answer of Horizons has a header with the date of the request, so it changes from one fetch to the next. The script
keeps the answers in a cache outside the repository, keeps the numbers as Horizons prints them with EXTRA_PREC and
writes extract/moon-sun.csv. SHA256SUMS holds the checksum of the extract.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/horizons-moon.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

API = "https://ssd.jpl.nasa.gov/api/horizons.api"
RUNS = [("year", "2026-01-01 00:00", "2028-01-01 00:00", "6h"),
        ("le2025", "2025-09-07 15:00", "2025-09-07 21:30", "2m"),
        ("se2026", "2026-08-12 15:30", "2026-08-12 19:30", "1m"),
        ("se2027", "2027-08-02 07:30", "2027-08-02 12:30", "1m")]
BODIES = [("sun", "10", "2,20"), ("moon", "301", "2,10,20,23,24")]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "horizons-moon")
OUT = os.path.join(HERE, "extract", "moon-sun.csv")


def fetch(run: str, body: str, code: str, quantities: str, start: str, stop: str, step: str) -> str:
    path = os.path.join(RAW, f"{run}-{body}.txt")
    if not os.path.exists(path):
        query = {"format": "text", "COMMAND": f"'{code}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'",
                 "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'", "START_TIME": f"'{start}'",
                 "STOP_TIME": f"'{stop}'", "STEP_SIZE": f"'{step}'", "TIME_TYPE": "'UT'",
                 "QUANTITIES": f"'{quantities}'", "ANG_FORMAT": "'DEG'", "EXTRA_PREC": "'YES'",
                 "CAL_FORMAT": "'BOTH'", "CSV_FORMAT": "'YES'"}
        url = API + "?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def table(text: str) -> list[dict]:
    """The rows of an answer of Horizons in CSV form, keyed by the names of the header line."""
    assert "DE441" in text, "the answer does not name the ephemeris DE441"
    head, body = text.split("$$SOE")
    header = [h.strip() for h in head.strip().splitlines()[-2].split(",")]
    rows = []
    for ln in body.split("$$EOE")[0].strip().splitlines():
        if ln.strip():
            rows.append(dict(zip(header, [s.strip() for s in ln.split(",")])))
    return rows


def main():
    os.makedirs(RAW, exist_ok=True)
    out = []
    for run, start, stop, step in RUNS:
        sun = table(fetch(run, "sun", "10", "2,20", start, stop, step))
        moon = table(fetch(run, "moon", "301", "2,10,20,23,24", start, stop, step))
        assert len(sun) == len(moon) and sun, (run, len(sun), len(moon))
        for s, m in zip(sun, moon):
            assert s["Date_________JDUT"] == m["Date_________JDUT"], run
            out.append([run, s["Date_________JDUT"], s["Date__(UT)__HR:MN"], s["R.A.__(a-app)"], s["DEC___(a-app)"],
                        s["delta"], m["R.A.__(a-app)"], m["DEC___(a-app)"], m["delta"], m["Illu%"], m["S-O-T"], m["S-T-O"]])
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), geocentric, apparent, UT, by data/A1/horizons-moon/fetch.py; degrees, au, "
                "percent\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["run", "jd_ut", "date_ut", "sun_ra", "sun_dec", "sun_dist", "moon_ra", "moon_dec", "moon_dist",
                    "moon_lit", "moon_elong", "moon_phase"])
        w.writerows(out)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read().split()[0]
        print("the extract is as before" if old == digest else
              f"the extract changed: SHA-256 {digest}, before {old}; check the ephemeris of Horizons")
    else:
        with open(sums, "w") as f:
            f.write(f"{digest}  extract/moon-sun.csv\n")
    print(f"{len(out)} rows")


if __name__ == "__main__":
    main()
