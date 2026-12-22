"""Fetch two daily composites of the total solar irradiance (TSI) measured from space, 1978 to 2026, for A1 Chapter 7.

Sources, fetched on 2026-12-22:
1. The Community-Consensus TSI Composite (SIST team), made by G. Kopp (LASP, University of Colorado) on 21 March 2025
   with the method of Dudok de Wit et al. (2017), from NIMBUS7, ACRIM1-3, ERBE, VIRGO, SORCE/TIM, PREMOS, TCTE/TIM,
   TSIS-1/TIM and FY-3E, offset 0.350 W/m^2 to the weighted mean of the instruments; daily values with a 1-sigma statistical
   uncertainty, 16 November 1978 to 1 March 2025:
   https://spot.colorado.edu/~koppg/TSI/TSI_Composite-SIST.txt  (linked from https://spot.colorado.edu/~koppg/TSI/)
2. The ROB TSI composite of S. Dewitte (Royal Observatory of Belgium, SIDC), daily values without uncertainties,
   updated to December 2026, on the higher scale of its own instruments (about 1.7 W/m^2 above the community composite):
   https://www.sidc.be/users/stevend/ROB_TSI_composite_latest.txt  (linked from
   https://www.sidc.be/observations/space-based-timelines/tsi). Its values before 16 November 1978 come from a
   reconstruction, not from measurements, and are not kept.

The daily TSI of the single instruments (SORCE/TIM, TSIS-1/TIM) from LASP LISIRD could not be used: lasp.colorado.edu
did not answer on the day of the fetch, and the copies at NASA GES DISC need an Earthdata login.

What the script does (standard library only):
- Reads both files, checks the header lines, the units, the date range, that the days are whole Julian Days (a Julian
  Day number N is the noon of the calendar date given) and that every value lies between 1355 and 1368 W/m^2.
- tsi-daily-1978-2001.csv and tsi-daily-2002-2025.csv: the community composite, split at 2002-01-01 to keep each file
  small; the values as given (3 decimals).
- tsi-daily-rob-2003-2026.csv: the ROB composite from 2003-01-01 on, rounded to 0.001 W/m^2 (the file gives float32
  values, good to about 0.0001 W/m^2); days missing in the file are left out.
- tsi-monthly.csv: for each month from 1978-11 to 2026-12 the mean of the days of each composite and the number of
  days used (a month with no day is left empty).
- Prints the means asked for in the chapter and the peak-to-peak range of the monthly means (months with at least
  20 days) in each solar cycle, with the cycle minima of SILSO.

Run: python fetch.py  (the cache is $XDG_CACHE_HOME/physics3/tsi-composite)
"""
import csv
import datetime as dt
import hashlib
import os
import socket
import time
import urllib.error
import urllib.request

CCC_URL = "https://spot.colorado.edu/~koppg/TSI/TSI_Composite-SIST.txt"
ROB_URL = "https://www.sidc.be/users/stevend/ROB_TSI_composite_latest.txt"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "tsi-composite")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}
START = dt.date(1978, 11, 16)
ROB_FROM = dt.date(2003, 1, 1)
# Minima of the 13-month smoothed sunspot number (SILSO, cycles 21-25), year and month.
MINIMA = {21: (1976, 3), 22: (1986, 9), 23: (1996, 8), 24: (2008, 12), 25: (2019, 12)}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(url: str, name: str) -> str:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for k in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                    data = r.read()
                break
            except (urllib.error.URLError, TimeoutError):
                if k == 3:
                    raise
                time.sleep(5 * (k + 1))
        with open(path + ".part", "wb") as f:
            f.write(data)
        os.replace(path + ".part", path)
    return open(path, encoding="latin-1").read()


def day(jdn: int) -> dt.date:
    """The calendar date whose noon is the Julian Day number jdn (JD 2451545 = 2000-01-01 12h)."""
    return dt.date.fromordinal(jdn - 1721425)


def mean(v):
    return sum(v) / len(v)


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)

    text = get(CCC_URL, "TSI_Composite-SIST.txt")
    assert "methodology of Dudok de Wit et al. 2017" in text and "TSIS-1" in text, text[:300]
    assert "TSI   composite TSI [W m^-2]" in text and "dTSI  uncertainty (1-sigma) [W m^-2]" in text
    ccc = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith(";"):
            continue
        j, v, u = line.split()
        assert float(j) == int(j) and 1355 < float(v) < 1368 and 0 < float(u) < 2, line
        ccc[day(int(j))] = (v, u)
    days = sorted(ccc)
    assert days[0] == START and days[-1] >= dt.date(2025, 3, 1), (days[0], days[-1])
    assert len(days) == (days[-1] - days[0]).days + 1, "gaps in the community composite"

    text = get(ROB_URL, "ROB_TSI_composite_latest.txt")
    assert "latest version of the ROB TSI composite" in text and "column 2: TSI in W/m" in text, text[:400]
    rob = {}
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        y, v, j = line.split()
        assert float(j) == int(j), line
        d = day(int(j))
        assert abs(float(y) - (d.year + (d.timetuple().tm_yday - 0.5) / (366 if d.year % 4 == 0 else 365))) < 0.01
        if d < START:
            continue
        x = round(float(v), 3)
        assert 1355 < x < 1368, line
        assert d not in rob, line
        rob[d] = x
    assert max(rob) >= dt.date(2026, 11, 30), max(rob)

    def write(name, rows, header, comment):
        with open(os.path.join(EXTRACT, name), "w", newline="") as f:
            f.write(f"# {comment}\n")
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(rows)

    note = "Community-Consensus TSI Composite (G. Kopp, 21 Mar 2025, method of Dudok de Wit et al. 2017), daily"
    for name, lo, hi in (("tsi-daily-1978-2001.csv", START, dt.date(2001, 12, 31)),
                         ("tsi-daily-2002-2025.csv", dt.date(2002, 1, 1), days[-1])):
        write(name, [(d.isoformat(), *ccc[d]) for d in days if lo <= d <= hi], ["date", "tsi_W_m2", "unc_W_m2"],
              note + "; unc = 1-sigma statistical uncertainty")
    write("tsi-daily-rob-2003-2026.csv", [(d.isoformat(), f"{rob[d]:.3f}") for d in sorted(rob) if d >= ROB_FROM],
          ["date", "tsi_W_m2"], "ROB TSI composite (S. Dewitte, Royal Observatory of Belgium), daily; on the ROB "
          "scale, about 1.7 W/m^2 above the community composite")

    months, monthly = {}, []
    for src, data in (("ccc", {d: float(v[0]) for d, v in ccc.items()}), ("rob", rob)):
        for d, v in data.items():
            months.setdefault((d.year, d.month), {"ccc": [], "rob": []})[src].append(v)
    y, m = START.year, START.month
    while (y, m) <= max(months):
        e = months.get((y, m), {"ccc": [], "rob": []})
        c, r = e["ccc"], e["rob"]
        monthly.append((y, m, f"{y + (m - 0.5) / 12:.3f}", f"{mean(c):.3f}" if c else "", len(c),
                        f"{mean(r):.3f}" if r else "", len(r)))
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    write("tsi-monthly.csv", monthly, ["year", "month", "decimal_year", "tsi_ccc_W_m2", "n_ccc", "tsi_rob_W_m2",
                                       "n_rob"], "Monthly means of the daily TSI of the community composite (ccc) "
          "and of the ROB composite (rob), with the number of days")

    # The numbers for the chapter.
    def period(data, lo, hi):
        v = [float(x[0]) if isinstance(x, tuple) else x for d, x in data.items() if lo <= d <= hi]
        return (mean(v) if v else float("nan")), len(v)

    last = days[-1]
    for label, lo, hi in (("2008-2009", dt.date(2008, 1, 1), dt.date(2009, 12, 31)),
                          ("2019", dt.date(2019, 1, 1), dt.date(2019, 12, 31)),
                          ("ccc last 12 months", last.replace(year=last.year - 1) + dt.timedelta(1), last),
                          ("rob last 12 months", max(rob).replace(year=max(rob).year - 1) + dt.timedelta(1),
                           max(rob))):
        a, na = period(ccc, lo, hi)
        b, nb = period(rob, lo, hi)
        print(f"{label} ({lo} to {hi}): ccc {a:.3f} W/m^2 ({na} d), rob {b:.3f} W/m^2 ({nb} d)")
    both = [d for d in days if d in rob]
    off = [rob[d] - float(ccc[d][0]) for d in both]
    print(f"rob - ccc over {len(both)} common days: mean {mean(off):.3f}, sd "
          f"{mean([(x - mean(off)) ** 2 for x in off]) ** 0.5:.3f} W/m^2")
    cyc = sorted(MINIMA.items())
    for i, (c, start) in enumerate(cyc):
        end = cyc[i + 1][1] if i + 1 < len(cyc) else (9999, 1)
        for k, col in ((3, "ccc"), (5, "rob")):
            v = [(float(row[k]), row[0], row[1]) for row in monthly
                 if start <= (row[0], row[1]) < end and row[k + 1] >= 20]
            if v:
                hi_, lo_ = max(v), min(v)
                print(f"cycle {c} {col}: {len(v)} months {v[0][1]}-{v[0][2]:02d} to {v[-1][1]}-{v[-1][2]:02d}; "
                      f"max {hi_[0]:.3f} ({hi_[1]}-{hi_[2]:02d}), min {lo_[0]:.3f} ({lo_[1]}-{lo_[2]:02d}), "
                      f"peak to peak {hi_[0] - lo_[0]:.3f} W/m^2")

    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
