"""M1, Chapter 11, fig:cavendish-wire-means. The analysis of lab:cavendish: the 29 values of the density of the Earth,
relative to water, that Cavendish measured (data/M1/cavendish-1798/extract/densities.csv; Cavendish 1798, Stigler 1977),
in four groups: the first six (the first wire), the last 23 (the stiffer wire), all 29, and all but the lowest value,
4.88. Each row shows the values as grey dots and their mean with one standard uncertainty of the mean, s/sqrt(n), as a
bar. The dashed line is the value of today, 5.513 (3 GM_E / (4 pi G R^3) with the mean radius)."""

import csv
import math
import os

from _m1_11 import G, GM_E, R_MEAN

from phb.figlib import FULL, figure, style

HERE = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(HERE, "..", "..", "data", "M1", "cavendish-1798", "extract", "densities.csv")
with open(CSV) as f:
    ROWS = list(csv.DictReader(f))
VALS = [float(r["density"]) for r in ROWS]
FIRST = [float(r["density"]) for r in ROWS if r["first_wire"] == "1"]
LAST = [float(r["density"]) for r in ROWS if r["first_wire"] == "0"]
LOW = min(VALS)
BUT = list(VALS)
BUT.remove(LOW)


def stats(xs):
    n = len(xs)
    m = sum(xs) / n
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return m, s, s / math.sqrt(n)


def median(xs):
    ys = sorted(xs)
    n = len(ys)
    return ys[n // 2] if n % 2 else (ys[n // 2 - 1] + ys[n // 2]) / 2


GROUPS = [("first 6", FIRST), ("last 23", LAST), ("all 29", VALS), ("all but 4.88", BUT)]
M, S, U = stats(VALS)
M1_, _, U1 = stats(FIRST)
M2_, _, U2 = stats(LAST)
MB, _, UB = stats(BUT)
DIFF, UD = M2_ - M1_, math.hypot(U1, U2)
TODAY = 3 * GM_E / (4 * math.pi * G * R_MEAN ** 3) / 1000
assert len(FIRST) == 6 and len(LAST) == 23 and f"{LOW:.2f}" == "4.88"
assert f"{M:.3f}" == "5.448" and f"{S:.3f}" == "0.221" and f"{U:.3f}" == "0.041"
assert f"{M1_:.3f}" == "5.312" and f"{U1:.3f}" == "0.120" and f"{M2_:.3f}" == "5.483" and f"{U2:.3f}" == "0.040"
assert f"{round(M2_, 3) - round(M1_, 3):.3f}" == "0.171" and f"{UD:.3f}" == "0.126" and f"{DIFF / UD:.1f}" == "1.4"
assert f"{(M - LOW) / S:.1f}" == "2.6" and f"{MB:.3f}" == "5.468" and f"{UB:.3f}" == "0.037"
assert f"{median(VALS):.2f}" == "5.46" and f"{median(BUT):.3f}" == "5.465" and f"{TODAY:.3f}" == "5.513"

ALT = ("Four rows of grey dots on a scale of density from 4.8 to 6.0 times that of water, each with a coloured bar for "
       "the mean and its uncertainty. The first 6 values: 5.312 plus or minus 0.120. The last 23: 5.483 plus or minus "
       "0.040. All 29: 5.448 plus or minus 0.041. All but 4.88: 5.468 plus or minus 0.037. A dashed line marks the "
       "value of today, 5.513.")

X0, X1 = 4.8, 6.0
K = 3.2 / (X1 - X0)            # drawing units per unit of density


def X(v):
    return (v - X0) * K


@figure("m1-11-cavendish-wire-means", size=(FULL, 2.2), alt=ALT)
def means(c):
    n = len(GROUPS)
    for i, (name, xs) in enumerate(GROUPS):
        y = 0.55 * (n - 1 - i) + 0.4
        c.text((-0.15, y), name, pos="left", size="small")
        seen = {}
        for v in xs:
            k = seen.get(v, 0)
            seen[v] = k + 1
            c.point((X(v), y + 0.09 + 0.07 * k), color="muted", r=1.6)
        m, _, u = stats(xs)
        c.segment((X(m - u), y - 0.08), (X(m + u), y - 0.08), color="accent", width=style.CURVE)
        for e in (m - u, m + u):
            c.segment((X(e), y - 0.14), (X(e), y - 0.02), color="accent", width=style.VECTOR)
        c.point((X(m), y - 0.08), color="accent", r=2.4)
        c.label((X(X1) + 0.1, y), rf"{m:.3f} \pm {u:.3f}", pos="right", size="small")
    top = 0.55 * (n - 1) + 0.4 + 0.35
    c.path([(X(TODAY), 0.05), (X(TODAY), top)], color="ink", width=style.VECTOR, dash="dashed")
    c.label((X(TODAY), top), r"\text{today } 5.513", pos="above", size="small", gap=2)
    c.path([(0, 0), (X(X1) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for v in (4.8, 5.0, 5.2, 5.4, 5.6, 5.8, 6.0):
        c.tick((X(v), 0), (0, 1))
        c.label((X(v), 0), f"{v:.1f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X(5.4), -0.3), r"\rho/\rho_\text{water}", pos="below", size="small", gap=2)
