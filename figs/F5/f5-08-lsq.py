"""F5, Chapter 8, fig:lin-lsq. Polynomial fits to the FIRAS spectrum by QR and by the normal equations.

(a) The residuals (data less curve, over sigma) of the 43 points for the fits of degree 12 in the powers of nu, as
Example_firas of lsq_test.go (design, qr_solve and normal_equations of _f5_08): dots for QR, chi-square 39.87, the
exact value; hollow circles for the normal equations, chi-square 44.05. The residuals run from -2.6 to 2.3, and
the two residuals of a point differ by up to 0.66. (b) For
the powers of x = (nu - 11.8)/9.53 and the degrees 1 to 16, the digits of the coefficients lost against the exact
fit in fractions, 16 + log10 of the largest error over the largest exact coefficient, against log10 kappa_inf(R),
from 0.47 to 6.17. Dots for QR, from 0.6 to 6.1 digits, near the line of slope 1; hollow circles for the normal
equations, from 0.4 to 11.3, near the line of slope 2.
"""

import csv
import math
from fractions import Fraction

from _f5_08 import ROOT, cond, design, mat_vec, normal_equations, qr_solve, read_firas

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NU, INT, SIG = read_firas()
MID, HALF = (NU[0] + NU[-1]) / 2, (NU[-1] - NU[0]) / 2
X = [(t - MID) / HALF for t in NU]
with open(ROOT / "data/A1/cobe-firas/extract/firas-monopole.csv", newline="") as fh:
    RAW = [r for r in csv.reader(line for line in fh if not line.startswith("#"))][1:]


def exact_fit(p, scaled):
    """The coefficients of the exact fit of degree p, from the normal equations in fractions, as exactFit."""
    lo, hi = Fraction(RAW[0][0]), Fraction(RAW[-1][0])
    mid, half = (lo + hi) / 2, (hi - lo) / 2
    n = p + 1
    g, h = [[Fraction(0)] * n for _ in range(n)], [Fraction(0)] * n
    for r in RAW:
        x = (Fraction(r[0]) - mid) / half if scaled else Fraction(r[0])
        w = 1 / Fraction(r[3]) ** 2
        pw = [Fraction(1)]
        for _ in range(2 * n - 2):
            pw.append(pw[-1] * x)
        y = Fraction(r[1])
        for j in range(n):
            for k in range(n):
                g[j][k] += w * pw[j + k]
            h[j] += w * pw[j] * y
    for k in range(n):
        for i in range(k + 1, n):
            f = g[i][k] / g[k][k]
            for j in range(k, n):
                g[i][j] -= f * g[k][j]
            h[i] -= f * h[k]
    c = [Fraction(0)] * n
    for i in range(n - 1, -1, -1):
        c[i] = (h[i] - sum(g[i][j] * c[j] for j in range(i + 1, n))) / g[i][i]
    return c


def lost(c, exact):
    """16 + log10 of the largest error over the largest exact coefficient, as lost of lsq_test.go."""
    e = max(abs(float(Fraction(v) - x)) for v, x in zip(c, exact))
    m = max(abs(float(x)) for x in exact)
    return 16 + math.log10(e / m)


def chi2(a, b, c):
    s = 0.0
    for v, w in zip(mat_vec(a, c), b):
        s += (v - w) * (v - w)
    return s


A12, B12 = design(NU, INT, SIG, 12)
CQ, _ = qr_solve(A12, B12)
CN = normal_equations(A12, B12)
RQ = [w - v for v, w in zip(mat_vec(A12, CQ), B12)]
RN = [w - v for v, w in zip(mat_vec(A12, CN), B12)]
assert f"{chi2(A12, B12, CQ):.2f}" == "39.87" and f"{chi2(A12, B12, CN):.2f}" == "44.05"
assert f"{min(RQ + RN):.1f}" == "-2.6" and f"{max(RQ + RN):.1f}" == "2.3"

assert f"{max(abs(q - n) for q, n in zip(RQ, RN)):.2f}" == "0.66"

# In the powers of nu at degree 16: the column of nu^16 against the column of 1, and log10 kappa_inf(R) once the
# columns are scaled to length 1, which matches the 12.5 digits that QR loses there.
A16, B16 = design(NU, INT, SIG, 16)
LEN = [math.sqrt(sum(row[j] ** 2 for row in A16)) for j in range(17)]
SCALED = math.log10(cond(qr_solve([[row[j] / LEN[j] for j in range(17)] for row in A16], B16)[1]))
assert f"{math.log10(LEN[16] / LEN[0]):.1f}" == "19.8" and f"{SCALED:.1f}" == "12.5"

ROWS = []
for p in range(1, 17):
    a, b = design(X, INT, SIG, p)
    cq, r = qr_solve(a, b)
    ex = exact_fit(p, True)
    ROWS.append((p, math.log10(cond(r)), lost(cq, ex), lost(normal_equations(a, b), ex)))
EVEN = [(f"{10 ** k:.1e}", f"{q:.1f}", f"{n:.1f}") for p, k, q, n in ROWS if p >= 6 and p % 2 == 0]
assert EVEN == [("2.4e+02", "1.6", "3.9"), ("1.4e+03", "2.1", "5.2"), ("7.0e+03", "2.7", "6.4"),
                ("4.2e+04", "3.6", "7.9"), ("2.5e+05", "4.2", "9.7"), ("1.5e+06", "6.1", "11.3")]
assert f"{ROWS[0][1]:.2f}" == "0.47" and f"{ROWS[-1][1]:.2f}" == "6.17"
assert f"{min(q for _, _, q, _ in ROWS):.1f}" == "0.6" and f"{min(n for *_, n in ROWS):.1f}" == "0.4"

ALT = ("Two plots side by side. Left, residual over sigma, from -3 to 3, against nu in per cm, from 0 to 22, with "
       "a thin grey line at 0. Two lines of text at the top read dots: QR and circles: normal equations. Over each "
       "of 43 values of nu there is a dot and a hollow circle, scattered between about -2.6 and 2.3; the two marks "
       "of a pair are close, at most about 0.7 apart. Right, digits lost, from 0 to 13, against log10 kappa, from "
       "0 to 6.5. From the origin a grey line of slope 1, labelled log10 kappa, and a dashed grey line of slope 2, "
       "labelled 2 log10 kappa, rise to the right. Sixteen dots, labelled dots: QR, lie near or below the slope 1 "
       "line and reach about 6 at the right. Sixteen hollow circles, labelled circles: normal, lie below the slope "
       "2 line and reach about 11.3.")


@figure("f5-08-lsq", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lsq_fig(a, b):
    g = ph.Frame(a, (0, 22.5), (-3, 4.2), box=(0, 0, 2.3, 1.8))
    g.axes("\\nu", "\\text{residual}/\\sigma", "cm^{-1}", "", xticks=[0, 5, 10, 15, 20],
           yticks=[-3, -2, -1, 0, 1, 2, 3], grid=False, xat=-3)
    a.segment(g(0, 0), g(22.5, 0), color="muted", width=style.CTRL)
    for t, q, n in zip(NU, RQ, RN):
        g.point(t, n, hollow=True, r=1.9)
        g.point(t, q, r=1.5)
    a.text(g(0.6, 3.8), "dots: QR", pos="right")
    a.text(g(0.6, 3.1), "circles: normal equations", pos="right")
    a.caption = "the residuals"
    h = ph.Frame(b, (0, 6.5), (0, 13), box=(0, 0, 2.3, 1.8))
    h.axes("\\log_{10}\\kappa_\\infty", "\\text{digits lost}", "", "", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[0, 4, 8, 12], grid=False)
    b.segment(h(0, 0), h(6.5, 6.5), color="muted", width=style.CTRL)
    b.segment(h(0, 0), h(6.5, 13), color="muted", width=style.CTRL, dash="dashed")
    for _, k, q, n in ROWS:
        h.point(k, n, hollow=True, r=1.9)
        h.point(k, q, r=1.7)
    b.label(h(6.5, 6.5), "\\log_{10}\\kappa", pos="right", color="mutedtext")
    b.label(h(6.5, 13), "2\\log_{10}\\kappa", pos="right", color="mutedtext")
    b.text(h(4.6, 2.2), "dots: QR", pos="right")
    b.text(h(0.2, 12.2), "circles: normal", pos="right")
    b.caption = "the digits lost"
