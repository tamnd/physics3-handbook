"""F1, Chapter 9: the shared numbers, data and fits of the figures of power laws in data.

The earthquakes come from data/F1/usgs-comcat (ComCat, five years 2019 to 2023, magnitude 4.0 or more), the orbits
from data/F1/nasa-planets and the five mammals from data/F1/mammal-bmr. The fits by least squares are computed here,
with asserts against the numbers of the text. The three laws of the figure of one decade and four decades are made up
for the figure, as the text says.
"""

from __future__ import annotations

import csv
import math
import os

from _f1_04 import fit, orbit

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F1")
T95_3 = 3.182                     # Student's t for 3 degrees of freedom, 95 % two-sided


def lg(x: float) -> float:
    return math.log10(x)


def _rows(path):
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


# ------------------------------------------------------------------------------------------ two points: Kepler
EARTH, NEPTUNE = orbit("Earth"), orbit("Neptune")                    # (a in m, T in s)
DLA, DLT = lg(NEPTUNE[0] / EARTH[0]), lg(NEPTUNE[1] / EARTH[1])
SLOPE2 = DLT / DLA
assert abs(DLA - 1.4797) < 5e-5 and abs(DLT - 2.2142) < 5e-5 and abs(SLOPE2 - 1.4963) < 5e-5

# ------------------------------------------------------------------------------------------ five mammals
_BMR = {r["species"]: r for r in _rows(os.path.join(DATA, "mammal-bmr", "extract", "bmr.csv"))}
FIVE = [(name, float(_BMR[sp]["body_mass_g"]) / 1000, float(_BMR[sp]["metabolic_rate_W"]))
        for name, sp in (("mouse", "Mus musculus"), ("rat", "Rattus norvegicus"), ("rabbit", "Oryctolagus cuniculus"),
                         ("person", "Homo sapiens"), ("cow", "Bos taurus"))]              # (name, kg, W)
FX = [lg(m) for _, m, _ in FIVE]
FY = [lg(p) for *_, p in FIVE]
F_B, F_UB, F_A, F_UA = fit(FX, FY)
F_MX = sum(FX) / 5
F_SXX = sum((x - F_MX) ** 2 for x in FX)
F_RES = [y - F_A - F_B * x for x, y in zip(FX, FY)]
F_S = math.sqrt(sum(r * r for r in F_RES) / 3)
assert abs(F_B - 0.7088) < 5e-5 and abs(F_UB - 0.0102) < 5e-5 and abs(F_A - 0.6458) < 5e-5
assert abs(F_UA - 0.0168) < 5e-5 and abs(F_S - 0.0360) < 5e-5 and abs(F_SXX - 12.4317) < 5e-5
assert [round(r, 4) for r in F_RES] == [0.0237, -0.0135, -0.0151, -0.0356, 0.0405]


def band(x: float) -> float:
    """The half width of the 95 % band of the fitted line of the five mammals at log10 m = x."""
    return T95_3 * F_S * math.sqrt(1 / 5 + (x - F_MX) ** 2 / F_SXX)


WHALE = 136000.0                                                     # kg, the blue whale of Chapter 8
assert abs(band(lg(WHALE)) - 0.160) < 5e-4

# ------------------------------------------------------------------------------------------ three laws
def law_power(x):
    return x ** -1.1


def law_lognormal(x):
    """A log-normal density with sigma = 3, scaled to 1 at x = 1."""
    return math.exp(-(math.log(x) ** 2) / 18) / x


def law_cutoff(x):
    """A power law with an exponential cut-off at 50, scaled to 1 at x = 1."""
    return math.exp(-(x - 1) / 50) / x


assert [round(f(10), 4) for f in (law_power, law_lognormal, law_cutoff)] == [0.0794, 0.0745, 0.0835]
assert [round(f(100) * 1e5) for f in (law_power, law_lognormal, law_cutoff)] == [631, 308, 138]

# ------------------------------------------------------------------------------------------ earthquakes
YEARS = 5
_CNT = _rows(os.path.join(DATA, "usgs-comcat", "extract", "counts.csv"))
COUNT = {round(float(r["magnitude"]) * 10): sum(int(r[str(y)]) for y in range(2019, 2024)) for r in _CNT}
M5 = [(r["time_utc"], float(r["latitude_deg"]), float(r["longitude_deg"]), float(r["magnitude"]),
       r["magnitude_type"].lower()) for r in _rows(os.path.join(DATA, "usgs-comcat", "extract", "m5.csv"))]
assert sum(COUNT.values()) == 76783 and len(M5) == 8840 and max(k for k, v in COUNT.items() if v) == 82


def cum(m: float) -> int:
    """The number of earthquakes of magnitude m or more in the five years."""
    return sum(v for k, v in COUNT.items() if k >= round(m * 10))


assert [cum(m) for m in (5, 5.5, 6, 7, 8)] == [8840, 2377, 697, 68, 4]
assert max(COUNT, key=COUNT.get) == 44 and COUNT[44] == 10748
GR_M = [k / 10 for k in range(55, 76)]                               # the fit runs over 5.5 to 7.5
GR_B, GR_UB, GR_A, GR_UA = fit(GR_M, [lg(cum(m) / YEARS) for m in GR_M])
GR_B = -GR_B                                                         # log10 N = a - b M


def gr(m: float) -> float:
    """The fitted number of earthquakes of magnitude m or more in one year."""
    return 10 ** (GR_A - GR_B * m)


assert abs(GR_B - 1.0297) < 5e-5 and abs(GR_UB - 0.0073) < 5e-5 and abs(GR_A - 8.3237) < 5e-5
assert abs(gr(8) - 1.22) < 5e-3 and abs(gr(7) - 13.06) < 5e-3 and abs(gr(5) - 1497) < 1


def moment_share(lo: float, hi: float) -> float:
    """The share of moment magnitudes (types mw...) among the earthquakes from lo to hi."""
    sel = [t for _, _, _, m, t in M5 if lo - 1e-9 <= m < hi - 1e-9]
    return sum(t.startswith("mw") for t in sel) / len(sel)


assert round(moment_share(5.0, 5.5), 2) == 0.52 and round(moment_share(5.5, 9), 2) == 0.94

M6 = [(lon, lat, m) for _, lat, lon, m, _ in M5 if m >= 6.0]
assert len(M6) == 697
BIG = sorted((m, t[:10]) for t, _, _, m, _ in M5 if m >= 8.0)
_YC = {y: {round(float(r["magnitude"]) * 10): int(r[str(y)]) for r in _CNT} for y in range(2019, 2024)}


def year_b(y: int):
    """b and its uncertainty from least squares on the cumulative counts of one year, 5.5 to 7.0."""
    ms = [k / 10 for k in range(55, 71)]
    b, ub, _, _ = fit(ms, [lg(sum(v for k, v in _YC[y].items() if k >= round(m * 10))) for m in ms])
    return -b, ub


YEAR_B = {y: year_b(y) for y in range(2019, 2024)}
assert [round(b, 2) for b, _ in YEAR_B.values()] == [1.13, 1.11, 0.99, 1.01, 0.94]
assert [round(u, 2) for _, u in YEAR_B.values()] == [0.02, 0.01, 0.03, 0.02, 0.02]
_YB = [b for b, _ in YEAR_B.values()]
YEAR_SD = math.sqrt(sum((b - sum(_YB) / 5) ** 2 for b in _YB) / 4)
assert round(YEAR_SD, 2) == 0.08 and round(sorted(u for _, u in YEAR_B.values())[2], 3) == 0.017

# ------------------------------------------------------------------------------------------ the coastline of Britain
R_EARTH = 6371.0                                                     # km, the mean radius
LON0 = -2.0                                                          # degrees, the central meridian of the map


def project(lon: float, lat: float):
    """A transverse Mercator map of a sphere about the meridian LON0, in km (x to the east, y to the north)."""
    lam, phi = math.radians(lon - LON0), math.radians(lat)
    b = math.cos(phi) * math.sin(lam)
    return R_EARTH * math.atanh(b), R_EARTH * math.atan2(math.tan(phi), math.cos(lam))


GB = [project(float(r["longitude_deg"]), float(r["latitude_deg"]))
      for r in _rows(os.path.join(DATA, "coastline-gb", "extract", "gb.csv"))]
assert len(GB) == 3707 and GB[0] == GB[-1]
GB_LEN = sum(math.dist(p, q) for p, q in zip(GB, GB[1:]))
assert abs(GB_LEN - 7320.2) < 0.1


def divider(pts, g: float):
    """Walk dividers of opening g along the line pts. Returns the corners and the length: the number of whole steps
    times g plus the last part to the end."""
    cur, i, corners = pts[0], 0, [pts[0]]
    while True:
        while i < len(pts) - 1 and math.dist(pts[i + 1], cur) < g:
            i += 1
        if i == len(pts) - 1:
            return corners, (len(corners) - 1) * g + math.dist(pts[-1], cur)
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        dx, dy, fx, fy = bx - ax, by - ay, ax - cur[0], ay - cur[1]
        qa, qb, qc = dx * dx + dy * dy, 2 * (fx * dx + fy * dy), fx * fx + fy * fy - g * g
        t = (-qb + math.sqrt(max(qb * qb - 4 * qa * qc, 0.0))) / (2 * qa)
        cur = (ax + t * dx, ay + t * dy)
        corners.append(cur)


RULERS = [10, 20, 40, 80, 160]                                       # km
WALK = {g: divider(GB, g) for g in RULERS}
WALK_L = {g: w[1] for g, w in WALK.items()}
assert [round(WALK_L[g]) for g in RULERS] == [5410, 4608, 3925, 3076, 2564]
assert [len(WALK[g][0]) - 1 for g in RULERS] == [540, 230, 98, 38, 16]
CL_B, CL_UB, CL_A, CL_UA = fit([lg(g) for g in RULERS], [lg(WALK_L[g]) for g in RULERS])
CL_D = 1 - CL_B                                                      # L(G) = M G^(1 - D_f)
assert abs(CL_D - 1.2737) < 5e-5 and abs(CL_UB - 0.0125) < 5e-5


def densify(pts, step: float = 0.2):
    """Points along the line pts, at most step km apart, for the count of boxes."""
    out = []
    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
        m = max(1, int(math.dist((ax, ay), (bx, by)) / step) + 1)
        out += [(ax + (bx - ax) * j / m, ay + (by - ay) * j / m) for j in range(m)]
    return out + [pts[-1]]


GB_DENSE = densify(GB)
GB_X0 = min(x for x, _ in GB)
GB_Y0 = min(y for _, y in GB)


def boxes(eps: float):
    """The set of boxes of side eps (km), on a grid from the south-west corner of the island, that the coast touches."""
    return {(int((x - GB_X0) // eps), int((y - GB_Y0) // eps)) for x, y in GB_DENSE}


BOX_EPS = [10, 20, 40, 80, 160]                                      # km
BOX_N = {e: len(boxes(e)) for e in BOX_EPS}
BX_B, BX_UB, _, _ = fit([lg(e) for e in BOX_EPS], [lg(BOX_N[e]) for e in BOX_EPS])
BOX_D = -BX_B                                                        # N(eps) proportional to eps^(-D_f)
assert [BOX_N[e] for e in BOX_EPS] == [677, 293, 134, 53, 21]
assert abs(BOX_D - 1.2488) < 5e-5 and abs(BX_UB - 0.0255) < 5e-5

# ------------------------------------------------------------------------------------------ the Koch curve
KOCH_D = math.log(4) / math.log(3)
assert round(KOCH_D, 4) == 1.2619

# ------------------------------------------------------------------------------------------ tails: simulated samples
import random                                                        # noqa: E402

TRUE_A = 2.5                                                         # the exponent of the density of the samples
XMIN = 1.0


def tail_sample(rng: random.Random, n: int):
    """n simulated values from the density proportional to x^(-TRUE_A) above XMIN (the inverse of the tail)."""
    return [XMIN * (1 - rng.random()) ** (-1 / (TRUE_A - 1)) for _ in range(n)]


def mle(xs):
    """The maximum-likelihood exponent of the density and its standard uncertainty (Clauset and colleagues)."""
    a = 1 + len(xs) / sum(math.log(x / XMIN) for x in xs)
    return a, (a - 1) / math.sqrt(len(xs))


def hist_lin(xs, w: float = 1.0):
    """Least squares on the log of a histogram with bins of width w, empty bins left out. Returns the exponent of
    the density and the (centre, density) of the bins."""
    k = {}
    for x in xs:
        i = int((x - XMIN) // w)
        k[i] = k.get(i, 0) + 1
    pts = sorted((XMIN + (i + 0.5) * w, c / (len(xs) * w)) for i, c in k.items())
    b, *_ = fit([lg(x) for x, _ in pts], [lg(p) for _, p in pts])
    return -b, pts


def hist_log(xs, f: float = 2 ** 0.5):
    """The same with bins that grow by the factor f, each count divided by the width of its bin."""
    k = {}
    for x in xs:
        i = int(math.log(x / XMIN) / math.log(f))
        k[i] = k.get(i, 0) + 1
    pts = sorted((XMIN * f ** (i + 0.5), c / (len(xs) * XMIN * (f ** (i + 1) - f ** i))) for i, c in k.items())
    b, *_ = fit([lg(x) for x, _ in pts], [lg(p) for _, p in pts])
    return -b, pts


ONE = tail_sample(random.Random(2009), 1000)                         # the sample of the figures
ONE_LIN, ONE_LOG, ONE_MLE = hist_lin(ONE), hist_log(ONE), mle(ONE)
FIFTY = tail_sample(random.Random(50), 50)                           # the sample of the worked example
FIFTY_S = sum(math.log(x / XMIN) for x in FIFTY)
_rng = random.Random(100)
HUNDRED = []                                                         # 100 samples of 1000: (linear bins, log bins, mle)
for _ in range(100):
    xs = tail_sample(_rng, 1000)
    HUNDRED.append((hist_lin(xs)[0], hist_log(xs)[0], mle(xs)[0]))
assert round(ONE_LIN[0], 2) == 1.66 and len(ONE_LIN[1]) == 28 and round(ONE_LOG[0], 2) == 2.38 and len(ONE_LOG[1]) == 13
assert round(ONE_MLE[0], 2) == 2.47 and round(ONE_MLE[1], 3) == 0.047
assert round(FIFTY_S, 2) == 40.46 and round(mle(FIFTY)[0], 2) == 2.24 and round(mle(FIFTY)[1], 2) == 0.17
H_MEAN = [sum(t[j] for t in HUNDRED) / 100 for j in range(3)]
H_SD = [math.sqrt(sum((t[j] - H_MEAN[j]) ** 2 for t in HUNDRED) / 99) for j in range(3)]
assert [round(v, 2) for v in H_MEAN] == [1.51, 2.34, 2.51] and [round(v, 2) for v in H_SD] == [0.27, 0.16, 0.05]

# ------------------------------------------------------------------------------------------ the b-value by likelihood
LOG10E = math.log10(math.e)


def b_mle(mc: float, counts=None):
    """Aki's estimate of b from the earthquakes of magnitude mc or more, magnitudes in bins of 0.1: the number, the
    mean magnitude, b and its standard uncertainty b/sqrt(n)."""
    counts = COUNT if counts is None else counts
    sel = [(k / 10, v) for k, v in counts.items() if k >= round(mc * 10)]
    n = sum(v for _, v in sel)
    mean = sum(m * v for m, v in sel) / n
    b = LOG10E / (mean - (mc - 0.05))
    return n, mean, b, b / math.sqrt(n)


B55 = b_mle(5.5)
assert B55[0] == 2377 and abs(B55[1] - 5.8592) < 5e-5 and abs(B55[2] - 1.0615) < 5e-5 and abs(B55[3] - 0.0218) < 5e-5
B_CUT = {k / 10: b_mle(k / 10) for k in range(40, 71)}
YEAR_BM = {y: b_mle(5.5, _YC[y])[2:] for y in range(2019, 2024)}
assert [round(b, 2) for b, _ in YEAR_BM.values()] == [1.03, 1.07, 1.08, 1.09, 1.04]
_YM = [b for b, _ in YEAR_BM.values()]
YEAR_SDM = math.sqrt(sum((b - sum(_YM) / 5) ** 2 for b in _YM) / 4)
assert round(YEAR_SDM, 3) == 0.027

# ------------------------------------------------------------------------------------------ the lab: simulated readings
SHEET_G = 0.210 * 0.297 * 80                                         # g, one sheet of A4 paper of 80 g/m^2
LAB_FRAC = [1 / 16, 1 / 8, 1 / 4, 1 / 2, 1]
LAB_DF = 2.5                                                         # the exponent of the simulation
_lr = random.Random(1987)
LAB = [(fr * SHEET_G, 60.0 * fr ** (1 / LAB_DF) * math.exp(_lr.gauss(0, 0.05)))   # (mass in g, diameter in mm)
       for fr in LAB_FRAC for _ in range(3)]
LAB_S, LAB_US, LAB_K, _ = fit([lg(m) for m, _ in LAB], [lg(d) for _, d in LAB])   # lg d = k + s lg m
LAB_D = 1 / LAB_S
LAB_UD = LAB_US / LAB_S ** 2
assert round(SHEET_G, 2) == 4.99 and abs(LAB_S - 0.4122) < 5e-5 and abs(LAB_US - 0.0145) < 5e-5
assert round(LAB_D, 2) == 2.43 and round(LAB_UD, 2) == 0.09

# ------------------------------------------------------------------------------------------ the boxes of an exercise
def exr_curve(t: float):
    """A made-up wavy line across the unit square, for the count of boxes of an exercise."""
    return t, (0.5 + 0.2 * math.sin(2 * math.pi * 1.3 * t) + 0.08 * math.sin(2 * math.pi * 4.7 * t + 1)
               + 0.04 * math.sin(2 * math.pi * 11 * t + 2))


EXR_PTS = [exr_curve(i / 20000) for i in range(20001)]
EXR_BOX = {n: sorted({(min(int(x * n), n - 1), int(y * n)) for x, y in EXR_PTS}) for n in (8, 16)}
assert [len(EXR_BOX[n]) for n in (8, 16)] == [23, 46]
