"""A1, Chapter 12, fig:bbg-box. Radiation in a box that grows to twice its size. The curves are lambda B_lambda, the
power of a black body per unit of log lambda (from the Planck law, eq. of A1 Chapter 5, with the SI constants of
2019), on a log scale of the wavelength from 0.3 to 20 um, relative to the peak of the curve at 3000 K (about the
temperature of the gas when the universe became clear). When the box doubles, every wavelength doubles and the
radiation is a black body at 1500 K: the curve moves right by a factor 2 and drops by 2^4 = 16 (lambda B_lambda goes
as T^4 at a fixed lambda T). The dashed copy is the 1500 K curve times 16: it has the shape of the 3000 K curve,
moved right by 2.

Numbers checked below: lambda B_lambda peaks at lambda T = hc / (3.92069 k) = 3670 um K (x = 3.92069 is the root of
4 (1 - e^-x) = x), so at 1.2234 um for 3000 K and 2.4467 um for 1500 K; 16 lambda B_lambda(2 lambda, T / 2) =
lambda B_lambda(lambda, T) at every lambda.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_12 as s

T1, T2 = 3000.0, 1500.0


def root() -> float:
    lo, hi = 3.0, 5.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 4 * (1 - math.exp(-mid)) > mid else (lo, mid)
    return (lo + hi) / 2


X4 = root()
assert abs(X4 - 3.92069) < 1e-5, X4


def peak_um(t: float) -> float:
    return s.H_SI * s.C_SI / (X4 * s.K_SI * t) * 1e6


assert abs(peak_um(T1) - 1.2234) < 1e-3 and abs(peak_um(T2) - 2.4467) < 1e-3, (peak_um(T1), peak_um(T2))


def lb(x: float, t: float) -> float:
    """lambda B_lambda at the wavelength 10^x um, relative to the peak at 3000 K."""
    lam = 10 ** x * 1e-6
    return float(lam * s.planck_lambda(lam, t)) / NORM


lp = peak_um(T1) * 1e-6
NORM = float(lp * s.planck_lambda(lp, T1))
assert abs(lb(math.log10(peak_um(T2)), T2) - 1 / 16) < 1e-9
for x in np.linspace(-0.5, 1.0, 16):
    assert abs(16 * lb(x + math.log10(2), T2) - lb(x, T1)) < 1e-9

XR, YR = (math.log10(0.3), math.log10(20)), (0.0, 1.15)
X1, X2 = math.log10(peak_um(T1)), math.log10(peak_um(T2))

ALT = ("A graph of the power of thermal radiation per step in log wavelength, relative to its peak at 3000 K, "
       "against the wavelength on a log scale from 0.3 to 20 micrometres. A tall humped curve for 3000 K peaks at "
       "1.2 micrometres. A low curve for 1500 K, sixteen times lower, peaks at 2.4 micrometres. A dashed curve, the "
       "1500 K curve made sixteen times taller, has the same shape as the 3000 K curve, moved to the right; an arrow "
       "between the two peaks says that the wavelength doubles.")


@figure("a1-12-box", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def box(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 7.0, 3.6))
    ticks = [0.5, 1, 2, 5, 10]
    f.axes(r"\lambda\;(\mu\mathrm{m})", r"\lambda B_\lambda", "", "", xticks=[math.log10(v) for v in ticks],
           xticklabels=["0.5", "1", "2", "5", "10"], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"])
    f.curve(lambda x: lb(x, T1), XR[0], XR[1], color="series1", n=400)
    f.curve(lambda x: lb(x, T2), XR[0], XR[1], color="series2", n=400)
    f.curve(lambda x: 16 * lb(x, T2), XR[0], XR[1], color="series2", dash="dashed", width=style.VECTOR, n=400)
    f.point(X1, 1.0, color="series1")
    f.point(X2, 1.0, color="series2")
    f.point(X2, 1 / 16, color="series2")
    c.arrow(f(X1, 1.07), f(X2, 1.07), color="ink")
    c.label(f((X1 + X2) / 2, 1.07), r"\lambda\times 2", pos="above", size="footnotesize")
    c.label(f(X1 - 0.08, 0.93), r"3000\ \mathrm{K}", pos="left", color="series1")
    c.label(f(X2 + 0.1, 0.9), r"1500\ \mathrm{K}\times 16", pos="right", color="series2")
    c.label(f(math.log10(1.3), 0.14), r"1500\ \mathrm{K}", pos="right", color="series2")
