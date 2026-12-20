"""F3, Chapter 1, fig:vec-phone-axes. The axes of the accelerometer of a phone, and its reading in two positions.

Both panels look at the phone from its left side, so x (to the right of the screen) points into the page and y (up
the screen) and z (out of the screen) lie in the page. Leaning back at theta from the vertical, y is (-sin theta,
cos theta) and z is (cos theta, sin theta) in the page, and the reading, g straight up, has the components g cos theta
along y and g sin theta along z (asserted). (a) is the same phone at theta = 90 degrees, flat, screen up: (0, 0, g).
(b) is drawn at theta = 35 degrees.
"""

import math

import numpy as np
from _f3_01 import into_page, slab

from phb.figlib import figure, style
from phb.figlib import physics as ph

L, T = 1.7, 0.13                               # the length and the thickness of the phone
G = 1.15                                       # the reading, g, in units of the drawing
TH_B = 35.0

ALT = ("Two drawings of a phone seen from its side, standing on a table. In each, small axes on the phone: y along "
       "the phone toward its top, z at a right angle to the screen, and x into the page, drawn as a circle with a "
       "cross. A shaded arrow from the middle of the phone points straight up: the reading. (a) The phone lies flat, "
       "screen up; the reading points along z and is labelled 0, 0, g. (b) The phone stands on its bottom edge and "
       "leans back at the angle theta from the vertical. Dashed lines split the reading into g cos theta along y and "
       "g sin theta along z.")


def phone(c, th):
    """The phone leaning back at th degrees from the vertical, its foot at the origin. Gives back its middle, y, z."""
    t = math.radians(th)
    y = np.array([-math.sin(t), math.cos(t)])
    z = np.array([math.cos(t), math.sin(t)])
    assert abs(np.array([0, 1]) @ y - math.cos(t)) < 1e-12 and abs(np.array([0, 1]) @ z - math.sin(t)) < 1e-12
    foot = np.array([0.0, math.sin(t) * T / 2])            # the lowest corner of the phone touches the table
    slab(c, foot, y, L, T)
    return foot + 0.5 * L * y, y, z


def axes(c, o, y, z, ly=0.55, lz=0.55):
    c.arrow(o, o + ly * y, color="muted", width=style.CTRL, label="y", pos="auto")
    c.arrow(o, o + lz * z, color="muted", width=style.CTRL, label="z", pos="auto")


def x_mark(c, p, pos="right"):
    into_page(c, p, r=0.07)
    c.label(p, "x", pos=pos, gap=6)


@figure("f3-01-phone-axes", size=(4.6, 2.2), panels=2, ratios=(1, 1), share=True, alt=ALT)
def phones(a, b):
    ph.ground(a, -2.0, 0.4, 0.0)
    m, y, z = phone(a, 90.0)
    o = m + 0.42 * y + 0.12 * z
    axes(a, o, y, z, ly=0.45)
    x_mark(a, o + 0.32 * z + 0.3 * y, pos="left")
    a.arrow(m, m + (0, G), color="accent", width=style.CURVE, label="(0,\\ 0,\\ g)", pos="above")
    a.caption = "flat on a table"

    ph.ground(b, -1.3, 1.2, 0.0)
    m, y, z = phone(b, TH_B)
    tip = m + (0, G)
    gy, gz = G * math.cos(math.radians(TH_B)), G * math.sin(math.radians(TH_B))
    axes(b, m, y, z, ly=1.3, lz=1.05)
    b.helper(tip, m + gy * y)
    b.helper(tip, m + gz * z)
    b.arrow(m, m + gy * y, width=style.VECTOR, label="g\\cos\\theta", at=1.0, pos="above left")
    b.arrow(m, m + gz * z, width=style.VECTOR, label="g\\sin\\theta", at=0.55, pos="below right")
    b.arrow(m, tip, color="accent", width=style.CURVE)
    b.angle(m, tip, m + y, label="\\theta", r=18)
    x_mark(b, (0, 0) + 0.22 * L * y + 0.25 * z)
    b.caption = "leaning back"
