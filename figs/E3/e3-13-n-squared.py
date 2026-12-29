"""E3, Chapter 13, fig:lim-n-squared. The square of the index of eq:lim-index with no damping and omega_p = omega_0.

n^2 = 1 + 1/(1 - w^2) against w = omega/omega_0 from 0 to 3, drawn from -4 to 5 (each branch cut where it leaves that
range). A thin line marks n^2 = 0, a dashed line n^2 = 1 (the vacuum) and another w = 1 (the resonance,
where n^2 has a pole). A grey band from w = 1 to sqrt(2) = sqrt(1 + omega_p^2/omega_0^2) marks n^2 < 0, with the word
"reflected" on a leader line to the right of the band. Asserted: n^2 = 2 at w = 0, n^2 = 0 at w = sqrt(2),
0 < n^2 < 1 above it, and n^2 -> 1 (0.875 at w = 3).
The texts n^2 > 1 and n < 1 stand by the two branches.
"""

import math

import numpy as np

from _e3_13 import W
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

WP = 1.0
Y0, Y1 = -4.0, 5.0
EDGE = math.sqrt(1 + WP ** 2)


def n2(w):
    w = np.asarray(w, float)
    return 1 + WP ** 2 / (1 - w ** 2)


assert float(n2(0)) == 2.0 and abs(float(n2(EDGE))) < 1e-12 and round(float(n2(3.0)), 3) == 0.875
_w = np.linspace(EDGE + 1e-6, 3, 1000)
assert float(n2(_w).min()) > 0 and float(n2(_w).max()) < 1
LOW = np.linspace(0, math.sqrt(1 - WP ** 2 / (Y1 - 1)), 600)            # n^2 from 2 up to 5
HIGH = np.linspace(math.sqrt(1 + WP ** 2 / (1 - Y0)), 3, 1200)          # n^2 from -4 up to 0.875
BOX = (0.0, 0.0, 4.4, 2.4)

ALT = ("A graph of the square of the index against the frequency over the natural frequency, from 0 to 3, for a "
       "material with no damping. From 0 to 1 the curve starts at 2 and climbs steeply towards the resonance at 1, "
       "where it shoots up without bound. Just above 1 it comes up from far below zero and crosses zero at the "
       "square root of 2; this band, where the square of the index is negative, is shaded grey and marked "
       "reflected. Above the square root of 2 the curve lies between 0 and 1 and creeps up towards 1, the dashed "
       "line of the vacuum.")


@figure("e3-13-n-squared", size=(W(0.8), 2.2), alt=ALT)
def n_squared(c):
    f = ph.Frame(c, (0, 3), (Y0, Y1), box=BOX)
    c.polygon([f(1, Y0), f(EDGE, Y0), f(EDGE, Y1), f(1, Y1)], color=None, fill="muted!45", layer=FILL)
    f.axes(r"\omega/\omega_0", r"n^2", xticks=[0, 1, EDGE, 2, 3], xticklabels=["0", "1", r"\sqrt{2}", "2", "3"],
           yticks=[-4, -2, 0, 1, 2, 4], grid=False, over=(0.15, 0.1))
    c.segment(f(0, 0), f(3, 0), color="muted", width=style.CONSTR)
    c.segment(f(0, 1), f(3, 1), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(1, Y0), f(1, Y1), color="muted", width=style.CTRL, dash="dashed")
    f.curve((LOW, n2(LOW)), color="accent", width=style.CURVE)
    f.curve((HIGH, n2(HIGH)), color="accent", width=style.CURVE)
    c.segment(f(1.25, 3.0), f(1.72, 3.6), color="ink", width=style.CTRL)          # a leader line out of the band
    c.text(f(1.72, 3.6), "reflected", pos="right", gap=2)
    c.label(f(0.3, 2.9), r"n^2 > 1", pos="center")
    c.label(f(2.4, 0.45), r"n < 1", pos="center")
