"""Galileo's distances of the moons of Jupiter, 12 January to 2 March 1610: the data of F7 Chapter 2, Section 3.

Source. Galileo Galilei, Sidereus nuncius (Venice, 1610), in Le Opere di Galileo Galilei, Edizione Nazionale, edited
by A. Favaro, volume III, part 1 (Florence: Barbera, 1892), pages 80 to 94. The book is in the public domain; the
scan of the University of Michigan is https://archive.org/details/agh6462.0003.001.umich.edu. The distances below
were typed from that text, night by night, with the page of each night.

Galileo gives the date (new style), the hour of the night counted from sunset ("bora ab occasu", page 83), and for
each little star its side (east, "orientalis", or west, "occidentalis") and its distance in minutes and seconds of
arc, either from Jupiter or from the next star. The table OBS keeps his chain as he prints it:

    E2      a star 2 minutes east of Jupiter
    E+0:30  a star 30 seconds farther east than the last east star
    W7      a star 7 minutes west of Jupiter
    *       a distance that we work out from two of his numbers (see the note of the night)

Nights with no distances (7, 8, 10, 11 January) and stars with no number are left out. The hour is None when Galileo
gives none.

Times. The hour after sunset becomes a time in UT with the sunset at Padua (45.41 N, 11.88 E), from the low-accuracy
Sun of Meeus, Astronomical Algorithms (1998), chapter 25, the equation of time of chapter 28 and the setting of
chapter 15 with h0 = -0.8333 degree.

Outer moon. Galileo's largest distance of a night is 14 minutes, and the second star of a night is never farther
than 8 minutes. The program takes as the outer moon every star at 9 minutes or more, at the hours that Galileo
gives, and fits x = A sin(2 pi t / T) + B cos(2 pi t / T) with the period T free: a grid of T, linear least squares in
A and B, and the standard error of T from the covariance of the three parameters. It checks the choice against JPL
Horizons for Callisto (data/A1/horizons-sky, extract jupiter-moons-1610.csv, 16:00 UT of each night).

Run: python fetch.py  (standard library only; no download, the source is a printed book).
"""
import csv
import hashlib
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract", "sidereus-1610.csv")
OUT_FIT = os.path.join(HERE, "extract", "outer-moon-fit.csv")
HORIZONS = os.path.join(HERE, "..", "..", "A1", "horizons-sky", "extract", "jupiter-moons-1610.csv")
LAT, LON = 45.4064, 11.8768   # Padua, degrees north and east
LIMIT = 9.0                   # minutes of arc: a star this far from Jupiter is the outer moon

# (month-day of 1610, hour after sunset, minute, page in Favaro III, Galileo's chain of distances, note)
OBS = [
    ("01-12", 1, 0, "81", "E2 W2", ""),
    ("01-13", None, None, "82", "E2 W1 W+1 W+1", ""),
    ("01-15", 3, 0, "82", "W2 W+2 W+2 W+4", ""),
    ("01-15", 7, 0, "82", "W3 W+1 W+4:30", ""),
    ("01-16", 1, 0, "83", "E0:40 W0:40 W8", ""),
    ("01-17", 0, 30, "83", "E3 W11", ""),
    ("01-18", 0, 20, "83", "E8 W10", ""),
    ("01-19", 2, 0, "83", "E6 W5 W+4", ""),
    ("01-20", 6, 0, "84", "E2 W0:40 W+0:20", ""),
    ("01-20", 7, 0, "84", "W0:20 W+0:30* W+0:10", "the outer star is 40 s beyond the first, the middle one 10 s "
                                                    "from the outer"),
    ("01-21", 0, 30, "84", "E0:50 E+0:50 E+0:50 W4", "three stars east at equal gaps of about 50 s"),
    ("01-22", 2, 0, "84-85", "E5 W1 W+0:40 W7", "the outer west star is 7 min from Jupiter"),
    ("01-22", 6, 0, "85", "E5 W1:20 W+1:20 W+1:20", ""),
    ("01-23", 0, 40, "85", "E2:40 E+7 W3:20", ""),
    ("01-24", None, None, "85", "E2 E+0:30 E+9", ""),
    ("01-24", 6, 0, "85-86", "E3 E+8", ""),
    ("01-25", 1, 40, "86", "E6 E+5", ""),
    ("01-26", 0, 40, "86", "W5 E5:20 E+6", ""),
    ("01-26", 5, 0, "86", "E0:30", "printed 'min. 30'; read as 30 s, since the star had just come out from Jupiter"),
    ("01-27", 1, 0, "86", "E7", ""),
    ("01-30", 1, 0, "86", "E2:30 W3 W+1", ""),
    ("01-31", 2, 0, "87", "E2:20 E+0:30 W10", ""),
    ("02-01", 2, 0, "87", "E0:20 E6 W8", ""),
    ("02-02", None, None, "87", "E6 W4 W+8", ""),
    ("02-02", 7, 0, "87", "E1:40 E+4 W6 W+8", ""),
    ("02-03", 7, 0, "87-88", "E1:30 W2 W+10", ""),
    ("02-04", 2, 0, "88", "E0:40 E+3 W4 W+6", ""),
    ("02-04", 7, 0, "88", "E2 E+0:30 W4 W+3", ""),
    ("02-06", None, None, "88", "E2 W3", ""),
    ("02-07", None, None, "88", "E1 E+1", ""),
    ("02-08", 1, 0, "88", "E1:20 E+4 E+0:20", ""),
    ("02-08", 3, 0, "89", "E0:10 E6", ""),
    ("02-09", 0, 30, "89", "E7 E+4 W4", ""),
    ("02-10", 1, 30, "89", "E0:20 E10", ""),
    ("02-10", 4, 0, "89", "E12", ""),
    ("02-11", 1, 0, "89", "W4 E4 E+8", ""),
    ("02-11", 3, 0, "89", "E0:30", ""),
    ("02-12", 0, 40, "90", "E0:40 E10 W1 W8", ""),
    ("02-13", 0, 30, "90", "E2 E+4 W3:30* W4", "the small west star is 30 s inside the outer one"),
    ("02-15", 1, 0, "90", "E0:50 E+0:20 E+2", ""),
    ("02-15", 5, 0, "90", "E0:30 E4", ""),
    ("02-15", 6, 0, "91", "W2", ""),
    ("02-16", 6, 0, "91", "E7 W5 W+3", ""),
    ("02-17", 1, 0, "91", "E3 W10", ""),
    ("02-17", 6, 0, "91", "E0:50 W12", ""),
    ("02-18", 1, 0, "91", "E3 W2 W+8", ""),
    ("02-18", 2, 0, "91", "W3", ""),
    ("02-18", 6, 0, "91", "E1:50 E+3 W3 W+7", ""),
    ("02-19", 0, 40, "92", "W7 W+6", ""),
    ("02-21", 1, 30, "92", "E2 W3 W+7", ""),
    ("02-25", 1, 30, "92", "E4 E+4 W2", ""),
    ("02-26", 0, 30, "92", "E10 W6", ""),
    ("02-26", 5, 0, "92", "W1 E11", ""),
    ("02-27", 1, 4, "93", "E0:30 E10 W2:30 W+1", ""),
    ("02-27", 5, 0, "93", "E1", ""),
    ("02-28", 1, 0, "93", "E9 W2", ""),
    ("02-28", 5, 0, "93", "E2", ""),
    ("03-01", 0, 40, "93-94", "E2 E+1 E+0:02 E+4", "the third gap is printed 'm. 0, sec. 2'"),
    ("03-02", 0, 40, "94", "E6:30* E7 W2", "the outer star is 7 min from Jupiter, the next 30 s inside it"),
]


def minutes(s: str) -> float:
    m, _, sec = s.partition(":")
    return int(m) + (int(sec) / 60 if sec else 0.0)


def stars(chain: str) -> list[tuple[float, bool]]:
    """Signed distances from Jupiter in minutes (east positive), each with a flag for a worked-out value."""
    out, last = [], {"E": 0.0, "W": 0.0}
    for tok in chain.split():
        side, rest = tok[0], tok[1:]
        worked = rest.endswith("*")
        rest = rest.rstrip("*")
        d = last[side] + minutes(rest[1:]) if rest.startswith("+") else minutes(rest)
        last[side] = d
        out.append((d if side == "E" else -d, worked))
    return out


def jd(y: int, m: int, d: float) -> float:
    """Julian day of a Gregorian date (Meeus, chapter 7)."""
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


def sun(jde: float) -> tuple[float, float]:
    """Declination (degrees) and equation of time (minutes) from the low-accuracy Sun of Meeus, chapters 25 and 28."""
    t = (jde - 2451545.0) / 36525
    l0 = 280.46646 + 36000.76983 * t + 0.0003032 * t * t
    m = math.radians(357.52911 + 35999.05029 * t - 0.0001537 * t * t)
    c = ((1.914602 - 0.004817 * t - 0.000014 * t * t) * math.sin(m) + (0.019993 - 0.000101 * t) * math.sin(2 * m)
         + 0.000289 * math.sin(3 * m))
    om = math.radians(125.04 - 1934.136 * t)
    lam = math.radians(l0 + c - 0.00569 - 0.00478 * math.sin(om))
    eps = math.radians(23.439291 - 0.0130042 * t + 0.00256 * math.cos(om))
    ra = math.degrees(math.atan2(math.cos(eps) * math.sin(lam), math.cos(lam))) % 360
    dec = math.degrees(math.asin(math.sin(eps) * math.sin(lam)))
    e = (l0 - 0.0057183 - ra + 180) % 360 - 180
    return dec, 4 * e


def sunset_ut(md: str) -> float:
    """Sunset at Padua on a day of 1610, in hours of UT."""
    mo, dy = (int(v) for v in md.split("-"))
    ut = 16.0
    for _ in range(3):
        dec, eot = sun(jd(1610, mo, dy + ut / 24))
        phi, de = math.radians(LAT), math.radians(dec)
        h0 = math.degrees(math.acos((math.sin(math.radians(-0.8333)) - math.sin(phi) * math.sin(de))
                                    / (math.cos(phi) * math.cos(de))))
        ut = 12 + h0 / 15 - eot / 60 - LON / 15
    return ut


T_REF = jd(1610, 2, 1)   # time origin of the fit: 1 February 1610, 0 h UT


def solve3(m, v):
    """Solve a 3 by 3 linear system by Cramer's rule; also return the inverse matrix."""
    def det(a):
        return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
                + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    d = det(m)
    inv = [[0.0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            minor = [[m[r][c] for c in range(3) if c != i] for r in range(3) if r != j]
            inv[i][j] = (-1) ** (i + j) * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0]) / d
    return [sum(inv[i][k] * v[k] for k in range(3)) for i in range(3)], inv


def fit_ab(ts, xs, period):
    """Linear least squares of x = A sin + B cos for a fixed period; returns A, B and the sum of squares."""
    s = [math.sin(2 * math.pi * t / period) for t in ts]
    c = [math.cos(2 * math.pi * t / period) for t in ts]
    ss, cc, sc = sum(v * v for v in s), sum(v * v for v in c), sum(a * b for a, b in zip(s, c))
    sx, cx = sum(a * b for a, b in zip(s, xs)), sum(a * b for a, b in zip(c, xs))
    det = ss * cc - sc * sc
    a, b = (sx * cc - cx * sc) / det, (cx * ss - sx * sc) / det
    rss = sum((x - a * u - b * w) ** 2 for x, u, w in zip(xs, s, c))
    return a, b, rss


def fit_period(ts, xs, lo=12.0, hi=22.0, step=0.001):
    """Grid in the period, then the standard errors from the Jacobian of the three-parameter model."""
    best = min((fit_ab(ts, xs, lo + k * step)[2], lo + k * step) for k in range(int((hi - lo) / step) + 1))
    period = best[1]
    a, b, rss = fit_ab(ts, xs, period)
    n = len(ts)
    rows = []
    for t in ts:
        w = 2 * math.pi * t / period
        rows.append((math.sin(w), math.cos(w), (a * math.cos(w) - b * math.sin(w)) * (-w / period)))
    jtj = [[sum(r[i] * r[j] for r in rows) for j in range(3)] for i in range(3)]
    _, inv = solve3(jtj, [0, 0, 0])
    s2 = rss / (n - 3)
    return {"T": period, "A": a, "B": b, "rss": rss, "n": n, "s": math.sqrt(s2), "sT": math.sqrt(s2 * inv[2][2]),
            "R": math.hypot(a, b), "sR": math.sqrt(s2 * (a * a * inv[0][0] + b * b * inv[1][1]
                                                         + 2 * a * b * inv[0][1])) / math.hypot(a, b)}


def callisto():
    """Horizons offsets of Callisto east of Jupiter in minutes at 16:00 UT, keyed by the time of the fit (days)."""
    out = {}
    months = {"Jan": 1, "Feb": 2, "Mar": 3}
    with open(HORIZONS, newline="") as fh:
        for r in csv.DictReader(line for line in fh if not line.startswith("#")):
            if r["body"] == "Callisto":
                y, mo, rest = r["date_ut"].split("-")
                out[jd(1610, months[mo], int(rest[:2]) + 16 / 24) - T_REF] = float(r["x_arcsec"]) / 60
    return out


def interp(table, t):
    ks = sorted(table)
    for k0, k1 in zip(ks, ks[1:]):
        if k0 <= t <= k1:
            return table[k0] + (table[k1] - table[k0]) * (t - k0) / (k1 - k0)
    raise ValueError(t)


def main():
    rows, sel = [], []
    for md, hr, mi, page, chain, note in OBS:
        ut = None if hr is None else sunset_ut(md) + hr + mi / 60
        t = None if ut is None else jd(1610, int(md[:2]), int(md[3:]) + ut / 24) - T_REF
        ss = stars(chain)
        far = max(abs(x) for x, _ in ss)
        for x, worked in ss:
            outer = abs(x) >= LIMIT and t is not None
            rows.append(["1610-" + md, "" if hr is None else hr, "" if mi is None else mi,
                         "" if ut is None else f"{ut:.3f}", "" if t is None else f"{t:.4f}", "E" if x > 0 else "W",
                         f"{x:.4f}", int(worked), int(outer), page, note])
            if outer:
                sel.append((t, x, md))
        second = sorted((abs(x) for x, _ in ss), reverse=True)[1:2]
        assert not second or second[0] <= 8.0, (md, hr)
        assert far <= 14.0
    ts, xs = [t for t, _, _ in sel], [x for _, x, _ in sel]
    fit = fit_period(ts, xs)
    cal = callisto()
    checks = [(md, x, interp(cal, t)) for t, x, md in sel]
    assert all(x * c > 0 and abs(c) > 4.0 for _, x, c in checks), checks
    hz_t = sorted(cal)
    hz = fit_period(hz_t, [cal[k] for k in hz_t])
    scale = [x / c for _, x, c in checks]
    mean_scale = sum(scale) / len(scale)
    print(f"stars {len(rows)}, observations {len(OBS)}, outer-moon points {fit['n']}")
    print(f"Galileo: T = {fit['T']:.3f} +- {fit['sT']:.3f} d, R = {fit['R']:.2f} +- {fit['sR']:.2f} min, "
          f"residual s = {fit['s']:.2f} min, phase A {fit['A']:.2f} B {fit['B']:.2f}")
    print(f"Horizons Callisto 16 UT, 7 Jan to 2 Mar: T = {hz['T']:.3f} +- {hz['sT']:.3f} d, R = {hz['R']:.2f} min, "
          f"s = {hz['s']:.3f}")
    print(f"Galileo's minutes over Horizons minutes for the chosen stars: mean {mean_scale:.3f}, "
          f"min {min(scale):.2f}, max {max(scale):.2f}")
    for md in ("01-12", "01-17", "02-15", "03-02"):
        print("sunset", md, f"{sunset_ut(md):.3f} h UT")
    for (md, x, c), t in zip(checks, ts):
        print(f"  {md} t={t:8.3f} Galileo {x:7.2f} Horizons Callisto {c:6.2f}")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        f.write("# Galileo, Sidereus nuncius (1610), in Favaro, Opere III.1 (1892), pp. 81-94, by "
                "data/F7/sidereus-1610/fetch.py; offset_arcmin east of Jupiter (west negative); "
                "t_day from 1610-02-01 0h UT\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["date", "hour", "minute", "ut_hour", "t_day", "side", "offset_arcmin", "worked_out",
                    "outer_moon", "page", "note"])
        w.writerows(rows)
    with open(OUT_FIT, "w", newline="") as f:
        f.write("# Sine fit with free period to Galileo's distances of 9 minutes or more, by "
                "data/F7/sidereus-1610/fetch.py; t_day from 1610-02-01 0h UT; minutes of arc east of Jupiter\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["quantity", "value", "std_error"])
        w.writerows([["period_day", f"{fit['T']:.3f}", f"{fit['sT']:.3f}"], ["A_arcmin", f"{fit['A']:.3f}", ""],
                     ["B_arcmin", f"{fit['B']:.3f}", ""], ["amplitude_arcmin", f"{fit['R']:.3f}", f"{fit['sR']:.3f}"],
                     ["residual_sd_arcmin", f"{fit['s']:.3f}", ""], ["points", fit["n"], ""],
                     ["horizons_period_day", f"{hz['T']:.3f}", f"{hz['sT']:.3f}"],
                     ["horizons_amplitude_arcmin", f"{hz['R']:.3f}", ""],
                     ["scale_galileo_over_horizons", f"{mean_scale:.3f}", ""]])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for p in (OUT, OUT_FIT):
            digest = hashlib.sha256(open(p, "rb").read()).hexdigest()
            f.write(f"{digest}  extract/{os.path.basename(p)}\n")


if __name__ == "__main__":
    main()
