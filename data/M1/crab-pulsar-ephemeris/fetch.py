"""Fetch the monthly ephemeris of the Crab pulsar and write the extract of lab:crab-pulsar.

Source: A. G. Lyne, C. A. Jordan and M. E. Roberts, Jodrell Bank Crab Pulsar Timing Results, Monthly Ephemeris,
University of Manchester, Jodrell Bank Observatory (http://www.jb.man.ac.uk/pulsar/crab.html), from 15 February 1982
on. The HEASARC of NASA keeps a copy of the tables, the table CRABTIME, which it updates within one week of each change
at Jodrell Bank. The script reads the HEASARC copy through its Xamin query service, as plain text. Fetched on
2026-12-18; the last entry of the extract is that of 15 October 2026.

Each entry gives, at one epoch (about one each month), the observed rotation frequency nu of the pulsar at the
barycentre of the solar system, its uncertainty, its first derivative nu_dot and the uncertainty of nu_dot. The
script keeps these columns, the date, the Modified Julian Date and the accuracy t_acc of the arrival times, and drops
the columns that the book does not use (the arrival times, the dispersion measure and the columns of HEASARC).

The table grows each month, so the raw download has no fixed checksum. The extract is fixed: the script keeps the
entries up to CUT and checks the extract against SHA256SUMS. It then recomputes the numbers that the book prints.

Run: python fetch.py  (standard library only). The download goes to a cache outside the repository
($XDG_CACHE_HOME/physics3/crab).
"""
import csv
import datetime
import hashlib
import math
import os
import urllib.parse
import urllib.request

URL = "https://heasarc.gsfc.nasa.gov/xamin/QueryServlet?" + urllib.parse.urlencode(
    {"table": "crabtime", "format": "text", "resultmax": "0", "fields": "all", "sortvar": "mjd"})
CUT = datetime.date(2026, 10, 15)      # the last entry of the extract
ROWS = 560                             # the entries from 15 February 1982 to CUT
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "crab")
OUT = os.path.join(HERE, "extract", "crab-monthly.csv")
MJD0 = datetime.date(1858, 11, 17)     # MJD 0
I_NS = 1.0e38                          # kg m^2, the moment of inertia that the book takes for the neutron star
YEAR = 3.15576e7                       # s, a Julian year


def download():
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, "crabtime.txt")
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def read(path):
    """The entries of the HEASARC table up to CUT: date, MJD, t_acc, nu, its error, nu_dot, its error."""
    lines = open(path, encoding="utf-8").read().splitlines()
    head = [h.strip() for h in lines[0].split("|")]
    rows = []
    for line in lines[1:]:
        cells = [x.strip() for x in line.split("|")]
        if len(cells) != len(head):
            continue
        r = dict(zip(head, cells))
        day = datetime.date.fromisoformat(r["mjd"])     # Xamin prints the MJD as a calendar date
        if day > CUT:
            continue
        rows.append((day.isoformat(), (day - MJD0).days, int(r["t_acc"]), r["nu"], r["nu_error"], r["nu_dot"],
                     r["nu_dot_error"]))
    return rows


def main():
    rows = read(download())
    assert len(rows) == ROWS, f"{len(rows)} entries up to {CUT}, expected {ROWS}"
    assert rows[0][0] == "1982-02-15" and rows[0][1] == 45015 and rows[-1][0] == CUT.isoformat()
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "mjd", "t_acc_us", "nu_hz", "nu_err_hz", "nu_dot_hz_s", "nu_dot_err_hz_s"])
        w.writerows(rows)

    sums = {}
    for line in open(os.path.join(HERE, "SHA256SUMS")):
        h, name = line.split()
        sums[name] = h
    digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    if sums.get("extract/crab-monthly.csv") != digest:
        raise SystemExit(f"extract/crab-monthly.csv: SHA-256 {digest} does not match SHA256SUMS; the table changed")

    # the numbers of the book
    nu = [float(r[3]) for r in rows]
    nud = [float(r[5]) for r in rows]
    t = [r[1] * 86400.0 for r in rows]
    p0, p1 = 1 / nu[0], 1 / nu[-1]
    pdot_mean = (p1 - p0) / (t[-1] - t[0])
    edot = 4 * math.pi ** 2 * I_NS * nu[-1] * -nud[-1]
    k = 2 * math.pi ** 2 * I_NS * nu[-1] ** 2
    age = nu[-1] / (2 * -nud[-1]) / YEAR
    print(f"P {p0 * 1e3:.4f} ms in 1982 and {p1 * 1e3:.4f} ms in 2026; mean dP/dt {pdot_mean:.3e}, "
          f"{pdot_mean * YEAR * 1e6:.2f} us per year")
    print(f"nu {nu[-1]:.4f} Hz, nu_dot {nud[-1]:.4e} Hz/s; K {k:.3e} J; power {edot:.3e} W; K/power {age:.0f} yr")
    assert abs(p0 * 1e3 - 33.2677) < 1e-4 and abs(p1 * 1e3 - 33.8603) < 1e-4
    assert abs(edot - 4.26e31) < 0.01e31 and abs(age - 1279) < 1


if __name__ == "__main__":
    main()
