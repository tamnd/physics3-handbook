"""Q1, Chapter 11, fig:dbw-c60-pattern. The interference of C60 molecules of Arndt and co-workers (Nature 401, 680,
1999; data/Q1/arndt1999), read from their Figure 2. (a) The counts in 50 s against the position of the detector
1.25 m behind the grating of period d = 100 nm, with the model of identical slits: the beam profile of (b), less its
mean wing beyond 20 um, shifted by n L h/(M v d) for the orders n = -4 to 4 with the weights sinc^2(n s0/d), s0 = 38 nm,
and averaged over the velocity distribution v^3 exp(-((v - 166)/92)^2) of the paper (m/s, 60 to 600 in steps of 2);
M = 720.66 u, the mean mass of C60. Only the height and a constant background are fitted, by least squares with the
weights 1/counts. Dashed lines mark the first orders at the most probable speed of the distribution, 222 m/s. The
program checks the fit (height 5.29, background 269, chi-squared 945 for 141 points) and the side maxima of the data
at -28 and +30 um. (b) The counts in 1 s with the grating out of the beam.
"""

import bisect
import math

from _q1_01 import H, M_U, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: counts in 50 s, from 0 to 1400, against the position in micrometres from minus "
       "150 to 150. About 140 dots form a tall central peak of 1240 counts at 0, two side peaks of about 630 "
       "counts near minus 30 and plus 30, and wings that fall slowly to about 250 at the edges. A jagged "
       "curve, the model, follows the central peak and the side peaks. It dips below the dots between 10 and "
       "16 micrometres on both sides. It lies a little below them from 40 to 100 micrometres and a little "
       "above them beyond 100. Dashed vertical lines at minus 31 and plus 31 are labelled n equals minus 1 and "
       "n equals 1. Panel b: counts in 1 s, from 0 to 200, against the position from minus 100 to 100. The "
       "dots form one narrow peak of about 200 counts at 0, about 15 micrometres wide at half height, with a "
       "few counts elsewhere.")

PAT = [(float(r["position_um"]), float(r["counts_50s"])) for r in rows("arndt1999", "pattern")]
BEAM = [(float(r["position_um"]), float(r["counts_1s"])) for r in rows("arndt1999", "beam")]
M, L, D, S0 = 720.66 * M_U, 1.25, 100e-9, 38e-9
WING = sum(y for x, y in BEAM if abs(x) > 20) / sum(1 for x, y in BEAM if abs(x) > 20)
BX = [x for x, _ in BEAM]
BY = [max(y - WING, 0.0) for _, y in BEAM]
VS = [60 + 2 * i for i in range(271)]
FV = [v ** 3 * math.exp(-((v - 166) / 92) ** 2) for v in VS]
FV = [f / sum(FV) for f in FV]
VMP = VS[FV.index(max(FV))]
X1 = L * H / (M * VMP * D) * 1e6


def beam(x):
    if x <= BX[0] or x >= BX[-1]:
        return 0.0
    i = bisect.bisect_right(BX, x)
    t = (x - BX[i - 1]) / (BX[i] - BX[i - 1])
    return BY[i - 1] + t * (BY[i] - BY[i - 1])


def sinc2(z):
    return 1.0 if z == 0 else (math.sin(math.pi * z) / (math.pi * z)) ** 2


def shape(x):
    out = 0.0
    for n in range(-4, 5):
        w = sinc2(n * S0 / D)
        out += w * sum(f * beam(x - n * L * H / (M * v * D) * 1e6) for v, f in zip(VS, FV))
    return out


def fit():
    m = [shape(x) for x, _ in PAT]
    w = [1 / max(y, 1.0) for _, y in PAT]
    s11 = sum(wi * mi * mi for wi, mi in zip(w, m))
    s12 = sum(wi * mi for wi, mi in zip(w, m))
    s22 = sum(w)
    t1 = sum(wi * mi * y for wi, mi, (_, y) in zip(w, m, PAT))
    t2 = sum(wi * y for wi, (_, y) in zip(w, PAT))
    det = s11 * s22 - s12 * s12
    a, c = (t1 * s22 - t2 * s12) / det, (s11 * t2 - s12 * t1) / det
    chi = sum(wi * (y - a * mi - c) ** 2 for wi, mi, (_, y) in zip(w, m, PAT))
    return a, c, chi


A, CB, CHI = fit()
assert len(PAT) == 141 and len(BEAM) == 76 and VMP == 222 and round(X1, 1) == 31.2
assert (round(A, 2), round(CB), round(CHI)) == (5.29, 269, 945), (A, CB, CHI)
SIDE = [max((p for p in PAT if 14 < s * p[0] < 48), key=lambda p: p[1]) for s in (-1, 1)]
assert [p[0] for p in SIDE] == [-28.0, 30.0]


@figure("q1-11-c60-pattern", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def c60_pattern(a, b):
    g = ph.Frame(a, (-150, 150), (0, 1400), box=(0, 0, 2.9, 2.2))
    g.axes("x", "N", "µm", None, xticks=(-150, -100, -50, 0, 50, 100, 150), yticks=(0, 400, 800, 1200),
           grid=False)
    for s in (-1, 1):
        g.curve(([s * X1, s * X1], [0, 1350]), color="muted", width=style.CONSTR, dash="dashed")
    a.text(g(-X1, 1350), r"$n = -1$", pos="left", size="footnotesize", gap=2)
    a.text(g(X1, 1350), r"$n = 1$", pos="right", size="footnotesize", gap=2)
    for x, y in PAT:
        g.point(x, y, color="accent", r=1.3)
    xs = [-150 + i for i in range(301)]
    g.curve((xs, [A * shape(x) + CB for x in xs]), color="ink", width=style.VECTOR)
    a.caption = r"grating in the beam, counts in 50 s"
    h = ph.Frame(b, (-100, 100), (0, 220), box=(0, 0, 2.9, 2.2))
    h.axes("x", "N", "µm", None, xticks=(-100, -50, 0, 50, 100), yticks=(0, 50, 100, 150, 200), grid=False)
    for x, y in BEAM:
        h.point(x, y, color="accent", r=1.3)
    b.caption = r"grating out, counts in 1 s"
