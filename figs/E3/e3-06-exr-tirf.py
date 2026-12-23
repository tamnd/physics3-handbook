"""E3, Chapter 6, fig:frs-exr-tirf. A cell on a cover glass, seen from the side and not to scale, for total internal
reflection fluorescence.

The cover glass (n = 1.518) lies below, the water (n = 1.333) above, and the cell sits on the glass. The light comes
up through the glass from the lower left, meets the surface at the point under the cell at theta_1 = 65 degrees from
the normal (beyond the critical angle 61.42 degrees, asserted) and reflects totally down to the right. The glass is
drawn as a cut section, so the beams run in and out of its side edges. Above the surface a thin band, shaded darker
next to the glass, stands for the evanescent field; the base of the cell lies in it. The nucleus is drawn inside the
cell, out of the band.
"""

import math

import numpy as np

from _e3_06 import W, ray
from phb.figlib import figure, style

N1, N2 = 1.518, 1.333
T1 = 65.0
CRIT = math.degrees(math.asin(N2 / N1))
assert round(CRIT, 2) == 61.42 and T1 > CRIT

X0, X1 = -2.4, 2.4          # the ends of the drawn section
YG, YW = -1.15, 1.55        # the bottom of the glass and the top of the water
BAND = 0.22                 # the height of the shaded evanescent band
st, ct = math.sin(math.radians(T1)), math.cos(math.radians(T1))

ALT = ("A cell on a cover glass, seen from the side. Glass, labelled n = 1.518, lies below and water, labelled "
       "n = 1.333, above. A beam of light comes up through the glass from the lower left, meets the surface under "
       "the cell at the angle theta 1 from the normal, and reflects totally back down to the right. Just above the "
       "surface a thin shaded band, darkest at the glass, marks the evanescent wave. The cell sits on the glass "
       "with its base inside the band and its nucleus above it.")


def _cell():
    """The outline of the cell: a flat base on the glass and a rounded top."""
    xa, xb, top = -0.55, 1.45, 0.95
    ts = np.linspace(0, math.pi, 61)
    xm, hw = (xa + xb) / 2, (xb - xa) / 2
    dome = [(xm + hw * math.cos(t), top * math.sin(t) ** 0.75) for t in ts]
    return dome, xm, top


@figure("e3-06-exr-tirf", size=(W(0.8), 2.4), alt=ALT)
def tirf(c):
    c.path([(X0, YG), (X1, YG), (X1, 0), (X0, 0)], color=None, closed=True, fill="muted!35")
    c.path([(X0, 0), (X1, 0), (X1, YW), (X0, YW)], color=None, closed=True, fill="accent!8")
    dome, xm, top = _cell()
    c.path(dome, color=None, closed=True, fill="white")
    # the evanescent band: strips that fade upward, only where the light meets the surface
    k = 6
    for i in range(k):
        y0, y1 = BAND * i / k, BAND * (i + 1) / k
        c.path([(-1.45, y0), (1.45, y0), (1.45, y1), (-1.45, y1)], color=None, closed=True,
               fill=f"accent!{42 - 6 * i}")
    c.path(dome, color="ink", width=style.CTRL)
    c.circle((xm + 0.1, 0.5), 0.17, color="ink", width=style.CONSTR, fill="muted!40")
    c.segment((X0, 0), (X1, 0), color="ink", width=style.CTRL)
    # the beams
    o = np.array([0.0, 0.0])
    l = -X0 / st * 0.97
    p_in = o + l * np.array([-st, -ct])
    p_out = o + l * np.array([st, -ct])
    ray(c, p_in, o, width=style.CURVE, at=0.5)
    ray(c, o, p_out, width=style.CURVE, at=0.6)
    c.segment(o, (0, -0.62), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(o, p_in, (0, -0.62), r"\theta_1", r=20)
    # the labels
    c.text((0, -0.72), "glass", pos="center")
    c.label((0, -0.97), r"n = 1.518", pos="center")
    c.text((-1.85, 1.22), "water", pos="center")
    c.label((-1.85, 0.97), r"n = 1.333", pos="center")
    c.text((xm, top), "cell", pos="above", gap=3)
    q0 = np.array([-1.0, 0.5 * BAND])
    q1 = np.array([-1.65, 0.5])
    c.segment(q0, q1, color="muted", width=style.CONSTR)
    c.text(q1, "evanescent wave", pos="above", gap=2)
