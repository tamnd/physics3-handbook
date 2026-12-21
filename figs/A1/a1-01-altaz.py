"""A1, Chapter 1, fig:sky-altaz. The altitude h and the azimuth A of a star X on the celestial sphere of an observer
O. The great circle through the zenith Z and X meets the horizon at F; h is the arc FX, up from the horizon, and A
is the arc NF along the horizon from the north point N through the east point E.

The star is drawn at h = 35 and A = 115 degrees, in the east-south-east, with the helper vec (x east, y north,
z up), so that the arc NF passes through E.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

H, AZ = 35.0, 115.0
X = k.vec(H, AZ)
F = k.vec(0.0, AZ)
Z = np.array([0.0, 0.0, 1.0])
# the arc FX is the altitude and the arc NF the azimuth, read back from the vectors
assert abs(math.degrees(math.acos(X @ F)) - H) < 1e-9
assert abs(math.degrees(math.atan2(X[0], X[1])) % 360 - AZ) < 1e-9 and 90 < AZ < 180


def great(u, v, n=60):
    """The points of the short great-circle arc from u to v."""
    w = math.acos(float(np.clip(u @ v, -1, 1)))
    t = np.linspace(0, 1, n)[:, None]
    return (np.sin((1 - t) * w) * u + np.sin(t * w) * v) / math.sin(w)


ALT = ("A sphere seen from outside, with the observer O at its centre and the horizon as a tilted circle with the "
       "points N, E, S and W; the zenith Z is at the top. A star X is in the east-south-east. The great circle from "
       "Z down through X meets the horizon at F. The arc from F up to X is the altitude h. The arc along the "
       "horizon from N through E to F is the azimuth A, about 115 degrees.")


@figure("a1-01-altaz", size=(WIDE, 2.9), view=(-30, 16), alt=ALT)
def altaz(c):
    o = np.zeros(3)
    hor = k.circle3(o, Z, 1.0, 361)
    c.region(c.P(hor), color="muted", k=0.88)
    k.outline(c)
    k.front_back(c, hor, color="ink", width=k.HORIZON)
    k.front_back(c, k.circle3(o, (1, 0, 0), 1.0, 361), color="muted", width=0.4)        # the meridian
    # the vertical circle from Z through X to F
    c.path(great(Z, X), color="ink", width=k.CIRCLE)
    c.segment(o, Z, color="muted", width=0.4, dash="dashed")
    c.segment(o, F, color="muted", width=0.4, dash="dashed")
    c.segment(o, X, color="muted", width=0.4, dash="dashed")
    # the two arcs: the altitude FX and the azimuth NF through E
    c.path(great(F, X), color="accent", width=1.4)
    az = np.array([k.vec(0.0, a) for a in np.linspace(0.0, AZ, 120)])
    k.front_back(c, az * 1.0, color="accent", width=1.4, back_color="accent", back_width=0.8)
    tip = np.array([k.vec(0.0, a) for a in (AZ - 6, AZ)])
    c.path(tip, color="accent", width=1.4, arrow="->")
    c.label(great(F, X)[30], "h", pos="right", gap=3, color="accent")
    c.label(k.vec(0.0, 60.0), "A", pos="below", gap=3.5, color="accent", halo=True)
    # the points
    k.star(c, X, 1.0)
    c.label(X, "X", pos="above right", gap=3.5)
    for q, name, pos in ((o, "O", "left"), (Z, "Z", "above"), (F, "F", "below")):
        c.point(q, r=1.6)
        c.label(q, name, pos=pos, gap=2.2)
    for q, name, pos in ((k.vec(0, 0), "N", "right"), (k.vec(0, 180), "S", "left"), (k.vec(0, 90), "E", "below right"),
                         (k.vec(0, 270), "W", "above left")):
        c.point(q, r=1.6)
        c.text(q, name, pos=pos, gap=2.2)
    c.segment(c.P(k.vec(0, 215)), (-1.35, -0.7), color="muted", width=0.4)
    c.text((-1.35, -0.7), "horizon", pos="left", gap=1.5)
