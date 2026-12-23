"""A1, Chapter 8, exercises. The B-V of a black body from 3000 K to a million kelvin, on a log scale of temperature
growing to the right, for the exercise on why B-V cannot tell the hottest stars apart. The line is bb_colour of
_a1_08 (Bessell B and V bands, Vega system); the dashed line is its limit at very high temperature, where both bands
lie on the Rayleigh-Jeans tail of the Planck curve and the ratio of the fluxes stops changing (taken at 10^8 K).

The program checks the numbers of the solution: B-V = 0.60 at 5772 K, -0.27 at 30 000 K and -0.37 at 100 000 K,
a change of 0.11 mag for a factor of 3.3 in temperature, B-V = 0 near 12 300 K, and a limit of -0.41.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(3000), 6.0), (-0.6, 1.8)
BOX = (0.0, 0.0, 4.0, 2.6)
TT = (3000, 10000, 30000, 100000, 300000, 1000000)
BB = [(x, t.bb_colour("B", "V", 10 ** x)) for x in np.linspace(XR[0], XR[1], 60)]
LIMIT = t.bb_colour("B", "V", 1e8)
C30, C100 = t.bb_colour("B", "V", 30000), t.bb_colour("B", "V", 100000)
assert abs(t.bb_colour("B", "V", t.T_SUN) - 0.60) < 0.01
assert abs(C30 + 0.265) < 0.005 and abs(C100 + 0.371) < 0.005 and C30 - C100 < 0.11
assert 1.6 < t.bb_colour("B", "V", 3000) < 1.7 and t.bb_colour("B", "V", 12000) > 0 > t.bb_colour("B", "V", 12700)
assert abs(LIMIT + 0.41) < 0.01

ALT = ("A graph of the B minus V colour of a black body, from minus 0.6 to 1.8, against temperature on a log scale "
       "from 3000 kelvin at the left to a million kelvin at the right. The line falls steeply from 1.6 at 3000 "
       "kelvin through 0.6 at 5800 kelvin and 0 near 12 000 kelvin, then flattens: it reads minus 0.27 at 30 000 "
       "kelvin and minus 0.37 at 100 000 kelvin, and creeps towards a dashed horizontal line at minus 0.41.")


@figure("a1-08-exr-bv", size=(4.25, 2.9), aspect="auto", alt=ALT)
def exr_bv(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"B - V", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=["3000", r"10^{4}", r"3 \times 10^{4}", r"10^{5}", r"3 \times 10^{5}", r"10^{6}"],
           yticks=[-0.5, 0, 0.5, 1.0, 1.5], over=(0.2, 0.15))
    c.path([f(*p) for p in BB], color="series1", width=style.VECTOR)
    c.path([f(XR[0], LIMIT), f(XR[1], LIMIT)], color="muted", width=style.CONSTR, dash="dashed")
    for x, v in ((math.log10(30000), C30), (5.0, C100)):
        c.point(f(x, v), color="ink", r=1.6)
        c.label(f(x, v), f"{v:.2f}", pos="above right", gap=3,
                size="footnotesize")
