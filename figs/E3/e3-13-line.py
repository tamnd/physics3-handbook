"""E3, Chapter 13, fig:lim-line. The index and the extinction index near a line of a dilute gas, eq:lim-line.

Against x = (omega - omega_0)/gamma from -3 to 3 (the red side of the line on the left), both in units of kappa_max
(line of _e3_13): n - 1 = -2x/(1 + 4x^2), solid, and kappa = 1/(1 + 4x^2), dashed. Asserted: kappa is 1/2 at
x = +-1/2, so its full width at half the top is 1 (gamma); n - 1 has its extremes +-1/2 there. The band
-1/2 < x < 1/2, where n falls as omega rises (anomalous dispersion), is tinted. Labels n - 1 and kappa by the curves,
and the words "red side" and "blue side" low at the two ends of the axis.
"""

import numpy as np

from _e3_13 import W, line
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

XS = np.linspace(-3, 3, 1201)
DN, KA = line(XS)
assert abs(float(line(0.5)[1]) - 0.5) < 1e-12 and abs(float(line(-0.5)[1]) - 0.5) < 1e-12
assert abs(float(line(-0.5)[0]) - 0.5) < 1e-12 and abs(float(line(0.5)[0]) + 0.5) < 1e-12
_d = np.diff(DN)
_mid = (XS[1:] + XS[:-1]) / 2
assert bool(np.all(_d[np.abs(_mid) < 0.49] < 0)) and bool(np.all(_d[np.abs(_mid) > 0.51] > 0))
BOX = (0.0, 0.0, 4.4, 2.0)

ALT = ("A graph against the frequency minus the line frequency, in units of the width gamma, from minus 3 to 3, "
       "with both curves in units of the largest extinction index. The extinction index, dashed, is a bell-shaped "
       "peak of height 1 and full width 1 at the line. The index minus 1, solid, rises from small positive values "
       "on the red side to a top of one half at minus one half, falls through zero at the line to a bottom of minus "
       "one half at plus one half, then rises back towards zero on the blue side. The band between minus one half "
       "and one half, where the index falls, is shaded.")


@figure("e3-13-line", size=(W(0.8), 2.1), alt=ALT)
def line_fig(c):
    f = ph.Frame(c, (-3, 3), (-0.6, 1.05), box=BOX)
    c.polygon([f(-0.5, -0.6), f(0.5, -0.6), f(0.5, 1.05), f(-0.5, 1.05)], color=None, fill="accent!20",
              layer=FILL)
    f.axes(r"(\omega - \omega_0)/\gamma", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-0.5, 0, 0.5, 1],
           grid=False, over=(0.15, 0.1))
    c.segment(f(-3, 0), f(3, 0), color="muted", width=style.CONSTR)
    f.curve((XS, KA), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((XS, DN), color="accent", width=style.CURVE)
    c.label(f(0.62, 0.62), r"\kappa/\kappa_\mathrm{max}", pos="right", gap=2)
    c.label(f(-1.05, 0.5), r"(n - 1)/\kappa_\mathrm{max}", pos="left", gap=2)
    c.text(f(-2.4, -0.45), "red side", pos="center")
    c.text(f(2.4, -0.45), "blue side", pos="center")
