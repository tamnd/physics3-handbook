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

Chapter 3 (Planets and Kepler's laws) adds three extracts, from queries of the same API and ephemeris, fetched on
2026-12-22:

- extract/planets-2024-2027.csv: the geocentric astrometric right ascension and declination of J2000 (quantity 1),
  the distance from the Earth (quantity 20) and the elongation from the Sun with the flag L (the planet leads the
  Sun: morning sky) or T (it trails the Sun: evening sky) (quantity 23), at 12:00 UT, from 2024-07-01 to 2027-12-31:
  Mercury, Venus and Mars each day, Jupiter and Saturn each fifth day. The angles are rounded to 1e-5 degree and the
  distances to 1e-7 au.
- extract/events-2010-2035.csv: the oppositions, conjunctions and quadratures of Mars, Jupiter and Saturn, and the
  greatest elongations and the inferior and superior conjunctions of Mercury and Venus, from 2010 to 2035. The script
  finds them in daily tables, at 0:00 UT, of the geocentric ecliptic longitude of the date (quantity 31) of each
  planet and of the Sun, and of the elongation (quantity 23). An opposition, a conjunction or a quadrature is the
  instant when the difference of the longitudes passes 180, 0 or 90 degrees, by linear interpolation between two
  days. A greatest elongation is the top of the parabola through the three days around a largest daily elongation.
  The dates are in UT to 0.01 day.
- extract/earth-mars-2024-2025.csv: the heliocentric positions of the Earth (399) and Mars (499) in the ecliptic and
  mean equinox of J2000, in au, each second day from 2024-09-01 to 2025-05-31 (TDB), rounded to 1e-7 au.
- extract/jupiter-moons-2027.csv: the offsets of Io (501), Europa (502), Ganymede (503) and Callisto (504) from the
  centre of Jupiter seen from the centre of the Earth (quantity 6: X toward the east along the right ascension, Y
  toward the north, in arc seconds), every 3 hours from 2027-01-20 to 2027-03-05 (UT), around the opposition of
  Jupiter of 11 February 2027; and for Jupiter (599) at 0:00 UT each day the angular diameter (quantity 13, arc
  seconds) and the distance from the Earth (quantity 20, au). The offsets are rounded to 0.001 arc second.
- extract/jupiter-moons-1610.csv: the same offsets of the four moons and the angular diameter and the distance of
  Jupiter at 16:00 UT each day from 1610-01-07 to 1610-03-02, the nights of Galileo's drawings in Sidereus Nuncius,
  about an hour after sunset in Padua.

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
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    return open(path, encoding="utf-8").read()


def main():
    os.makedirs(RAW, exist_ok=True)
    geocentric_2027()
    planets_2024_2027()
    events_2010_2035()
    earth_mars()
    jupiter_moons()
    check_sums()


def geocentric_2027():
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
    print(f"geocentric-2027.csv: {len(rows)} rows")


def query(name: str, params: dict) -> str:
    """The text answer of Horizons for one query, from the cache when it is there."""
    path = os.path.join(RAW, f"{name}.txt")
    if not os.path.exists(path):
        q = {"format": "text", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "CSV_FORMAT": "'YES'"}
        q.update(params)
        url = API + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path, "w", encoding="utf-8") as f:
            f.write(r.read().decode())
    text = open(path, encoding="utf-8").read()
    assert "DE441" in text, f"{name}: the answer does not name the ephemeris DE441"
    return text


def table(text: str) -> list[list[str]]:
    """The rows between $$SOE and $$EOE, split at the commas."""
    body = text.split("$$SOE")[1].split("$$EOE")[0]
    return [[s.strip() for s in ln.split(",")] for ln in body.strip().splitlines() if ln.strip()]


PLANETS = [("Mercury", "199", "1d"), ("Venus", "299", "1d"), ("Mars", "499", "1d"), ("Jupiter", "599", "5d"),
           ("Saturn", "699", "5d")]
OUT_PLANETS = os.path.join(HERE, "extract", "planets-2024-2027.csv")
OUT_EVENTS = os.path.join(HERE, "extract", "events-2010-2035.csv")
OUT_VECTORS = os.path.join(HERE, "extract", "earth-mars-2024-2025.csv")
OUT_JUP27 = os.path.join(HERE, "extract", "jupiter-moons-2027.csv")
OUT_JUP1610 = os.path.join(HERE, "extract", "jupiter-moons-1610.csv")
MOONS = [("Io", "501"), ("Europa", "502"), ("Ganymede", "503"), ("Callisto", "504")]


def observer(name: str, code: str, start: str, stop: str, step: str, quantities: str) -> list[list[str]]:
    return table(query(name, {"COMMAND": f"'{code}'", "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'",
                              "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'", "STEP_SIZE": f"'{step}'",
                              "QUANTITIES": f"'{quantities}'", "ANG_FORMAT": "'DEG'", "EXTRA_PREC": "'YES'"}))


def planets_2024_2027():
    rows = []
    for name, code, step in PLANETS:
        for p in observer(f"{name.lower()}-2024-2027", code, "2024-07-01 12:00", "2027-12-31 12:00", step, "1,20,23"):
            # date, solar presence, lunar presence, RA, DEC, delta, deldot, S-O-T, /r
            date, ra, dec, delta, elong, flag = p[0], float(p[3]), float(p[4]), float(p[5]), float(p[7]), p[8]
            assert flag in ("/L", "/T", "/?"), (name, p)
            rows.append((name, date.split()[0], f"{ra:.5f}", f"{dec:.5f}", f"{delta:.7f}", f"{elong:.5f}",
                         flag[1]))
    assert len([r for r in rows if r[0] == "Venus"]) == 1279, "Venus: one row a day from 2024-07-01 to 2027-12-31"
    with open(OUT_PLANETS, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), geocentric at 12:00 UT, by data/A1/horizons-sky/fetch.py; degrees and au;\n"
                "# flag L: the planet leads the Sun (morning sky), T: it trails the Sun (evening sky)\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "date_ut", "ra_j2000", "dec_j2000", "delta_au", "elong_deg", "flag"])
        w.writerows(rows)
    print(f"planets-2024-2027.csv: {len(rows)} rows")


def _cross(t0, d0, t1, d1, level):
    """The instant when the difference d (degrees, unwrapped) passes the level between two days."""
    return t0 + (level - d0) / (d1 - d0) * (t1 - t0)


def events_2010_2035():
    def daily(name, code):
        out = []
        for p in observer(f"{name.lower()}-2010-2035", code, "2010-01-01", "2036-01-01", "1d", "20,23,31"):
            # date, solar presence, lunar presence, delta, deldot, S-O-T, /r, ObsEcLon, ObsEcLat
            jd_date = p[0]
            out.append((jd_date, float(p[3]), float(p[5]), float(p[7]), float(p[8])))
        return out

    sun = [(p[0], float(p[3])) for p in observer("sun-2010-2035", "10", "2010-01-01", "2036-01-01", "1d", "31")]
    t = list(range(len(sun)))   # the day count from 2010-01-01 0:00 UT
    dates = [d for d, _ in sun]
    jd0 = 2455197.5             # 2010-01-01 0:00 UT
    rows = []
    for name, code, _ in PLANETS:
        tab = daily(name, code)
        assert [d for d, *_ in tab] == dates, name
        diff = [((lon - s + 180) % 360) - 180 for (_, _, _, lon, _), (_, s) in zip(tab, sun)]   # -180 to 180
        elong = [e for _, _, e, _, _ in tab]
        delta = [d for _, d, _, _, _ in tab]
        inner = name in ("Mercury", "Venus")
        for i in range(len(t) - 1):
            a, b = diff[i], diff[i + 1]
            # passes 0: conjunction (inferior or superior for an inner planet)
            if abs(b - a) < 90 and a * b < 0 or a == 0:
                kind = ("inferior conjunction" if delta[i] < 1 else "superior conjunction") if inner else "conjunction"
                rows.append((name, kind, jd0 + _cross(t[i], a, t[i + 1], b, 0.0), delta[i], elong[i]))
            if not inner:
                # passes 180 (the difference falls from near -180, which is 180, to near 180): opposition
                if a < -90 and b > 90:
                    rows.append((name, "opposition", jd0 + _cross(t[i], a + 360, t[i + 1], b, 180.0), delta[i],
                                 elong[i]))
                for level, kind in ((90.0, "east quadrature"), (-90.0, "west quadrature")):
                    if (a - level) * (b - level) < 0 and abs(b - a) < 90:
                        rows.append((name, kind, jd0 + _cross(t[i], a, t[i + 1], b, level), delta[i], elong[i]))
        if inner:
            for i in range(1, len(t) - 1):
                if elong[i] > elong[i - 1] and elong[i] >= elong[i + 1]:
                    y0, y1, y2 = elong[i - 1], elong[i], elong[i + 1]
                    den = y0 - 2 * y1 + y2
                    x = 0.5 * (y0 - y2) / den if den else 0.0
                    top = y1 - 0.25 * (y0 - y2) * x
                    kind = "greatest east elongation" if diff[i] > 0 else "greatest west elongation"
                    rows.append((name, kind, jd0 + t[i] + x, delta[i], top))
    rows.sort(key=lambda r: (r[0], r[2]))
    with open(OUT_EVENTS, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), geocentric, found by data/A1/horizons-sky/fetch.py from daily tables;\n"
                "# jd_ut is the Julian date (UT) of the event; delta_au and elong_deg are of the day before\n"
                "# (the top of the parabola for a greatest elongation)\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "event", "jd_ut", "delta_au", "elong_deg"])
        for name, kind, jd, d, e in rows:
            w.writerow([name, kind, f"{jd:.2f}", f"{d:.6f}", f"{e:.4f}"])
    n_opp = sum(1 for r in rows if r[0] == "Mars" and r[1] == "opposition")
    assert n_opp == 13, n_opp   # 2010 January to 2035 September
    print(f"events-2010-2035.csv: {len(rows)} rows")


def earth_mars():
    rows = []
    for name, code in (("Earth", "399"), ("Mars", "499")):
        text = query(f"{name.lower()}-vectors-2024-2025",
                     {"COMMAND": f"'{code}'", "EPHEM_TYPE": "'VECTORS'", "CENTER": "'500@10'",
                      "START_TIME": "'2024-09-01'", "STOP_TIME": "'2025-05-31'", "STEP_SIZE": "'2d'",
                      "VEC_TABLE": "'1'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'", "OUT_UNITS": "'AU-D'",
                      "VEC_LABELS": "'NO'"})
        for p in table(text):
            jd, date = float(p[0]), p[1].replace("A.D. ", "").split()[0]
            x, y, z = (float(s) for s in p[2:5])
            rows.append((name, f"{jd:.1f}", date, f"{x:.7f}", f"{y:.7f}", f"{z:.7f}"))
    assert len(rows) == 2 * 137, len(rows)
    with open(OUT_VECTORS, "w", newline="") as f:
        f.write("# JPL Horizons (DE441), heliocentric, ecliptic and mean equinox of J2000, by "
                "data/A1/horizons-sky/fetch.py; au\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "jd_tdb", "date_tdb", "x_au", "y_au", "z_au"])
        w.writerows(rows)
    print(f"earth-mars-2024-2025.csv: {len(rows)} rows")


def _plain(code: str, name: str, start: str, stop: str, step: str, quantities: str) -> list[list[str]]:
    """An observer table from the centre of the Earth with the default units (arc seconds for the offsets)."""
    return table(query(name, {"COMMAND": f"'{code}'", "EPHEM_TYPE": "'OBSERVER'", "CENTER": "'500@399'",
                              "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'", "STEP_SIZE": f"'{step}'",
                              "QUANTITIES": f"'{quantities}'"}))


def _jupiter(tag: str, start: str, stop: str, step: str, jstart: str, jstop: str, out: str, n_moon: int):
    rows = []
    for name, code in MOONS:
        got = _plain(code, f"{name.lower()}-offsets-{tag}", start, stop, step, "6")
        assert len(got) == n_moon, (name, len(got))
        for p in got:
            # date, solar presence, lunar presence, X, Y, position angle
            rows.append((name, p[0], f"{float(p[3]):.3f}", f"{float(p[4]):.3f}", "", ""))
    for p in _plain("599", f"jupiter-disc-{tag}", jstart, jstop, "1d", "13,20"):
        # date, solar presence, lunar presence, angular diameter, delta, deldot
        rows.append(("Jupiter", p[0], "", "", f"{float(p[3]):.3f}", f"{float(p[4]):.7f}"))
    with open(out, "w", newline="") as f:
        f.write("# JPL Horizons (DE441 and the satellite ephemeris of Jupiter), geocentric, by "
                "data/A1/horizons-sky/fetch.py;\n# x_arcsec east and y_arcsec north of the centre of Jupiter; "
                "diam_arcsec and delta_au of Jupiter\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["body", "date_ut", "x_arcsec", "y_arcsec", "diam_arcsec", "delta_au"])
        w.writerows(rows)
    print(f"{os.path.basename(out)}: {len(rows)} rows")


def jupiter_moons():
    _jupiter("2027", "2027-01-20 00:00", "2027-03-05 00:00", "3h", "2027-01-20", "2027-03-05", OUT_JUP27, 353)
    _jupiter("1610", "1610-01-07 16:00", "1610-03-02 16:00", "1d", "1610-01-07 16:00", "1610-03-02 16:00",
             OUT_JUP1610, 55)


def check_sums():
    """Compare each extract with SHA256SUMS; add the line of an extract that is not there yet."""
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        for ln in open(sums):
            if ln.strip():
                digest, name = ln.split()
                old[name] = digest
    for path in (OUT, OUT_PLANETS, OUT_EVENTS, OUT_VECTORS, OUT_JUP27, OUT_JUP1610):
        name = os.path.relpath(path, HERE)
        digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
        if name in old:
            print(f"{name}: as before" if old[name] == digest else
                  f"{name} changed: SHA-256 {digest}, before {old[name]}; check the ephemeris of Horizons")
        else:
            old[name] = digest
    with open(sums, "w") as f:
        for name in sorted(old):
            f.write(f"{old[name]}  {name}\n")


if __name__ == "__main__":
    main()
