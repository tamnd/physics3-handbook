"""M1, Chapter 12: fetch the data of the chapter and write _m1_12_data.py beside this file.

This program needs the network. Run it on a server, from the root of the handbook:

    python figs/M1/_m1_12_fetch.py

It asks these public services (data of US federal agencies, free to use with a citation):

- JPL Horizons (https://ssd.jpl.nasa.gov/api/horizons.api), ephemeris DE441: the heliocentric positions of the eight
  planetary barycentres, the positions of the four large moons of Jupiter, the geocentric positions of the Moon, and
  the geocentric ecliptic longitude of the Sun at the equinoxes of 2025 and 2026.
- JPL Small-Body Database (https://ssd-api.jpl.nasa.gov/sbdb.api): the orbital elements of comet 1P/Halley.
- CelesTrak (https://celestrak.org): the general perturbations elements of the International Space Station.

From the positions it measures, for each planet and each moon, the sidereal period (the time to come back to the same
longitude) and the semi-major axis (the mean of the least and the largest distance) of each orbit. It writes the
mean, the standard deviation and the number of orbits. It uses no value of GM, so the test of Kepler's third law in
Section 12.8 is not circular. The figures read _m1_12_data.py and do not need the network.
"""

from __future__ import annotations

import json
import math
import os
import urllib.parse
import urllib.request

import numpy as np

HORIZONS = "https://ssd.jpl.nasa.gov/api/horizons.api"
SBDB = "https://ssd-api.jpl.nasa.gov/sbdb.api"
CELESTRAK = "https://celestrak.org/NORAD/elements/gp.php"
HERE = os.path.dirname(os.path.abspath(__file__))

# The planetary system barycentres (the planet with its moons), from the Sun. Start, stop and step in days, so that
# each planet makes at least six orbits with about 300 or more positions in each orbit.
PLANETS = [
    ("Mercury", "1", "1975-01-01", "2025-01-01", "6h"),
    ("Venus", "2", "1925-01-01", "2025-01-01", "12h"),
    ("Earth", "3", "1925-01-01", "2025-01-01", "1d"),
    ("Mars", "4", "1825-01-01", "2025-01-01", "2d"),
    ("Jupiter", "5", "1525-01-01", "2525-01-01", "12d"),
    ("Saturn", "6", "1525-01-01", "2525-01-01", "24d"),
    ("Uranus", "7", "1525-01-01", "2525-01-01", "60d"),
    ("Neptune", "8", "1525-01-01", "2525-01-01", "90d"),
]
MOONS = [
    ("Io", "501", "2024-01-01", "2025-01-01", "30m"),
    ("Europa", "502", "2024-01-01", "2025-01-01", "1h"),
    ("Ganymede", "503", "2024-01-01", "2025-01-01", "2h"),
    ("Callisto", "504", "2024-01-01", "2025-01-01", "4h"),
]


def get(url: str, params: dict) -> str:
    q = urllib.parse.urlencode(params, quote_via=urllib.parse.quote)
    req = urllib.request.Request(url + "?" + q, headers={"User-Agent": "physics3-handbook figure data"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read().decode()


def vectors(target: str, center: str, start: str, stop: str, step: str, units: str = "AU-D") -> np.ndarray:
    """Rows of (JD TDB, x, y, z) in the ecliptic and equinox of J2000."""
    txt = get(HORIZONS, {
        "format": "text", "COMMAND": f"'{target}'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'",
        "EPHEM_TYPE": "'VECTORS'", "CENTER": f"'{center}'", "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'",
        "STEP_SIZE": f"'{step}'", "VEC_TABLE": "'1'", "REF_PLANE": "'ECLIPTIC'", "REF_SYSTEM": "'ICRF'",
        "OUT_UNITS": f"'{units}'", "CSV_FORMAT": "'YES'", "VEC_LABELS": "'NO'"})
    body = txt.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        rows.append((float(p[0]), float(p[2]), float(p[3]), float(p[4])))
    return np.array(rows)


def crossings(t, ang, levels):
    """The times where the unwrapped angle ang(t) takes each value of levels, by a cubic through four samples."""
    out = []
    for L in levels:
        i = int(np.searchsorted(ang, L))
        if i < 2 or i > len(ang) - 2:
            continue
        j = slice(i - 2, i + 2)
        c = np.polyfit(ang[j] - L, t[j] - t[i], 3)
        out.append(t[i] + c[-1])
    return np.array(out)


def extremum(t, r, i):
    """The value of r at its extremum near the sample i, from a parabola through three samples."""
    y0, y1, y2 = r[i - 1], r[i], r[i + 1]
    den = y0 - 2 * y1 + y2
    s = 0.5 * (y0 - y2) / den if den != 0 else 0.0
    return y1 - 0.25 * (y0 - y2) * s


def orbits(rows: np.ndarray) -> dict:
    """The sidereal period and the semi-major axis of each full orbit in the rows."""
    t, x, y, z = rows.T
    r = np.sqrt(x * x + y * y + z * z)
    lam = np.unwrap(np.arctan2(y, x))
    sgn = 1.0 if lam[-1] > lam[0] else -1.0
    lam = sgn * lam
    n = int((lam[-1] - lam[0]) // (2 * math.pi))
    tk = crossings(t, lam, lam[0] + 1e-9 + 2 * math.pi * np.arange(0, n + 1))
    periods = np.diff(tk)
    axes = []
    for a, b in zip(tk[:-1], tk[1:]):
        k = np.nonzero((t >= a) & (t <= b))[0]
        k = k[(k > 0) & (k < len(r) - 1)]
        rmin = extremum(t, r, k[np.argmin(r[k])])
        rmax = extremum(t, r, k[np.argmax(r[k])])
        axes.append(0.5 * (rmin + rmax))
    axes = np.array(axes)
    return {"n": len(periods), "T": float(periods.mean()), "T_sd": float(periods.std(ddof=1)),
            "a": float(axes.mean()), "a_sd": float(axes.std(ddof=1))}


def one_orbit(rows: np.ndarray, period: float, points: int) -> list:
    """About `points` positions (x, y) in au of the last full orbit in the rows, evenly spaced in time."""
    t = rows[:, 0]
    k = np.nonzero(t >= t[-1] - period)[0]
    k = k[:: max(1, len(k) // points)]
    return [[round(float(rows[i, 1]), 5), round(float(rows[i, 2]), 5)] for i in k]


def sun_longitude(start: str, stop: str, step: str) -> np.ndarray:
    """Rows of (JD UT, apparent ecliptic longitude of the Sun of date in degrees) from the centre of the Earth."""
    txt = get(HORIZONS, {
        "format": "text", "COMMAND": "'10'", "OBJ_DATA": "'NO'", "MAKE_EPHEM": "'YES'", "EPHEM_TYPE": "'OBSERVER'",
        "CENTER": "'500@399'", "START_TIME": f"'{start}'", "STOP_TIME": f"'{stop}'", "STEP_SIZE": f"'{step}'",
        "QUANTITIES": "'31'", "CSV_FORMAT": "'YES'", "CAL_FORMAT": "'JD'", "ANG_FORMAT": "'DEG'"})
    body = txt.split("$$SOE")[1].split("$$EOE")[0]
    rows = []
    for ln in body.strip().splitlines():
        p = [s.strip() for s in ln.split(",")]
        rows.append((float(p[0]), float(p[3])))
    return np.array(rows)


def equinoxes() -> list:
    """The times (JD UT) when the Sun crosses the longitudes 0, 90, 180 and 270 degrees, from March 2025 to
    March 2026."""
    rows = sun_longitude("2025-03-01", "2026-04-01", "1h")
    t, lon = rows.T
    lon = np.degrees(np.unwrap(np.radians(lon)))
    levels = [0.0, 90.0, 180.0, 270.0, 360.0]
    base = 360.0 * math.ceil(lon[0] / 360.0)
    return [float(v) for v in crossings(t, lon, [base + L for L in levels])]


def main():
    data = {"planets": {}, "moons": {}}
    for name, cmd, a, b, step in PLANETS:
        rows = vectors(cmd, "@10", a, b, step)
        res = orbits(rows)
        res["orbit"] = one_orbit(rows, res["T"], 180)
        res["span"] = [a, b]
        data["planets"][name] = res
        print(name, {k: v for k, v in res.items() if k != "orbit"})
    for name, cmd, a, b, step in MOONS:
        rows = vectors(cmd, "@599", a, b, step, units="KM-S")
        res = orbits(rows)
        res["span"] = [a, b]
        data["moons"][name] = res
        print(name, res)
    # The Moon from the centre of the Earth, every 6 hours for one year: the lab of Section 12.9.
    moon = vectors("301", "500@399", "2025-01-01", "2026-01-01", "6h", units="KM-S")
    data["moon"] = {"jd0": float(moon[0, 0]), "step_h": 6.0,
                    "xyz_km": [[round(float(v), 1) for v in row[1:]] for row in moon]}
    data["equinoxes_jd"] = equinoxes()
    print("equinoxes", data["equinoxes_jd"])
    hal = json.loads(get(SBDB, {"sstr": "1P", "full-prec": "1"}))
    el = {e["name"]: float(e["value"]) for e in hal["orbit"]["elements"]}
    data["halley"] = {"e": el["e"], "q_au": el["q"], "a_au": el["a"], "Q_au": el["ad"], "per_d": el["per"],
                      "epoch": hal["orbit"]["epoch"], "solution": hal["orbit"].get("orbit_id", "")}
    print("halley", data["halley"])
    iss = json.loads(get(CELESTRAK, {"CATNR": "25544", "FORMAT": "json"}))[0]
    data["iss"] = {"epoch": iss["EPOCH"], "mean_motion_rev_per_day": iss["MEAN_MOTION"],
                   "eccentricity": iss["ECCENTRICITY"], "inclination_deg": iss["INCLINATION"]}
    print("iss", data["iss"])
    out = os.path.join(HERE, "_m1_12_data.py")
    with open(out, "w", encoding="utf-8") as f:
        f.write('"""M1, Chapter 12: the data of the chapter, written by _m1_12_fetch.py. Do not edit by hand.\n\n'
                "Sources: JPL Horizons (DE441), the JPL Small-Body Database and CelesTrak; see _m1_12_fetch.py.\n"
                "Times are Julian days (TDB for the positions, UT for the equinoxes); lengths in au for the\n"
                "planets and in km for the moons and the Moon; periods in days.\n"
                '"""\n\n')
        f.write("DATA = " + json.dumps(data, indent=None, separators=(",", ":")) + "\n")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
