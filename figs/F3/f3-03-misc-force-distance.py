"""F3, Chapter 3, fig:itg-misc-force-distance. Force times distance against the work, for the rubber band.

The loading curve of @lab:itg-rubber-band (BAND_UP of _f3_03, joined by straight lines) with the area under it, the
work 1.7226 J, shaded. The dashed rectangle of the final force 15.696 N and the final stretch 0.240 m holds
3.76704 J. The accent line at the mean force W/x = 7.1775 N, printed 7.18 N, closes a rectangle of the same area as
the shaded one (asserted).
"""

import numpy as np
from _f3_03 import BAND_UP, FORCE, W_IN

from phb.figlib import figure, style
from phb.figlib import physics as ph

X8, F8 = BAND_UP[-1] / 100, FORCE[-1]
FBAR = W_IN / X8
assert abs(F8 * X8 - 3.76704) < 1e-9 and round(F8 * X8, 2) == 3.77 and round(FBAR, 2) == 7.18
assert round(W_IN, 2) == 1.72

ALT = ("A graph of the force F in newtons, from 0 to 17, against the stretch x in metres, from 0 to 0.25. The "
       "loading curve of the rubber band climbs from the origin to 15.7 newtons at 0.24 metres, and the area under "
       "it, labelled W = 1.72 J, is shaded. A dashed rectangle from the origin to 0.24 metres and 15.7 newtons, "
       "labelled F8 x8 = 3.77 J, encloses the curve. A horizontal line in the accent colour at F bar = 7.18 "
       "newtons runs from the force axis to 0.24 metres.")


@figure("f3-03-misc-force-distance", size=(3.6, 2.4), alt=ALT)
def misc(c):
    f = ph.Frame(c, (0, 0.26), (0, 17), box=(0, 0, 2.9, 2.0))
    f.axes("x", "F", "m", "N", xticks=[0, 0.05, 0.10, 0.15, 0.20, 0.25], yticks=[0, 5, 10, 15], grid=False)
    pts = f.pts(BAND_UP / 100, FORCE)
    c.region([f(0, 0), *pts, f(X8, 0)], color="ink", k=0.82)
    c.path(pts, color="ink", width=style.CURVE)
    c.path([f(0, F8), f(X8, F8), f(X8, 0)], color="ink", width=style.VECTOR, dash="dashed")
    c.segment(f(0, FBAR), f(X8, FBAR), color="accent", width=style.CURVE)
    c.label(f(0.02, FBAR), "\\bar{F}", pos="above", color="accent", gap=2)
    c.label(f(0.185, 3.2), "W = 1.72\\ \\mathrm{J}", pos="center")
    c.label(f(0.065, 12.8), "F_8 x_8 = 3.77\\ \\mathrm{J}", pos="center")
