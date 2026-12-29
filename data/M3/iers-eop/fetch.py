"""Fetch the motion of the pole from the IERS EOP 20 C04 series and write the extract.

Source: IERS Earth Orientation Centre (Paris Observatory, SYRTE), the series EOP (IERS) 20 C04, consistent with the
ITRF 2020, sampled at 0h UTC, one value per day from 1962-01-01. The file is
https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now, described in https://hpiers.obspm.fr/eoppc/eop/eopc04/readme.
It is the same file as data/M1/iers-lod reads. Fetched on 2026-12-29; the last day in the file is 2026-11-28
(MJD 61372).

The columns x(") and y(") give the place of the pole of the turning of the Earth on the ground, in seconds of arc:
x toward the meridian of Greenwich, y toward 90 degrees west. The columns sig_x(") and sig_y(") are their standard
errors.

Processing: read the daily rows and convert x, y and their errors to milliseconds of arc (mas). The time t is in
years, t = 2000 + (MJD - 51544.5)/365.25. Write
  extract/pole_5day.csv  every fifth day from 1962-01-01: MJD, t, x (mas), y (mas), sig_x (mas), sig_y (mas);
  extract/fit.json       the numbers that the text and the figures use (see `fit` and `spectrum` below).
The raw file goes to a cache outside the repository ($XDG_CACHE_HOME/physics3/iers-eop).

Run: OMP_NUM_THREADS=1 python fetch.py  (needs numpy; about a minute). It prints the numbers and writes the extract
and SHA256SUMS.
"""
import hashlib
import json
import os
import urllib.request

import numpy as np

URL = "https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now"
NAME = "eopc04.1962-now"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "iers-eop")
OUT = os.path.join(HERE, "extract")
WINDOWS = ((1962, 1980), (1980, 2000), (2000, 2015), (2015, 2027))  # the parts of the record fitted one by one
PATH = (2008, 2015)  # the years of the path in the figure


def get():
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        with urllib.request.urlopen(URL, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    return path


def load(path):
    """Arrays of MJD, t (years), x, y, sig_x, sig_y (mas), one row per day."""
    rows = []
    for line in open(path):
        if line.startswith("#") or not line.strip():
            continue
        p = line.split()
        rows.append((float(p[4]), float(p[5]), float(p[6]), float(p[13]), float(p[14])))
    a = np.array(rows)
    t = 2000.0 + (a[:, 0] - 51544.5) / 365.25
    return a[:, 0], t, a[:, 1] * 1e3, a[:, 2] * 1e3, a[:, 3] * 1e3, a[:, 4] * 1e3


def model(t, p, period, deg=3):
    """Least squares for the complex pole p = x - i y (a circle that goes the way the Earth turns has a positive
    frequency): a cubic in time for the slow drift, a yearly circle each way, and a circle with the period (days).
    Returns the coefficients of the three circles and the rms of the rest, in mas."""
    u = (t - t.mean()) / (t.max() - t.min()) * 2
    w = 2 * np.pi * (t - 2000)
    cols = [u ** j for j in range(deg + 1)]
    cols += [np.exp(1j * w), np.exp(-1j * w), np.exp(1j * w * 365.25 / period)]
    a = np.column_stack(cols).astype(complex)
    c, *_ = np.linalg.lstsq(a, p, rcond=None)
    return c[-3:], float(np.sqrt(np.mean(np.abs(p - a @ c) ** 2)))


def best(t, p):
    """The period of the free circle (days, to 0.25 d) that leaves the smallest rest, from 380 to 480 days: first in
    steps of 2 days, then in steps of 0.25 days round the best."""
    coarse = np.arange(380.0, 480.1, 2.0)
    t0 = coarse[int(np.argmin([model(t, p, T)[1] for T in coarse]))]
    fine = np.arange(t0 - 2, t0 + 2.01, 0.25)
    t1 = float(fine[int(np.argmin([model(t, p, T)[1] for T in fine]))])
    c, rms = model(t, p, t1)
    return {"period_d": t1, "free_mas": round(abs(c[2]), 1), "annual_mas": round(abs(c[0]), 1),
            "annual_retro_mas": round(abs(c[1]), 1), "rms_mas": round(rms, 1)}


def fit(t, x, y, sx):
    """The numbers of the text: the median error of x in some years; the fit of `best` over the whole record and
    over each of WINDOWS; the range of x in each year of PATH."""
    p = x - 1j * y
    out = {"err_x_mas": {}}
    for yr in (1962, 1970, 1980, 1990, 2000, 2010, 2020, 2026):
        k = (t >= yr) & (t < yr + 1)
        out["err_x_mas"][str(yr)] = round(float(np.median(sx[k])), 3)
    out["whole"] = best(t, p)
    out["windows"] = {}
    for a, b in WINDOWS:
        k = (t >= a) & (t < b)
        out["windows"][f"{a}-{b - 1}"] = best(t[k], p[k])
    out["x_range_mas"] = {}
    for yr in range(PATH[0], PATH[1]):
        k = (t >= yr) & (t < yr + 1)
        out["x_range_mas"][str(yr)] = round(float(np.ptp(x[k])))
    return out


def spectrum(t, x, y):
    """The size of each circle in the motion over the whole record: take away a cubic in time from x and from y,
    then for each period P (days, from 250 to 500 in steps of 1 day, both ways round) the size of the mean of
    p exp(-2 pi i (365.25/P) (t - 2000)), in mas. A positive period goes round the way the Earth turns."""
    u = t - t.mean()
    p = x - np.polyval(np.polyfit(u, x, 3), u) - 1j * (y - np.polyval(np.polyfit(u, y, 3), u))
    per = np.arange(250, 501)
    amp = [float(abs(np.mean(p * np.exp(-2j * np.pi * s * 365.25 / P * (t - 2000))))) for s in (1, -1) for P in per]
    n = len(per)
    return {"period_d": [int(P) for P in per], "prograde_mas": [round(a, 2) for a in amp[:n]],
            "retrograde_mas": [round(a, 2) for a in amp[n:]]}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


if __name__ == "__main__":
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    mjd, t, x, y, sx, sy = load(get())
    with open(os.path.join(OUT, "pole_5day.csv"), "w") as f:
        f.write("mjd,year,x_mas,y_mas,sig_x_mas,sig_y_mas\n")
        for i in range(0, len(t), 5):
            f.write(f"{mjd[i]:.0f},{t[i]:.4f},{x[i]:.2f},{y[i]:.2f},{sx[i]:.3f},{sy[i]:.3f}\n")
    info = {"first_mjd": int(mjd[0]), "last_mjd": int(mjd[-1]), "days": len(t)}
    info.update(fit(t, x, y, sx))
    info["spectrum"] = spectrum(t, x, y)
    json.dump(info, open(os.path.join(OUT, "fit.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in info.items() if k != "spectrum"}, indent=1))
    s = info["spectrum"]
    for P in (300, 304, 365, 400, 433, 450):
        print(P, s["prograde_mas"][P - 250], s["retrograde_mas"][P - 250])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        f.write(f"{sha(os.path.join(RAW, NAME))}  raw/{NAME}\n")
        for nm in ("pole_5day.csv", "fit.json"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
