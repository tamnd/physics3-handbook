"""E3, Chapter 13, fig:lim-exr-low-e. A window with a thin film of a clear conductor on its inner face.

A sketch, not to scale, in the units of the drawing. The pane of glass fills -0.1 < x < 0.1, -1 < y < 1 (tinted);
the film, drawn much thicker than it is, is the strip 0.1 < x < 0.16 (accent). Outside is on the left, the warm room
on the right. A solid ray of visible light comes from the upper left and goes through the pane into the room. A dashed
ray of infrared comes from the room at the lower right, meets the film and is reflected back into the room at the same
angle (asserted).
"""

import numpy as np

from _e3_02 import glass
from _e3_13 import W
from phb.figlib import figure, style

XF = 0.16
V0, V1 = np.array([-2.6, 0.7]), np.array([2.2, 0.1])
HIT = np.array([XF, -0.6])
I0 = np.array([2.2, -0.35])
I1 = np.array([2.2, -0.85])
assert abs((I0 - HIT)[1] + (I1 - HIT)[1]) < 1e-12 and (I0 - HIT)[0] == (I1 - HIT)[0]

ALT = ("A sketch, not to scale. A vertical pane of glass with a thin film on its right face, the side of the warm room; "
       "outside is on the left. A solid ray of visible light comes from the upper left, passes through the pane and "
       "the film and goes on into the room. A dashed ray of infrared comes from the room, meets the film and is "
       "reflected back into the room.")


@figure("e3-13-exr-low-e", size=(W(0.8), 1.4), alt=ALT)
def exr_low_e(c):
    glass(c, [(-0.1, -1.0), (0.1, -1.0), (0.1, 1.0), (-0.1, 1.0)])
    c.polygon([(0.1, -1.0), (XF, -1.0), (XF, 1.0), (0.1, 1.0)], fill="accent!45", color="ink", width=style.CONSTR)
    m = V0 + 0.35 * (V1 - V0)
    c.arrow(V0, m, color="accent", width=style.CURVE)
    c.arrow(m, V1, color="accent", width=style.CURVE)
    c.arrow(I0, I0 + 0.6 * (HIT - I0), color="ink", width=style.CURVE, dash="dashed")
    c.segment(I0 + 0.6 * (HIT - I0), HIT, color="ink", width=style.CURVE, dash="dashed")
    c.arrow(HIT, I1, color="ink", width=style.CURVE, dash="dashed")
    c.text(V0, "visible light", pos="above right", gap=3)
    c.text(I0, "infrared", pos="above left", gap=3)
    c.text((XF, 1.0), "film", pos="above right", gap=2)
    c.text((-0.1, -1.0), "glass", pos="below left", gap=2)
    c.text((-1.5, -0.5), "outside", pos="center")
    c.text((1.4, -1.0), "warm room", pos="below", gap=3)
