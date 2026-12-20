"""F3, Chapter 1, fig:vec-magnetic-force. A positive charge on a circle in a uniform field B into the page.

B = (0, 0, -1). At the angle phi on a circle of radius R the counterclockwise velocity is v = (-sin phi, cos phi, 0),
and v x B = (-cos phi, -sin phi, 0) points to the centre (asserted at each drawn point), so the force q v x B, with
q > 0, keeps the charge on the circle counterclockwise. The charge is drawn at three points of the circle.
"""

import math

import numpy as np
from _f3_01 import cross_mark, pol

from phb.figlib import figure, style

R = 1.1
BF = np.array([0.0, 0.0, -1.0])
PHIS = (20, 140, 260)
LV, LF = 0.75, 0.6

ALT = ("A field of small grey crosses fills the picture: the magnetic field B into the page. A circle with arrows "
       "shows the path of a positive charge, counterclockwise. At three points of the circle the charge, a small "
       "circle with a plus, has a velocity arrow v along the circle and a force arrow q v cross B that points to the "
       "centre of the circle, at a right angle to v.")


def near(p, segs, d=0.16):
    """True when the point p is within d of one of the segments (a, b)."""
    p = np.asarray(p, float)
    for a, b in segs:
        t = np.clip((p - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1)
        if np.linalg.norm(p - (a + t * (b - a))) < d:
            return True
    return False


@figure("f3-01-magnetic-force", size=(3.6, 2.9), alt=ALT)
def magnetic(c):
    segs = []
    for phi in PHIS:
        p = pol(R, phi)
        segs += [(p, p + (LV + 0.25) * pol(1, phi + 90)), (p, p - (LF + 0.15) * pol(1, phi))]
    p0 = pol(R, PHIS[0])
    segs.append((p0 - 0.45 * pol(1, PHIS[0]) + (-0.3, -0.18), p0 - 0.45 * pol(1, PHIS[0]) + (0.3, -0.18)))
    for x in np.arange(-1.8, 1.85, 0.45):
        for y in np.arange(-1.35, 1.4, 0.45):
            if abs(math.hypot(x, y) - R) > 0.2 and math.hypot(x, y) > 0.15 and not near((x, y), segs):
                cross_mark(c, (x, y))
    c.label((1.8, 1.35), "\\mathbf{B}", pos="right", color="ink")
    c.circle((0, 0), R, color="muted", width=style.CTRL)
    for a in (70, 190, 310):
        c.arc((0, 0), R, a, a + 22, color="ink", width=style.VECTOR, arrow="->")
    c.point((0, 0), r=1.2, color="muted")
    for k, phi in enumerate(PHIS):
        p = pol(R, phi)
        v = pol(1, phi + 90)
        f = np.cross(np.append(v, 0), BF)[:2]
        assert np.allclose(f, -pol(1, phi))
        c.arrow(p, p + LV * v, label="\\mathbf{v}", pos="auto")
        c.arrow(p, p + LF * f, color="accent", width=style.CURVE,
                label="q\\,\\mathbf{v}\\times\\mathbf{B}" if k == 0 else None, at=0.6, pos="below")
        c.circle(p, 0.09, color="ink", width=0.8, fill="white")
        c.label(p, "+", pos="center", size="scriptsize")
