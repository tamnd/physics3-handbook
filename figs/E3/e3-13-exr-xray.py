"""E3, Chapter 13, fig:lim-exr-xray. X-rays at a small grazing angle on glass, whose index for them is below 1.

A sketch with the angles drawn much larger than they are, in the units of the drawing. The surface of the glass is
the line y = 0 (the glass below, tinted). An X-ray comes down from the left at the grazing angle theta = 25 degrees,
measured from the surface, to the point O; the reflected ray leaves at 25 degrees, and the ray in the glass goes on at
theta_t, smaller than theta: for the drawing n = 0.95, so cos(theta_t) = cos(theta)/n gives theta_t = 17.4 degrees
(asserted), bent towards the surface. The angles theta and theta_t are marked with arcs at O.
"""

import math

import numpy as np

from _e3_02 import glass, unit
from _e3_13 import W
from phb.figlib import figure, style

TH = 25.0
N_DRAW = 0.95
TT = math.degrees(math.acos(math.cos(math.radians(TH)) / N_DRAW))
assert round(TT, 1) == 17.4 and TT < TH
O = np.array([0.0, 0.0])
L = 1.6

ALT = ("A sketch, angles drawn larger than they are. A horizontal surface with glass below it. An X-ray comes down "
       "from the upper left at a small grazing angle theta to the surface and meets it at one point. The reflected "
       "ray leaves at the same angle to the upper right. A ray in the glass goes on to the lower right at a smaller "
       "angle theta t, bent towards the surface, because the index of the glass is a little less than 1.")


@figure("e3-13-exr-xray", size=(W(0.7), 1.4), alt=ALT)
def exr_xray(c):
    glass(c, [(-1.8, 0.0), (1.8, 0.0), (1.8, -0.75), (-1.8, -0.75)])
    c.segment((-1.8, 0.0), (1.8, 0.0), color="ink", width=style.VECTOR)
    a = O - L * unit(-TH)
    c.arrow(a, O, color="accent", width=style.CURVE)
    c.arrow(O, O + L * unit(TH), color="accent", width=style.VECTOR)
    c.arrow(O, O + L * unit(-TT), color="accent", width=style.VECTOR)
    c.arc(O, 0.7, 180 - TH, 180, color="ink", width=style.CTRL)
    c.label(O + 0.7 * unit(180 - TH / 2), r"\theta", pos="left", gap=2)
    c.arc(O, 0.9, -TT, 0, color="ink", width=style.CTRL)
    c.label(O + 0.9 * unit(-TT / 2), r"\theta_\mathrm{t}", pos="right", gap=2)
    c.text((-1.2, -0.45), "glass", pos="center")
