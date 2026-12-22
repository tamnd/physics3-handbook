"""Fetch the daily records of the sunspot groups from 1874 to 2026 (Royal Greenwich Observatory, then USAF/NOAA) and
write the area of the spots in latitude bins of 2 degrees for each Carrington rotation, for the butterfly diagram of
A1 Chapter 7.

Sources, fetched on 2026-12-22:
1. 1874 to 2016: NASA/Marshall Solar Physics, "Royal Observatory, Greenwich - USAF/NOAA Sunspot Data"
   (https://solarscience.msfc.nasa.gov/greenwch.shtml), compiled by D. H. Hathaway: the yearly files
   https://solarscience.msfc.nasa.gov/greenwch/gYYYY.txt for 1874 to 2016, their format (format.txt), the list of
   missing days (MissingDays.txt) and, for a check only, the butterfly data of Hathaway (bflydata.txt). The NASA
   copy ends on 2 October 2016. (Hathaway continues the files at http://solarcyclescience.com/activeregions.html, but
   that site gives no licence, so the script does not use it.)
2. From October 2016: the daily Solar Region Summaries (SRS) of the NOAA Space Weather Prediction Center and the US
   Air Force, the source of Hathaway's files since 1977, from the archive of NOAA NCEI,
   https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/YYYY/MM/YYYYMMDDSRS.txt
   (one file a day, from 1 January 2015 to 30 November 2026; 2015-2016 serve for a check of the joint).

The Greenwich/NASA files (fixed columns, format.txt): one line per sunspot group and day, with the date and time,
the whole spot area corrected for foreshortening in millionths of the solar hemisphere (columns 41-44) and the
latitude (columns 64-68). A line with all values 0 after the date marks a day without observations. In the NASA copy
the records from 1982 carry the time .500 of the day before the true one (Hathaway corrected this on his own site on
2017-06-05: the time is 0h UT of the next day); the script moves them by half a day, to 0h UT, as the SRS have them.
The SRS: part I lists, for 0h UT of the day of the file, each numbered region with spots, its location (as S20W09:
latitude, then distance from the central meridian) and its area in millionths of the hemisphere, corrected for
foreshortening. A day without a file is a day without observations; "None" in part I is a day without spots. Two files
(2019-08-04 and 2019-08-07) are empty and count as days without observations, and two locations with typing errors
are corrected (SRS_FIX below).

As Hathaway does for his butterfly diagram, the script multiplies the areas from 1977 on (USAF/NOAA) by 1.4, to put
them on the scale of the Greenwich areas.

Carrington rotation C starts at the Julian date (Meeus, Astronomical Algorithms, chapter 29)
    JD = 2398140.2270 + 27.2752316 C + 0.1454 sin M - 0.0085 sin 2M - 0.0141 cos 2M,  M = 281.96 + 26.882476 C deg.
Each observation goes to its UT date, and each date to the rotation that holds its noon (12h UT). For each rotation and
each latitude bin the extract gives the mean daily area: the sum of the areas of the groups in the bin over the days
of the rotation, divided by the number of days of the rotation with observations. The bins are 2 degrees wide in
absolute latitude, [0, 2), [2, 4), ..., in each hemisphere, named by their centres +-1, +-3, ..., +-59; a group at
latitude 0 gives half of its area to each of the bins +1 and -1. Only rotations wholly inside the data are kept, from
CR 276 (24 May 1874) to CR 2317 (ending in November 2026); the NASA files give the rotations to 2181, the SRS the
rotations from 2182.

The checks: the total area of each rotation agrees with the total of the 50 bins of bflydata.txt of Hathaway (made
in the same way, in bins of equal sin(latitude)) to about 1 per cent in half of the rotations with more than 500
millionths and to 6 per cent in 95 per cent of them (the days at the edges of a rotation may be assigned otherwise);
and over the rotations 2158 to 2181 (2015-2016), where both sources exist, the totals from the SRS agree with those
from the NASA files.

Run: python fetch.py  (standard library only; about 4400 small files on the first run). The cache is
$XDG_CACHE_HOME/physics3/sunspot-latitudes.
"""
import csv
import hashlib
import math
import os
import re
import socket
import time
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

MSFC = "https://solarscience.msfc.nasa.gov/greenwch/"
SRS = "https://www.ngdc.noaa.gov/stp/space-weather/swpc-products/daily_reports/solar_region_summaries/"
YEARS = range(1874, 2017)
SRS_FIRST, SRS_LAST = (2015, 1, 1), (2026, 11, 30)
C_FIRST, C_JOIN, C_LAST = 276, 2182, 2317      # rotations kept; the SRS are used from C_JOIN on
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sunspot-latitudes")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}
NOAA_FACTOR, NOAA_FROM = 1.4, 1977
CENTRES = list(range(-59, 60, 2))

# The servers have IPv6 addresses; where IPv6 does not work, urllib waits for its time-out on each file before it
# tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)
# Two typing errors in the SRS, with the latitude to use. Region 3774 is at S07W53 on 10 August 2024 and at S06W76
# on 12 August, so the S76W64 of 11 August is S06W64. Region 3855 has the location N15W0* on 19 October 2024; its
# latitude N15 is kept.
SRS_FIX = {(2024, 8, 11, "3774"): ("S76W64", -6), (2024, 10, 19, "3855"): ("N15W0*", 15)}



def get(url: str, name: str, missing_ok: bool = False) -> str | None:
    """The text at url, cached as name; None if missing_ok and the server answers 404 (remembered as name.404)."""
    path = os.path.join(RAW, name)
    if os.path.exists(path + ".404"):
        return None
    if not os.path.exists(path):
        for attempt in range(6):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                    data = r.read()
                break
            except urllib.error.HTTPError as e:
                if e.code == 404 and missing_ok:
                    open(path + ".404", "w").close()
                    return None
                if attempt == 5:
                    raise
            except OSError:
                if attempt == 5:
                    raise
            time.sleep(5 * (attempt + 1))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path + ".part", "wb") as f:
            f.write(data)
        os.replace(path + ".part", path)
    return open(path, encoding="latin-1").read()


def jd(y: int, m: int, d: float) -> float:
    """Julian date of a Gregorian date (Meeus, chapter 7)."""
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + 2 - a + a // 4 - 1524.5


def calendar(t: float) -> tuple[int, int, int, float]:
    """Year, month, day and decimal year of a Julian date (Meeus, chapter 7)."""
    z = int(t + 0.5)
    a = int((z - 1867216.25) / 36524.25)
    b = z + 1 + a - a // 4 + 1524
    c = int((b - 122.1) / 365.25)
    d = int(365.25 * c)
    e = int((b - d) / 30.6001)
    day = b - d - int(30.6001 * e)
    month = e - 1 if e < 14 else e - 13
    year = c - 4716 if month > 2 else c - 4715
    y0 = jd(year, 1, 1.0)
    return year, month, day, year + (t - y0) / (jd(year + 1, 1, 1.0) - y0)


def cr_start(c: int) -> float:
    m = math.radians(281.96 + 26.882476 * c)
    return 2398140.2270 + 27.2752316 * c + 0.1454 * math.sin(m) - 0.0085 * math.sin(2 * m) - 0.0141 * math.cos(2 * m)


def rotation(noon: int) -> int:
    c = int((noon - 2398140.227) / 27.2752316)
    while cr_start(c + 1) <= noon:
        c += 1
    while cr_start(c) > noon:
        c -= 1
    return c


def bins(lat: float) -> list[tuple[int, float]]:
    """The bins (centres) of a latitude and the share of the area in each."""
    if lat == 0:
        return [(1, 0.5), (-1, 0.5)]
    centre = 2 * int(abs(lat) // 2) + 1
    return [(centre if lat > 0 else -centre, 1.0)]


class Tally:
    """The areas of one source, summed by (rotation, bin), and the days with observations."""

    def __init__(self):
        self.area = defaultdict(float)
        self.observed = set()          # noons (integer JD) of the days with observations
        self.groups = 0

    def add(self, noon: int, lat: float, area: float):
        assert abs(lat) < 60 and 0 <= area < 20000, (noon, lat, area)
        self.observed.add(noon)
        self.groups += 1
        for centre, share in bins(lat):
            self.area[(rotation(noon), centre)] += area * share

    def rotation(self, c: int) -> tuple[int, dict]:
        noons = set(range(math.ceil(cr_start(c)), math.ceil(cr_start(c + 1))))
        n = len(noons & self.observed)
        return n, {k: self.area.get((c, k), 0.0) / n for k in CENTRES} if n else {}


def msfc() -> Tally:
    fmt = get(MSFC + "format.txt", "msfc/format.txt")
    assert "41-44   Corrected whole spot area" in fmt and "64-68   Latitude" in fmt
    listed = {tuple(int(x) for x in (l[0:4], l[4:6], l[6:8])) for l in
              get(MSFC + "MissingDays.txt", "msfc/MissingDays.txt").splitlines() if len(l) >= 8 and l[:4].isdigit()}
    assert len(listed) > 100
    tally, marked = Tally(), set()
    with ThreadPoolExecutor(4) as pool:
        texts = list(pool.map(lambda y: get(MSFC + f"g{y}.txt", f"msfc/g{y}.txt"), YEARS))
    for y, text in zip(YEARS, texts):
        day_noons = set()
        for line in text.splitlines():
            if not line.strip():
                continue
            assert int(line[0:4]) == y and len(line) >= 68, line
            mo, dd, frac = int(line[4:6]), int(line[6:8]), float(line[8:12])
            assert 1 <= mo <= 12 and 1 <= dd <= 31 and 0 <= frac < 1, line
            t = jd(y, mo, dd + frac) + (0.5 if y >= 1982 and frac == 0.5 else 0.0)
            noon = math.floor(t + 0.5)
            if all(x.strip("0.") == "" for x in line[12:].split()):
                marked.add((y, mo, dd))
                continue
            day_noons.add(noon)
            a = int(line[40:44]) * (NOAA_FACTOR if y >= NOAA_FROM else 1.0)
            tally.add(noon, float(line[63:68]), a)
        tally.observed |= day_noons
    assert len(listed - marked) <= 5, sorted(listed - marked)[:10]
    # every day from the first to the last record is observed, except the marked ones
    marked_noons = set()
    for y, mo, dd in marked:
        marked_noons.add(round(jd(y, mo, dd + 0.5)) + (1 if y >= 1982 else 0))
    lo, hi = min(tally.observed), max(tally.observed)
    tally.observed = set(range(round(jd(1874, 5, 1.5)), hi + 1)) - marked_noons
    return tally


def srs() -> Tally:
    t0, t1 = round(jd(*SRS_FIRST[:2], SRS_FIRST[2] + 0.5)), round(jd(*SRS_LAST[:2], SRS_LAST[2] + 0.5))
    dates = [calendar(n)[:3] for n in range(t0, t1 + 1)]

    def one(ymd):
        y, m, d = ymd
        return get(SRS + f"{y}/{m:02d}/{y}{m:02d}{d:02d}SRS.txt", f"srs/{y}/{y}{m:02d}{d:02d}SRS.txt", missing_ok=True)

    with ThreadPoolExecutor(4) as pool:
        texts = list(pool.map(one, dates))
    tally = Tally()
    fixed = 0
    loc = re.compile(r"^([NS])(\d\d)([EW])(\d\d)$")
    for (y, m, d), text in zip(dates, texts):
        if not text:  # missing (HTTP 404), or an empty file (2019-08-04 and 2019-08-07)
            continue
        lines = text.splitlines()
        i = next(k for k, l in enumerate(lines) if l.startswith("I.") and "Regions with Sunspots" in l)
        assert lines[i + 1].split()[:4] == ["Nmbr", "Location", "Lo", "Area"], (y, m, d, lines[i + 1])
        noon = round(jd(y, m, d + 0.5))
        tally.observed.add(noon)
        for l in lines[i + 2:]:
            f = l.split()
            if not f or f[0] == "None":
                continue
            if l.startswith("IA.") or not f[0].isdigit():
                break
            if (y, m, d, f[0]) in SRS_FIX:
                assert f[1] == SRS_FIX[y, m, d, f[0]][0] and f[3].isdigit(), (y, m, d, l)
                lat = SRS_FIX[y, m, d, f[0]][1]
                fixed += 1
            else:
                g = loc.match(f[1])
                assert g and f[3].isdigit(), (y, m, d, l)
                lat = int(g.group(2)) * (1 if g.group(1) == "N" else -1)
            tally.add(noon, lat, int(f[3]) * NOAA_FACTOR)
    assert fixed == len(SRS_FIX), fixed
    return tally


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    old, new = msfc(), srs()
    assert C_FIRST == rotation(round(jd(1874, 5, 1.5))) + 1 and C_JOIN == rotation(round(jd(2016, 10, 2.5)))
    assert C_LAST == rotation(round(jd(*SRS_LAST[:2], SRS_LAST[2] + 0.5))) - 1

    table, per_cr = [], []
    for c in range(C_FIRST, C_LAST + 1):
        n, a = (old if c < C_JOIN else new).rotation(c)
        assert n >= 10, (c, n)
        north = sum(v for k, v in a.items() if k > 0)
        south = sum(v for k, v in a.items() if k < 0)
        lat_n = sum(k * v for k, v in a.items() if k > 0) / north if north else None
        lat_s = sum(k * v for k, v in a.items() if k < 0) / south if south else None
        start = calendar(cr_start(c))
        mid = calendar((cr_start(c) + cr_start(c + 1)) / 2)[3]
        table.append([c, f"{mid:.3f}"] + [round(a[k]) or "" for k in CENTRES])
        per_cr.append((c, f"{start[0]}-{start[1]:02d}-{start[2]:02d}", f"{mid:.3f}", n, round(north + south),
                       round(north), "" if lat_n is None else f"{lat_n:.1f}",
                       round(south), "" if lat_s is None else f"{lat_s:.1f}", "NASA" if c < C_JOIN else "SRS"))

    head = "made by fetch.py on 2026-12-22 from NASA/MSFC (Hathaway; RGO and USAF/NOAA) to CR 2181 and NOAA SRS from CR 2182"
    with open(os.path.join(EXTRACT, "butterfly-cr.csv"), "w", newline="") as f:
        f.write("# Mean daily sunspot area (millionths of the hemisphere; USAF/NOAA from 1977 times 1.4) by Carrington "
                f"rotation and 2-degree latitude bin, empty = 0; {head}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cr", "mid_year"] + [f"{k:+d}" for k in CENTRES])
        w.writerows(table)
    with open(os.path.join(EXTRACT, "rotations.csv"), "w", newline="") as f:
        f.write(f"# Carrington rotations of butterfly-cr.csv; {head}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["cr", "start_date", "mid_year", "n_days", "area_uhem", "area_north_uhem", "mean_lat_north_deg",
                    "area_south_uhem", "mean_lat_south_deg", "source"])
        w.writerows(per_cr)

    # Check 1: against bflydata.txt of Hathaway (a line with the rotation, then 50 values).
    tokens = get(MSFC + "bflydata.txt", "msfc/bflydata.txt").replace(",", " ").split()
    bfly = {int(tokens[k]): sum(int(x) for x in tokens[k + 1:k + 51]) for k in range(0, len(tokens), 51)}
    diff = sorted(abs(r[4] - bfly[r[0]]) / bfly[r[0]] for r in per_cr if bfly.get(r[0], 0) > 500)
    big = len(diff)
    print(f"NASA: {old.groups} group-days; SRS: {new.groups} region-days, {len(new.observed)} days with a file")
    print(f"against bflydata.txt: {big} rotations with more than 500 uhem; relative difference: median "
          f"{diff[big // 2]:.4f}, 95th percentile {diff[int(0.95 * big)]:.4f}, largest {diff[-1]:.4f}")
    assert big > 1000 and diff[big // 2] < 0.02 and diff[int(0.95 * big)] < 0.06
    # Check 2: the joint, rotations 2158 to 2181 from both sources.
    tot_old = tot_new = 0.0
    for c in range(2158, C_JOIN):
        a_old, a_new = old.rotation(c)[1], new.rotation(c)[1]
        so, sn = sum(a_old.values()), sum(a_new.values())
        tot_old, tot_new = tot_old + so, tot_new + sn
        print(f"  CR {c}: NASA {so:7.0f}  SRS {sn:7.0f}")
    print(f"joint 2158-2181: SRS / NASA = {tot_new / tot_old:.4f}")
    assert abs(tot_new / tot_old - 1) < 0.03
    for r in sorted(per_cr, key=lambda r: -r[4])[:3]:
        print("large rotation:", r[:5])
    print(f"rotations {C_FIRST}-{C_LAST}; the last starts on {per_cr[-1][1]}")

    out = [os.path.join(EXTRACT, n) for n in ("butterfly-cr.csv", "rotations.csv")]
    sums = os.path.join(HERE, "SHA256SUMS")
    new_sums = "".join(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n"
                       for p in out)
    if os.path.exists(sums):
        old_sums = open(sums).read()
        print("the extract is as before" if old_sums == new_sums else
              f"a checksum changed:\nnow\n{new_sums}before\n{old_sums}")
    else:
        with open(sums, "w") as f:
            f.write(new_sums)


if __name__ == "__main__":
    main()
