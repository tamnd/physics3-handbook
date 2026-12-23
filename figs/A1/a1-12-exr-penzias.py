"""A1, Chapter 12, exr:bbg-penzias. The Planck law B_lambda of the cosmic microwave background, T0 = 2.7255 K
(fixsen2009), on log scales from 0.1 mm to 30 cm, relative to its value at the peak, with dots at the peak and at
the wavelength of Penzias and Wilson, 7.35 cm (penzias1965). The exercise asks for the ratio of the two, so the
figure does not print it; the reader can read it off the scale only roughly.

B_lambda = 2 h c^2 / lambda^5 / (exp(hc / (lambda k T)) - 1) (eq:spc-planck, planck_lambda in _a1_12.py). The peak is
at lambda_max = b / T with Wien's constant b = 2.897771955e-3 m K (CODATA 2018): 1.063 mm. At 7.35 cm,
hc / (lambda k T) = 0.072, far into the Rayleigh-Jeans tail, where B_lambda falls as lambda^-4.

No band for the absorption of the air: the figure is about the shape of the curve, and a sourced band would need a
model of the atmosphere for one site and one amount of water vapour.

Numbers checked below: lambda_max = 1.0632 mm, and it is the maximum of the curve; the ratio at 7.35 cm, 1.21e-6
(not drawn as a number); hc / (lambda k T) = 0.0718 at 7.35 cm; the slope -4 in the tail.
"""

import math

import numpy as np
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

import _a1_12 as s

T = s.T0
WIEN = 2.897771955e-3
LMAX = WIEN / T
assert abs(LMAX * 1e3 - 1.0632) < 0.0005, LMAX
_grid = np.logspace(-4, math.log10(0.3), 20001)
assert abs(_grid[np.argmax(s.planck_lambda(_grid, T))] / LMAX - 1) < 0.001
L_PW = 0.0735
BMAX = float(s.planck_lambda(LMAX, T))
RATIO = float(s.planck_lambda(L_PW, T)) / BMAX
assert abs(RATIO - 1.21e-6) < 0.01e-6, RATIO
assert abs(s.H_SI * s.C_SI / (L_PW * s.K_SI * T) - 0.0718) < 0.0005
_slope = math.log10(float(s.planck_lambda(0.3, T) / s.planck_lambda(0.15, T))) / math.log10(2)
assert abs(_slope + 4) < 0.05, _slope


def rel(x: float) -> float:
    """log10 of B_lambda / B_max at the wavelength 10^x m."""
    return math.log10(float(s.planck_lambda(10 ** x, T)) / BMAX)


XR, YR = (-4.0, math.log10(0.3)), (-9.0, 0.6)
X0 = -4.0
while rel(X0) < YR[0]:
    X0 += 0.001

ALT = ("A graph on log scales of the brightness of the cosmic microwave background at each wavelength, relative to "
       "its peak, against the wavelength from 0.1 millimetre to 30 centimetres. The curve rises steeply from "
       "the left, peaks at a dot at 1.063 millimetres, and then falls along a straight line in the long-wavelength "
       "tail. A second dot on the tail marks 7.35 centimetres, the wavelength of Penzias and Wilson, far below the "
       "peak.")


@figure("a1-12-exr-penzias", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def penzias(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 7.0, 3.4))
    f.axes(r"\lambda", r"B_\lambda / B_{\lambda,\mathrm{max}}", "", "", xticks=[-4, -3, -2, -1],
           xticklabels=[r"0.1\ \mathrm{mm}", r"1\ \mathrm{mm}", r"1\ \mathrm{cm}", r"10\ \mathrm{cm}"],
           yticks=[-9, -6, -3, 0], yticklabels=[r"10^{-9}", r"10^{-6}", r"10^{-3}", "1"])
    f.curve(rel, X0, XR[1], color="accent", n=500)
    xm, xp = math.log10(LMAX), math.log10(L_PW)
    f.point(xm, 0.0, color="ink")
    f.point(xp, rel(xp), color="ink")
    c.label(f(xm, 0.0) + (0.12, 0.02), r"\text{peak}\ 1.063\ \mathrm{mm}", pos="right", size="footnotesize")
    c.text(f(xp, rel(xp)) + (-0.12, -0.12), "Penzias and Wilson", pos="below left", size="footnotesize")
    c.label(f(xp, rel(xp)) + (-0.12, -0.5), r"7.35\ \mathrm{cm}", pos="below left", size="footnotesize")
