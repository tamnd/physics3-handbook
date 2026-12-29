"""Read the series for the pole of the Earth in the sky of IAU 2006/2000A and write the extract.

Source: IERS Conventions (2010), IERS Technical Note 36, Chapter 5, Tables 5.2a and 5.2b: the coordinates X and Y of
the Celestial Intermediate Pole (CIP) in the Geocentric Celestial Reference System (GCRS), from the IAU 2006
precession (P03, Capitaine et al. 2003) and the IAU 2000A_R06 nutation. The tables are on the site of the IERS
Conventions Centre (iers-conventions.obspm.fr, chapter 5), which did not answer on 2026-12-29, and on the mirror of
the BIPM, which we read:
  ftp://tai.bipm.org/iers/conv2010/chapter5/tab5.2a.txt   (X)
  ftp://tai.bipm.org/iers/conv2010/chapter5/tab5.2b.txt   (Y)
Fetched on 2026-12-29. The script checks the files against the SHA-256 sums in RAW_SHA.

Each table gives X (or Y) in microarcseconds (uas) as a polynomial in t, the time from J2000.0 (TT) in Julian
centuries, plus sums of terms a_s sin(ARG) + a_c cos(ARG) (for Y: b_s sin(ARG) + b_c cos(ARG)), times t^j for
j = 0 to 4. ARG is a sum of whole multiples of 14 fundamental arguments: the five of the Moon and Sun (l, l', F, D, Om)
and the nine of the planets and of the general precession (L_Me ... L_Ne, p_A).

Processing:
  - the polynomial of X and of Y; the rate of X, 2004.191898"/cy, is the rate of the precession in longitude times
    sin(eps0), eps0 = 84381.406"; so the precession in longitude is that rate divided by sin(eps0);
  - the luni-solar terms of j = 0 (those whose nine planetary multipliers are all zero), with the arguments l, l', F,
    D, Om of the IERS Conventions 2003 (Simon et al. 1994), the same as in Chapter 5 of the 2010 Conventions; the
    period of each term from the rates of these arguments;
  - the ten largest of these terms of X and of Y, with their multipliers and periods (days);
  - the sum of all of them, X_nut and Y_nut (the nutation without the planetary and the t^j terms), every 5 days from
    2000.0 to 2040.0.
It writes
  extract/nutation_5day.csv  MJD (TT), year, X_nut ("), Y_nut ("); year = 2000 + (MJD - 51544.5)/365.25;
  extract/fit.json           the numbers that the text and the figures use.
The raw files go to a cache outside the repository ($XDG_CACHE_HOME/physics3/iau-precession).

Run: python -I fetch.py  (needs numpy; a few seconds). It prints the numbers and writes the extract and SHA256SUMS.
"""
import hashlib
import json
import math
import os
import urllib.request

import numpy as np

BASE = "ftp://tai.bipm.org/iers/conv2010/chapter5/"
RAW_SHA = {
    "tab5.2a.txt": "19549252df9eb77c8237dbf5b749de82b7fd7713a8b60b35371538cd36b6aa1d",
    "tab5.2b.txt": "1f17a3a6ad0b468705b3323bfe72d0320ce996798ec7cba0cdde4405d88f14d9",
}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "iau-precession")
OUT = os.path.join(HERE, "extract")
NAMES = ("l", "l'", "F", "D", "Om", "L_Me", "L_Ve", "L_E", "L_Ma", "L_J", "L_Sa", "L_U", "L_Ne", "p_A")
EPS0 = 84381.406  # the obliquity of the ecliptic at J2000.0 (IAU 2006), arcsec
TURN = 1296000.0  # arcsec in a turn
CY = 36525.0  # days in a Julian century

# The fundamental arguments of the Moon and the Sun, IERS Conventions 2003 (Simon et al. 1994), in arcsec, as
# polynomials in t (Julian centuries from J2000.0): l, l', F, D, Om.
DELAUNAY = {
    "l": (485868.249036, 1717915923.2178, 31.8792, 0.051635, -0.00024470),
    "l'": (1287104.79305, 129596581.0481, -0.5532, 0.000136, -0.00001149),
    "F": (335779.526232, 1739527262.8478, -12.7512, -0.001037, 0.00000417),
    "D": (1072260.70369, 1602961601.2090, -6.3706, 0.006593, -0.00003169),
    "Om": (450160.398036, -6962890.5431, 7.4722, 0.007702, -0.00005939),
}


def get(name):
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        with urllib.request.urlopen(BASE + name, timeout=300) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
    got = sha(path)
    if got != RAW_SHA[name]:
        raise SystemExit(f"{name}: sha256 {got}, expected {RAW_SHA[name]}")
    return path


def parse(path):
    """The polynomial (6 coefficients, uas) and the terms: a list of (j, i, s, c, multipliers) with s the coefficient
    of sin(ARG) and c that of cos(ARG), in uas."""
    poly, terms, j = None, [], None
    lines = open(path, encoding="ascii").read().splitlines()
    for k, line in enumerate(lines):
        s = line.strip()
        if s.startswith("Polynomial part"):
            text = next(x for x in lines[k + 1:] if x.strip()).replace(" ", "")
            poly = parse_poly(text)
        elif s.startswith("j ="):
            j = int(s.split()[2])
        elif j is not None and s:
            p = s.split()
            if len(p) == 17 and p[0].isdigit():
                terms.append((j, int(p[0]), float(p[1]), float(p[2]), tuple(int(v) for v in p[3:])))
    return poly, terms


def parse_poly(text):
    """'-16617.+2004191898.t-429782.9t^2...' -> [c0, c1, ..., c5]."""
    out = [0.0] * 6
    for part in text.replace("-", "+-").split("+"):
        if not part:
            continue
        if "t^" in part:
            v, e = part.split("t^")
            out[int(e)] = float(v)
        elif part.endswith("t"):
            out[1] = float(part[:-1])
        else:
            out[0] = float(part)
    return out


def args(t):
    """The five arguments at t (Julian centuries), in radians."""
    return np.array([np.radians(np.polyval(DELAUNAY[n][::-1], t) / 3600.0 % 360.0) for n in NAMES[:5]])


def period_days(m):
    """The period of the argument with the luni-solar multipliers m, in days, from the rates (arcsec/cy)."""
    rate = sum(mi * DELAUNAY[n][1] for mi, n in zip(m, NAMES[:5]))
    return TURN / abs(rate) * CY


def label(m):
    """The argument as text, for example '2F-2D+2Om'."""
    out = ""
    for mi, n in zip(m, NAMES):
        if mi == 0:
            continue
        sgn = "-" if mi < 0 else "+"
        out += sgn + (str(abs(mi)) if abs(mi) != 1 else "") + n
    return out.lstrip("+")


def top(terms, n=10):
    rows = sorted(terms, key=lambda r: -math.hypot(r[2], r[3]))[:n]
    return [{"i": r[1], "arg": label(r[4]), "mult_l_lp_F_D_Om": list(r[4][:5]), "sin_uas": r[2], "cos_uas": r[3],
             "amp_arcsec": round(math.hypot(r[2], r[3]) * 1e-6, 6), "period_d": round(period_days(r[4][:5]), 2)}
            for r in rows]


def nut(terms, t):
    """The sum of the terms at the times t (Julian centuries), in arcsec."""
    a = args(t)
    out = np.zeros_like(t)
    for _, _, s, c, m in terms:
        arg = sum(mi * ai for mi, ai in zip(m[:5], a))
        out += s * np.sin(arg) + c * np.cos(arg)
    return out * 1e-6


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    px, tx = parse(get("tab5.2a.txt"))
    py, ty = parse(get("tab5.2b.txt"))
    assert len(px) == 6 and len(py) == 6
    assert sum(1 for r in tx if r[0] == 0) == 1306 and sum(1 for r in ty if r[0] == 0) == 962
    lx = [r for r in tx if r[0] == 0 and not any(r[4][5:])]
    ly = [r for r in ty if r[0] == 0 and not any(r[4][5:])]

    # The arguments: the node of the Moon turns back once in 18.613 years.
    per = {n: round(TURN / abs(DELAUNAY[n][1]) * CY, 4) for n in NAMES[:5]}
    assert abs(per["Om"] / 365.25 - 18.613) < 0.001, per
    assert abs(DELAUNAY["Om"][0] / 3600.0 - 125.04455501) < 1e-8

    # The largest terms: X = -6.844318" sin Om, Y = 9.205236" cos Om.
    big_x, big_y = top(lx), top(ly)
    assert big_x[0]["arg"] == "Om" and big_x[0]["sin_uas"] == -6844318.44, big_x[0]
    assert big_y[0]["arg"] == "Om" and big_y[0]["cos_uas"] == 9205236.26, big_y[0]

    # The precession: the rate of X over sin(eps0).
    sin_e = math.sin(math.radians(EPS0 / 3600.0))
    psi_cy = px[1] * 1e-6 / sin_e
    p_a = 5028.796195  # the general precession in longitude of P03 (Capitaine et al. 2003), arcsec/cy

    def term(rows, arg):
        r = next(r for r in rows if r["arg"] == arg)
        return {"amp_arcsec": r["amp_arcsec"], "period_d": r["period_d"]}

    # The series every 5 days from 2000.0 to 2040.0.
    mjd = np.arange(51544.5, 51544.5 + 40 * 365.25 + 0.1, 5.0)
    t = (mjd - 51544.5) / CY
    xn, yn = nut(lx, t), nut(ly, t)
    with open(os.path.join(OUT, "nutation_5day.csv"), "w") as f:
        f.write("mjd,year,x_nut_arcsec,y_nut_arcsec\n")
        for m, tt, a, b in zip(mjd, t, xn, yn):
            f.write(f"{m:.1f},{2000 + tt * 100:.4f},{a:.6f},{b:.6f}\n")

    info = {
        "source": "IERS Conventions (2010), Chapter 5, Tables 5.2a (X) and 5.2b (Y)",
        "units": "polynomials in uas, t in Julian centuries TT from J2000.0; terms in uas; amplitudes in arcsec",
        "poly_x_uas": px, "poly_y_uas": py,
        "eps0_arcsec": EPS0,
        "x_rate_arcsec_cy": round(px[1] * 1e-6, 6),
        "precession_longitude_arcsec_cy": round(psi_cy, 4),
        "precession_longitude_arcsec_yr": round(psi_cy / 100, 4),
        "precession_period_yr": round(TURN / psi_cy * 100),
        "general_precession_pA_arcsec_cy": p_a,
        "general_precession_period_yr": round(TURN / p_a * 100),
        "argument_periods_d": per,
        "node_period_yr": round(per["Om"] / 365.25, 4),
        "terms_j0": {"x": sum(1 for r in tx if r[0] == 0), "y": sum(1 for r in ty if r[0] == 0)},
        "lunisolar_terms_j0": {"x": len(lx), "y": len(ly)},
        "top_x": big_x, "top_y": big_y,
        "ellipse_arcsec": {"x": big_x[0]["amp_arcsec"], "y": big_y[0]["amp_arcsec"]},
        "nutation_longitude_arcsec": round(big_x[0]["amp_arcsec"] / sin_e, 4),
        "half_year": {"x": term(big_x, "2F-2D+2Om"), "y": term(big_y, "2F-2D+2Om")},
        "two_week": {"x": term(big_x, "2F+2Om"), "y": term(big_y, "2F+2Om")},
        "series_5day": {"from_year": 2000.0, "to_year": 2040.0, "rows": len(mjd),
                        "x_min": round(float(xn.min()), 4), "x_max": round(float(xn.max()), 4),
                        "y_min": round(float(yn.min()), 4), "y_max": round(float(yn.max()), 4)},
    }
    json.dump(info, open(os.path.join(OUT, "fit.json"), "w"), indent=1)
    print(json.dumps({k: v for k, v in info.items() if k not in ("top_x", "top_y")}, indent=1))
    for name, rows in (("X", big_x), ("Y", big_y)):
        print(name)
        for r in rows:
            print(f"  {r['i']:4d} {r['arg']:>12s} {r['amp_arcsec']:10.6f}\" {r['period_d']:9.2f} d")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in RAW_SHA:
            f.write(f"{sha(os.path.join(RAW, nm))}  raw/{nm}\n")
        for nm in ("nutation_5day.csv", "fit.json"):
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
