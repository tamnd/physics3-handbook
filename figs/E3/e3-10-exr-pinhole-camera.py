"""E3, Chapter 10, fig:dif-exr-pinhole-camera. The two kinds of blur of a pinhole camera (exr:dif-pinhole-camera).

The film lies L = 0.20 m behind a round hole of diameter 2b, in light of lambda = 550 nm. Against 2b from 0.1 to
1.2 mm, the width (mm) of two patches on the film: the patch of the rays from a far point, as wide as the hole, 2b
(ink, the line "rays"); and the Airy disc, the diameter 2 x 1.22 lambda L / (2b) = 1.22 lambda L / b (accent, the
curve "Airy disc"), cut at the top of the frame, 1.4 mm. A dot marks their crossing, with no number, since the
exercise asks for it.

Asserted: the crossing lies at 2b = sqrt(2.44 lambda L) = 0.518 mm.
"""

import math

import numpy as np

from _e3_10b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L = 550e-6, 200.0     # mm
X0, X1, YT = 0.1, 1.2, 1.4


def airy_disc(x):          # x = 2b
    return 1.22 * LAM * L / (x / 2)


CROSS = math.sqrt(2.44 * LAM * L)
assert round(CROSS, 3) == 0.518 and abs(airy_disc(CROSS) - CROSS) < 1e-12
XS = np.linspace(2.44 * LAM * L / YT, X1, 400)
assert XS[0] > X0

ALT = ("A graph of the width of the blur on the film against the diameter of the hole, from 0.1 to 1.2 "
       "millimetres, the width from 0 to 1.4 millimetres. The straight line of the rays rises from the lower left "
       "to the upper right. The curve of the Airy disc comes down from the top at the left and flattens out to the "
       "right. They cross at one marked point.")


@figure("e3-10-exr-pinhole-camera", size=(W(0.75), 2.2), alt=ALT)
def exr_pinhole_camera(c):
    f = ph.Frame(c, (0.0, X1), (0.0, YT), box=(0, 0, 3.0, 2.0))
    f.axes("2b", r"\text{width}", "mm", "mm", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], yticks=[0, 0.5, 1.0],
           grid=False, over=0.12)
    f.curve(([X0, X1], [X0, X1]), color="ink", width=style.VECTOR)
    f.curve((XS, airy_disc(XS)), color="accent", width=style.CURVE)
    f.point(CROSS, CROSS, color="ink", r=2.0)
    c.text(f(1.0, 1.0), "rays", pos="above left", gap=2)
    c.text(f(0.95, airy_disc(0.95)), "Airy disc", pos="above right", gap=2, color="accent")
