"""F2, Chapter 2, fig:ins-ruler-caliper. A ruler checked against a caliper, with simulated readings.

The six pairs are those of the table of @sec:ins-calibration: caliper readings to 0.01 mm and ruler readings to half a
millimetre. Each ruler length is the difference of two readings with a = 0.25 mm, so its standard uncertainty is
0.5/sqrt(6) = 0.20 mm (asserted); the caliper adds almost nothing. A line through zero fitted with equal weights has
the slope sum(x d)/sum(x^2) = -3.818 parts per thousand, with u(s) = 0.20 mm/sqrt(sum(x^2)) = 0.939 parts per
thousand (asserted, the numbers of exr:ins-ruler-correction). The line misses the bars of the points at 54 mm and
86 mm by a little (asserted). The last difference, -0.70 mm, is 3.4 standard uncertainties from zero (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

CALIPER = (23.25, 41.30, 53.98, 85.60, 112.45, 148.70)
RULER = (23.0, 41.0, 54.0, 85.5, 112.0, 148.0)
DIFF = [r - c for c, r in zip(CALIPER, RULER)]
U = 0.5 / math.sqrt(6)
SXX = sum(x * x for x in CALIPER)
SLOPE = sum(x * d for x, d in zip(CALIPER, DIFF)) / SXX
U_SLOPE = U / math.sqrt(SXX)
assert [round(d, 2) for d in DIFF] == [-0.25, -0.30, 0.02, -0.10, -0.45, -0.70]
assert round(U, 2) == 0.20 and round(1000 * SLOPE, 3) == -3.818 and round(1000 * U_SLOPE, 3) == 0.939
assert round(-DIFF[-1] / U, 1) == 3.4
assert [i for i, (x, d) in enumerate(zip(CALIPER, DIFF)) if abs(d - SLOPE * x) > U] == [2, 3]
assert round(SLOPE * 160, 2) == -0.61

ALT = ("Simulated readings. A plot of the ruler reading minus the caliper reading, in millimetres, from -1.0 to 0.4, "
       "against the caliper reading, from 0 to 160 mm. Six points with bars of 0.20 mm sit at 23 mm, -0.25; 41 mm, "
       "-0.30; 54 mm, +0.02; 86 mm, -0.10; 112 mm, -0.45; and 149 mm, -0.70. A thin grey line at zero is a ruler that "
       "reads correctly. A dashed line from the origin falls with the slope -3.8 parts per thousand, to -0.61 mm at "
       "160 mm. It passes through the bars of four points, and just below the bars of the points at 54 mm and 86 mm.")


@figure("f2-02-ruler-caliper", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def ruler_caliper(c):
    f = ph.Frame(c, (0, 160), (-1.0, 0.4), box=(0, 0, 3.2, 1.8))
    f.axes(r"\ell_\mathrm{caliper}", r"\ell_\mathrm{ruler} - \ell_\mathrm{caliper}", "mm", "mm",
           xticks=(0, 40, 80, 120, 160), yticks=(-1.0, -0.8, -0.6, -0.4, -0.2, 0, 0.2, 0.4), grid=False)
    c.segment(f(0, 0), f(160, 0), color="muted", width=style.CONSTR)
    f.curve(lambda x: SLOPE * x, 0, 160, color="accent", dash="dashed")
    c.label(f(160, SLOPE * 160), rf"s = {1000 * SLOPE:.1f}\ \text{{per thousand}}", pos="right", color="accent")
    f.errorbars(CALIPER, DIFF, yerr=U)
    c.text(f(4, -0.9), "simulated", pos="right", color="mutedtext")
