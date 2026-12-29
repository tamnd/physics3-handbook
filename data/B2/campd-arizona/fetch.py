"""Fetch the hourly fuel and output of two power plants in Arizona in 2025 from the Clean Air Markets Program Data
(CAMPD) of the US Environmental Protection Agency, with the hourly air temperature at Phoenix Sky Harbor airport from
the routine weather reports (METAR) of the airport, as kept by the Iowa Environmental Mesonet (B2 Chapter 4, Heat
engines and power plants).

Sources:
   https://api.epa.gov/easey/bulk-files/emissions/hourly/state/emissions-hourly-2025-az.csv?api_key=DEMO_KEY
the bulk file of hourly emissions of Arizona for 2025 of CAMPD, fetched on 29 December 2026 (184 MB). Each row is one
unit in one hour, with the date and hour in local standard time, the operating time as a share of the hour, the gross
load in MW and the heat input of the fuel in mmBtu (millions of British thermal units, on the higher heating value).
   https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=PHX&data=tmpc&year1=2025&month1=1&day1=1&
   year2=2026&month2=1&day2=2&tz=Etc/UTC&format=onlycomma&latlon=no&missing=M&trace=T&direct=no&report_type=3
the routine reports of the ASOS station PHX, Phoenix Sky Harbor International Airport, from the ASOS archive of the
Iowa Environmental Mesonet (IEM) of Iowa State University, fetched on 29 December 2026 (0.3 MB). Each row gives the
station, the time in UTC and the air temperature in degrees Celsius, M when it is missing. The Global Hourly file of
NOAA NCEI for the same station (72278023183) stops on 26 August 2025, so it cannot serve for the whole year.

The units:
- Springerville Generating Station, unit 1 (facility 8223), a coal unit of about 400 MW in eastern Arizona.
- APS West Phoenix Power Plant, unit CC5B (facility 117), one gas turbine of a combined-cycle block in Phoenix, about
  10 km west of the airport. CAMPD does not say how the load of a block is split between its units; an efficiency
  near 0.46 on the higher heating value, far above that of a gas turbine alone, suggests that the gross load of CC5B
  includes a share of the steam turbine.

What the script writes (standard library only):
- extract/springerville-1-2025.csv and extract/west-phoenix-cc5b-2025.csv: time, gross_load_MW, heat_input_GJ, and
  for West Phoenix air_temp_C. Only the hours in which the unit ran for the whole hour and reported a load and a heat
  input above zero. The time is the start of the hour in local standard time (Arizona keeps UTC-7 all year). The heat
  input is turned into GJ with 1 mmBtu = 1.055056 GJ and rounded to 0.1 GJ. The air temperature is the mean of the
  routine reports inside the hour (one, at 51 minutes past), rounded to 0.1 degree, and empty when there is none.
  The hours are kept as CAMPD gives them, with any hours of start-up at low load. The extract keeps only the weeks of
  WEEKS: 30 July to 12 August 2025 for Springerville 1, and 21 to 27 January and 6 to 12 June 2025 for West Phoenix
  CC5B.
CAMPD may revise a year. SHA256SUMS holds the checksums of the extracts; if a new fetch gives another checksum, a file
on the server has changed, and the script says so.

Run: python -I fetch.py [--raw DIR]. With --raw it reads the two files (named emissions-hourly-2025-az.csv and
phx-metar-2025.csv) from DIR; otherwise it downloads them into the
cache $XDG_CACHE_HOME/physics3/campd-arizona once.
"""
import csv
import datetime as dt
import hashlib
import io
import os
import sys
import urllib.request

CAMPD_URL = "https://api.epa.gov/easey/bulk-files/emissions/hourly/state/emissions-hourly-2025-az.csv?api_key=DEMO_KEY"
METAR_URL = ("https://mesonet.agron.iastate.edu/cgi-bin/request/asos.py?station=PHX&data=tmpc&year1=2025&month1=1"
             "&day1=1&year2=2026&month2=1&day2=2&tz=Etc/UTC&format=onlycomma&latlon=no&missing=M&trace=T&direct=no"
             "&report_type=3")
CAMPD, METAR = "emissions-hourly-2025-az.csv", "phx-metar-2025.csv"
UNITS = {("8223", "1"): "springerville-1-2025.csv", ("117", "CC5B"): "west-phoenix-cc5b-2025.csv"}
# The weeks kept, as [first day, day after the last) in local standard time: two weeks of summer for the coal unit,
# and a week of winter and a week of summer for the combined cycle, so that its air spans 3 to 45 degrees Celsius.
WEEKS = {
    "springerville-1-2025.csv": [(dt.datetime(2025, 7, 30), dt.datetime(2025, 8, 13))],
    "west-phoenix-cc5b-2025.csv": [(dt.datetime(2025, 1, 21), dt.datetime(2025, 1, 28)),
                                   (dt.datetime(2025, 6, 6), dt.datetime(2025, 6, 13))],
}
GJ_PER_MMBTU = 1.055056
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "campd-arizona")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}


def fetch(name: str, url: str, raw: str | None) -> str:
    path = os.path.join(raw or RAW, name)
    if raw is None and not os.path.exists(path):
        os.makedirs(RAW, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r, open(path, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
    return path


def temperatures(path: str) -> dict[dt.datetime, float]:
    """The mean of the routine reports in each hour of local standard time (UTC-7)."""
    sums: dict[dt.datetime, list[float]] = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["station"] != "PHX" or r["tmpc"] in ("M", ""):
                continue
            local = dt.datetime.fromisoformat(r["valid"]) - dt.timedelta(hours=7)
            if local.year == 2025:
                sums.setdefault(local.replace(minute=0, second=0), []).append(float(r["tmpc"]))
    return {h: sum(v) / len(v) for h, v in sums.items()}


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
    temp = temperatures(fetch(METAR, METAR_URL, raw))
    assert len(temp) > 8600 and -5 < min(temp.values()) and max(temp.values()) < 50, len(temp)
    rows: dict[str, list[str]] = {name: [] for name in UNITS.values()}
    with open(fetch(CAMPD, CAMPD_URL, raw), newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            name = UNITS.get((r["Facility ID"], r["Unit ID"]))
            if name is None or not r["Gross Load (MW)"] or not r["Heat Input (mmBtu)"]:
                continue
            if float(r["Operating Time"] or 0) < 1:
                continue
            load, heat = float(r["Gross Load (MW)"]), float(r["Heat Input (mmBtu)"])
            if load <= 0 or heat <= 0:
                continue
            hour = dt.datetime.fromisoformat(r["Date"]) + dt.timedelta(hours=int(r["Hour"]))
            if not any(a <= hour < b for a, b in WEEKS[name]):
                continue
            line = f"{hour:%Y-%m-%dT%H:00},{load:g},{heat * GJ_PER_MMBTU:.1f}"
            if name.startswith("west-phoenix"):
                line += f",{temp[hour]:.1f}" if hour in temp else ","
            rows[name].append(line)
    digests = {}
    for name, lines in rows.items():
        lines.sort()
        assert len(lines) > 300, (name, len(lines))
        eff = sorted(float(p[1]) * 3.6 / float(p[2]) for p in (line.split(",") for line in lines))
        assert 0.28 < eff[len(eff) // 2] < 0.55 and eff[-1] < 0.65, (name, eff[len(eff) // 2], eff[-3:])
        head = "time,gross_load_MW,heat_input_GJ" + (",air_temp_C" if name.startswith("west-phoenix") else "")
        digests["extract/" + name] = write(name, [head] + lines)
        print(name, len(lines), "hours")
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        for line in open(sums, encoding="utf-8"):
            if line.strip():
                h, name = line.split()
                old[name] = h
    for name, digest in digests.items():
        print(f"{name}: {'OK' if old.get(name) == digest else 'differs from SHA256SUMS'}")


if __name__ == "__main__":
    sys.exit(main())
