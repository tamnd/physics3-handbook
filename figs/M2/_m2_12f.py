"""M2, Chapter 12, helpers for the lab of two speakers (lab:itf-two-speakers).

The readings of the lab are simulated readings, not a measurement. The model: two small speakers S1 and S2 on one
cable play the same tone F = 2000 Hz, in phase. Their centres are D = 0.50 m apart, S1 on the right at x = +D/2 and
S2 on the left at x = -D/2. Phone B moves along a straight line parallel to S1 S2 at the distance L = 2.00 m, at the
same height H = 0.75 m above grass as the speakers. Air at 20 C, V = 343.0 m/s. Each speaker is a point source of a
spherical wave, amplitude 1/r. The ground gives an echo: an image source at the depth H below the ground for each
speaker, with the reflection factor R_GROUND = 0.3 (real). The positions of the quiet places are the minima of the
amplitude along the line; the record adds a random error of 2 cm (one standard deviation, rounded to 1 cm) to each
position on each side. Positions along the walk line are y, as in eq:itf-hyperbola (the axis x is the perpendicular bisector). Seed 12.
"""

import cmath
import math
import random

F = 2000.0           # Hz
V = 343.0            # m/s, air at 20 C
LAM = V / F          # m
D = 0.50             # m, between the centres of the speakers
L = 2.00             # m, from the line of the speakers to the walk line
H = 0.75             # m, height of the speakers and of phone B above the ground
R_GROUND = 0.3       # amplitude factor of the echo from the grass
SIG_X = 0.02         # m, random error of one position
D_D = 0.005          # m, uncertainty of D
D_L = 0.01           # m, uncertainty of L
K = 2 * math.pi / LAM


def delta(x, d=D, l=L):
    """The path difference r2 - r1 at the position x on the walk line (exact)."""
    return math.hypot(l, x + d / 2) - math.hypot(l, x - d / 2)


def x_of_delta(dl, d=D, l=L):
    """The position x > 0 on the walk line where r2 - r1 = dl (0 < dl < d), by bisection."""
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        if delta(m, d, l) < dl:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def x_far(dl, d=D, l=L):
    """The same position from the far-away rule sin(theta) = dl/d, x = l tan(theta)."""
    return l * math.tan(math.asin(dl / d))


def amplitude(x, echo=R_GROUND):
    """The amplitude of the sum of the two direct waves and their echoes at x (arbitrary units)."""
    s = 0j
    for sx in (-D / 2, D / 2):
        r = math.hypot(L, x - sx)
        s += cmath.exp(1j * K * r) / r
        r2 = math.sqrt(L * L + (x - sx) ** 2 + (2 * H) ** 2)
        s += echo * cmath.exp(1j * K * r2) / r2
    return abs(s)


def minima(echo=R_GROUND, xmax=4.0, step=0.0005):
    """The positions x > 0 of the minima of the amplitude, and the depth there as a fraction of the amplitude at 0."""
    n = int(xmax / step)
    xs = [i * step for i in range(n + 1)]
    a = [amplitude(x, echo) for x in xs]
    out = []
    for i in range(1, n):
        if a[i] < a[i - 1] and a[i] < a[i + 1]:
            out.append((xs[i], a[i] / a[0]))
    return out


QUIET_TRUE = [delta_x for delta_x, _ in minima()]
DEPTHS = [round(dp, 2) for _, dp in minima()]
DEPTHS_FREE = [round(dp, 2) for _, dp in minima(0.0)]
PRED = [x_of_delta((n + 0.5) * LAM) for n in range(3)]
PRED_FAR = [x_far((n + 0.5) * LAM) for n in range(3)]

_rng = random.Random(12)
READ = []
for _n, _x in enumerate(QUIET_TRUE):
    _xl = round(_x + _rng.gauss(0, SIG_X), 2)
    _xr = round(_x + _rng.gauss(0, SIG_X), 2)
    READ.append({"n": _n, "xl": _xl, "xr": _xr, "xm": (_xl + _xr) / 2})
for _r in READ:
    _r["delta"] = delta(_r["xm"])
    _r["q"] = _r["n"] + 0.5


def fit(rows=READ, d=D, l=L):
    """The slope of the best line through the origin of delta against n + 1/2."""
    s1 = sum(delta(r["xm"], d, l) * r["q"] for r in rows)
    s2 = sum(r["q"] ** 2 for r in rows)
    return s1 / s2


LAM_FIT = fit()
D_LAM_D = abs(fit(d=D + D_D) - LAM_FIT)
D_LAM_L = abs(fit(l=L + D_L) - LAM_FIT)
_e = 1e-5
D_LAM_X = 0.0
for _i in range(len(READ)):
    _rows = [dict(r) for r in READ]
    _rows[_i]["xm"] += _e
    D_LAM_X += ((fit(_rows) - LAM_FIT) / _e * SIG_X / math.sqrt(2)) ** 2
D_LAM_X = math.sqrt(D_LAM_X)
D_LAM = math.sqrt(D_LAM_D ** 2 + D_LAM_L ** 2 + D_LAM_X ** 2)

assert len(QUIET_TRUE) == 3
assert READ == [{"n": 0, "xl": 0.33, "xr": 0.37, "xm": 0.35, "delta": READ[0]["delta"], "q": 0.5},
                {"n": 1, "xl": 1.16, "xr": 1.15, "xm": READ[1]["xm"], "delta": READ[1]["delta"], "q": 1.5},
                {"n": 2, "xl": 3.34, "xr": 3.32, "xm": READ[2]["xm"], "delta": READ[2]["delta"], "q": 2.5}]
assert abs(LAM_FIT - 0.1700) < 5e-5
