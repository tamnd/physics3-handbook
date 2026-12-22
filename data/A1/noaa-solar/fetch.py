"""Fetch the NOAA solar calculator and write the sample outputs that test the program skychart of A1.

Source: the NOAA Solar Calculator of the Global Monitoring Laboratory (https://gml.noaa.gov/grad/solcalc/), whose
formulas are those of Jean Meeus, Astronomical Algorithms, as the page calcdetails.html says. Fetched on 2026-12-21.

The calculator runs in the browser: its file main.js holds the formulas, between the function calcTimeJulianCent and
the comment "end calculation functions". The script downloads main.js into a cache outside the repository, checks
it, cuts out that part (pure arithmetic: no page, no network, no files) and runs it with node in a context that holds
only Math. For each place and date of the table below it calls calcSunriseSet for the sunrise and the sunset and
calcSolNoon for the solar noon, the same calls that the page makes, and writes the local times in minutes and as the
page shows them (HH:MM, rounded to the minute), with the equation of time and the declination of the Sun at the
solar noon. SHA256SUMS holds the checksums of main.js as read and of the extract. If NOAA changes main.js, the script
says so, and the extract is checked again.

Run: python fetch.py  (standard library, and node 18 or later on the PATH). The cache is
$XDG_CACHE_HOME/physics3/noaa-solar.
"""
import csv
import hashlib
import json
import os
import subprocess
import urllib.request

URL = "https://gml.noaa.gov/grad/solcalc/main.js"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "noaa-solar")
OUT = os.path.join(HERE, "extract", "sun-events.csv")

# Name, latitude (degrees, north +), longitude (degrees, east +), time zone (hours from UTC, standard time).
PLACES = [("Hanoi", 21.0285, 105.8542, 7), ("Sydney", -33.8688, 151.2093, 10), ("Helsinki", 60.1699, 24.9384, 2)]
# The equinoxes and solstices of 2027, to the day.
DATES = [(2027, 3, 20), (2027, 6, 21), (2027, 9, 23), (2027, 12, 22)]

RUNNER = r"""
const vm = require('vm');
const src = process.argv[1], jobs = JSON.parse(process.argv[2]);
const ctx = vm.createContext({Math: Math});
vm.runInContext(src, ctx);
ctx.jobs = jobs;
const out = vm.runInContext(`jobs.map(function (j) {
  var jd = getJD(j.y, j.m, j.d);
  var rise = calcSunriseSet(1, jd, j.lat, j.lon, j.tz), set = calcSunriseSet(0, jd, j.lat, j.lon, j.tz);
  var noon = calcSolNoon(jd, j.lon, j.tz);
  var t = calcTimeJulianCent(jd + noon / 1440.0 - j.tz / 24.0);
  return {jd: jd, rise: rise.timelocal, set: set.timelocal, noon: noon, rise_az: rise.azimuth, set_az: set.azimuth,
          rise_hm: timeString(rise.timelocal, 2), set_hm: timeString(set.timelocal, 2), noon_hm: timeString(noon, 2),
          eqtime: calcEquationOfTime(t), decl: calcSunDeclination(t)};
})`, ctx);
process.stdout.write(JSON.stringify(out));
"""


def fetch() -> str:
    path = os.path.join(RAW, "main.js")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8").read()


def formulas(js: str) -> str:
    """The calculation part of main.js, with timeString and zeroPad, which turn minutes into HH:MM."""
    start = js.index("function calcTimeJulianCent(jd)")
    end = js.index("/* end calculation functions */")
    calc = js[start:end]
    ts = js.index("function timeString(minutes, flag)")
    zp = js.index("function zeroPad(n, digits)")
    rest = js[ts:zp] + js[zp:js.index("\n}", zp) + 2]
    for word in ("document", "window", "XMLHttpRequest", "fetch(", "require", "import", "eval("):
        assert word not in calc + rest, f"the formulas use {word}: read main.js before running it"
    return calc + rest


def main():
    os.makedirs(RAW, exist_ok=True)
    js = fetch()
    js_sum = hashlib.sha256(js.encode()).hexdigest()
    jobs = [{"y": y, "m": m, "d": d, "lat": la, "lon": lo, "tz": tz} for _, la, lo, tz in PLACES for y, m, d in DATES]
    res = json.loads(subprocess.run(["node", "-e", RUNNER, formulas(js), json.dumps(jobs)], check=True,
                                    capture_output=True, text=True).stdout)
    rows = []
    for (name, la, lo, tz), group in zip(PLACES, [res[i:i + 4] for i in range(0, len(res), 4)]):
        for (y, m, d), r in zip(DATES, group):
            assert 0 < r["rise"] < r["noon"] < r["set"] < 1440, (name, y, m, d, r)
            rows.append((name, la, lo, tz, f"{y}-{m:02d}-{d:02d}", f"{r['jd']:.1f}",
                         f"{r['rise']:.3f}", f"{r['noon']:.3f}", f"{r['set']:.3f}",
                         r["rise_hm"], r["noon_hm"], r["set_hm"], f"{r['rise_az']:.2f}", f"{r['set_az']:.2f}",
                         f"{r['eqtime']:.3f}", f"{r['decl']:.4f}"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# NOAA Solar Calculator (gml.noaa.gov/grad/solcalc, main.js), run by data/A1/noaa-solar/fetch.py;"
                " local standard time, minutes after midnight\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["place", "lat_deg", "lon_deg", "tz_h", "date", "jd_0h", "sunrise_min", "noon_min", "sunset_min",
                    "sunrise", "noon", "sunset", "sunrise_az_deg", "sunset_az_deg", "eqtime_min", "decl_deg"])
        w.writerows(rows)
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    new = f"{js_sum}  main.js (NOAA, as read)\n{digest}  extract/sun-events.csv\n"
    if os.path.exists(sums):
        old = open(sums).read()
        print("main.js and the extract are as before" if old == new else
              f"a checksum changed:\nnow\n{new}before\n{old}check main.js and the extract")
    else:
        with open(sums, "w") as f:
            f.write(new)
    for r in rows:
        print(r[0], r[4], r[9], r[10], r[11])


if __name__ == "__main__":
    main()
