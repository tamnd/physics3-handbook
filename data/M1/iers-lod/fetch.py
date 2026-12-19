"""Fetch the length of the day from the IERS EOP 20 C04 series and write the extract.

Source: IERS Earth Orientation Centre (Paris Observatory, SYRTE), the series EOP (IERS) 20 C04, consistent with the
ITRF 2020, sampled at 0h UTC, one value per day from 1962-01-01. The file is
https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now, described in https://hpiers.obspm.fr/eoppc/eop/eopc04/readme.
Fetched on 2026-12-18; the last day in the file is 2026-11-18 (MJD 61362).

The column LOD(s) is the excess of the length of the day over 86400 s, in seconds; the last column is its standard
error. The IERS does not remove the zonal tides from this column, so the fortnightly and monthly tides (a few tenths
of a millisecond) stay in the daily values.

Processing: read the daily rows, convert the excess and its error to ms, and add the decimal year (the year plus the
day of the year less one, over the days of that year). Write
  extract/lod_5day.csv    every fifth day from 1962-01-01: MJD, decimal year, excess LOD (ms), error (ms);
  extract/lod_monthly.csv the mean of the daily values of each calendar month, which smooths the tides of 14 and 28 days;
  extract/fit.json        the numbers that the text and the figures use (see `fit` and `record` below).
The raw file goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/iers-lod).

Run: python fetch.py  (needs numpy). It prints the numbers and writes the extract and SHA256SUMS.
"""
import datetime
import hashlib
import json
import os
import urllib.request

import numpy as np

URL = "https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now"
NAME = "eopc04.1962-now"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "iers-lod")
OUT = os.path.join(HERE, "extract")
SEASON = (2000, 2026)  # the years of the fit of the mean year


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def load(path):
    """Lists of (year, month, day, mjd, lod_ms, err_ms), one per day."""
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        p = line.split()
        rows.append((int(p[0]), int(p[1]), int(p[2]), float(p[4]), float(p[12]) * 1e3, float(p[-1]) * 1e3))
    return rows


def decimal_year(y, m, d):
    day = datetime.date(y, m, d).timetuple().tm_yday
    n = 366 if datetime.date(y, 12, 31).timetuple().tm_yday == 366 else 365
    return y + (day - 1) / n


def fit(rows):
    """The numbers of the text.

    trend: the least-squares line through all daily values, in ms per century.
    season: over the years SEASON, the daily values are fitted with a polynomial of degree 8 in time (the slow
    changes from the core and the tides of 18.6 years) plus the annual and semiannual waves (sine and cosine). The
    result gives the amplitude of each wave, the peak to peak range of their sum (the mean year), and the days of
    its maximum and minimum.
    mean_year: the sum of the two waves at the middle of each of 73 bins of 5 days, in ms.
    """
    t = np.array([decimal_year(y, m, d) for y, m, d, *_ in rows])
    lod = np.array([r[4] for r in rows])
    c1, c0 = np.polyfit(t, lod, 1)
    out = {"first_day": "%04d-%02d-%02d" % rows[0][:3], "last_day": "%04d-%02d-%02d" % rows[-1][:3],
           "days": len(rows), "trend_ms_per_century": round(c1 * 100, 3), "trend_ms_at_1962": round(c0 + c1 * 1962, 3),
           "trend_ms_at_2026": round(c0 + c1 * 2026, 3)}
    k = (t >= SEASON[0]) & (t < SEASON[1])
    ts, ls = t[k], lod[k]
    u = (ts - ts.mean()) / (ts.max() - ts.min()) * 2
    cols = [u ** j for j in range(9)]
    ph = 2 * np.pi * (ts % 1)
    cols += [np.cos(ph), np.sin(ph), np.cos(2 * ph), np.sin(2 * ph)]
    a = np.column_stack(cols)
    c, *_ = np.linalg.lstsq(a, ls, rcond=None)
    ca, sa, cs, ss = c[-4:]
    x = np.arange(73) / 73 + 0.5 / 73
    wave = ca * np.cos(2 * np.pi * x) + sa * np.sin(2 * np.pi * x) + cs * np.cos(4 * np.pi * x) + ss * np.sin(4 * np.pi * x)
    fine = np.arange(3650) / 3650
    wf = ca * np.cos(2 * np.pi * fine) + sa * np.sin(2 * np.pi * fine) + cs * np.cos(4 * np.pi * fine) + ss * np.sin(4 * np.pi * fine)
    resid = ls - a @ c
    out["season"] = {"years": list(SEASON), "annual_ms": round(float(np.hypot(ca, sa)), 4),
                     "semiannual_ms": round(float(np.hypot(cs, ss)), 4),
                     "range_ms": round(float(wf.max() - wf.min()), 4),
                     "max_day_of_year": int(round(fine[wf.argmax()] * 365.25)) + 1,
                     "min_day_of_year": int(round(fine[wf.argmin()] * 365.25)) + 1,
                     "rms_residual_ms": round(float(resid.std()), 4)}
    out["mean_year"] = [round(float(v), 4) for v in wave]
    return out


def record(months):
    """The numbers of the record from the monthly means (a list of (mid year, ms)).

    year_mean: the 12-month running mean, its largest and smallest value and when.
    slopes: least-squares lines through the monthly means over parts of the record, in ms per century.
    el_nino: the 12-month running mean less the 84-month running mean, its largest value in three windows of strong
    El Nino events (1982-84, 1997-99, 2015-17).
    """
    t = np.array([m[0] for m in months])
    lod = np.array([m[1] for m in months])
    r12 = np.convolve(lod, np.ones(12) / 12, mode="same")
    r84 = np.convolve(lod, np.ones(84) / 84, mode="same")
    k = slice(42, -42)
    tk, rk, ak = t[k], r12[k], (r12 - r84)[k]
    out = {"year_mean": {"max_ms": round(float(rk.max()), 3), "max_year": round(float(tk[rk.argmax()]), 2),
                         "min_ms": round(float(rk.min()), 3), "min_year": round(float(tk[rk.argmin()]), 2)}}
    out["slopes_ms_per_century"] = {}
    for a, b in ((1962, 1973), (1973, 2005), (2005, 2027)):
        s = (t >= a) & (t < b)
        out["slopes_ms_per_century"][f"{a}-{b - 1}"] = round(float(np.polyfit(t[s], lod[s], 1)[0] * 100), 2)
    out["el_nino"] = {}
    for a, b in ((1982, 1984.5), (1997, 1999), (2015, 2017)):
        w = (tk > a) & (tk < b)
        out["el_nino"][f"{a}-{int(b)}"] = {"ms": round(float(ak[w].max()), 3), "year": round(float(tk[w][ak[w].argmax()]), 2)}
    return out


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    rows = load(get())
    with open(os.path.join(OUT, "lod_5day.csv"), "w") as f:
        f.write("mjd,year,lod_ms,err_ms\n")
        for y, m, d, mjd, lod, err in rows[::5]:
            f.write(f"{mjd:.0f},{decimal_year(y, m, d):.4f},{lod:.4f},{err:.4f}\n")
    months, means = {}, []
    for y, m, d, mjd, lod, err in rows:
        months.setdefault((y, m), []).append(lod)
    with open(os.path.join(OUT, "lod_monthly.csv"), "w") as f:
        f.write("year,month,mid_year,lod_ms,days\n")
        for (y, m), v in sorted(months.items()):
            mid = decimal_year(y, m, 1) + (len(v) / 2) / (366 if y % 4 == 0 else 365)
            f.write(f"{y},{m},{mid:.4f},{sum(v) / len(v):.4f},{len(v)}\n")
            means.append((round(mid, 4), round(sum(v) / len(v), 4)))
    info = fit(rows)
    info.update(record(means))
    json.dump(info, open(os.path.join(OUT, "fit.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in info.items() if k != "mean_year"}, indent=1))
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(os.path.join(RAW, NAME))}  raw/{NAME}\n")
        for nm in ("lod_5day.csv", "lod_monthly.csv", "fit.json"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
