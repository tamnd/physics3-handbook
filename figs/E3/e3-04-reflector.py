"""E3, Chapter 4, fig:opi-reflector. Not to scale, in drawing units. The tube runs from x = 0 to the concave mirror at
x = XM, with its axis along y = 0; the light comes in from the left. The mirror (a paraboloid, so that every parallel
ray goes to the focus) has f = 5, so the focus F lies at x = XM - 5. A flat mirror at 45 degrees, the line
x + y = XD, stands before F and sends the light up; the image of F in it, (XD, XD - x_F), is the image that the
eyepiece of f = 1 looks at, outside the tube (asserted). The rays leave the eyepiece parallel.
"""

import math

import numpy as np

from _e3_04 import W, axis, glass, mark
from phb.figlib import figure, style

XM, FM = 8.0, 5.0
XF = XM - FM
XD = 4.4                      # the flat mirror: x + y = XD
IMG = np.array([XD, XD - XF])
TUBE = 1.05
FE = 1.0
YE = IMG[1] + FE
HD = 0.42                     # the half-height of the flat mirror
assert IMG[1] > TUBE + 0.2

ALT = ("Newton's reflecting telescope, not to scale. Parallel light enters the open end of a tube on the left and "
       "travels to a concave mirror at the far end, which sends it back towards its focus. Before the focus, a small "
       "flat mirror at 45 degrees to the axis turns the light up through a hole in the side of the tube. The image "
       "forms just outside the tube, and an eyepiece above it sends the light out parallel to the eye.")


def _mirror_x(y):
    return XM - y * y / (4 * FM)


def _flat_hit(p, q):
    """Where the segment from p towards q meets the line x + y = XD."""
    d = q - p
    t = (XD - p[0] - p[1]) / (d[0] + d[1])
    return p + t * d


def _hlens(c, x, y, half, bulge):
    ts = np.linspace(-half, half, 31)
    top = [(x + t, y + 0.02 + bulge * (1 - (t / half) ** 2)) for t in ts]
    bot = [(x + t, y - 0.02 - bulge * (1 - (t / half) ** 2)) for t in ts[::-1]]
    glass(c, top + bot)
    c.polygon(top + bot, color="ink", width=style.VECTOR)


@figure("e3-04-reflector", size=(W(0.85), 2.0), alt=ALT)
def reflector(c):
    axis(c, -1.0, XM + 0.4)
    # the tube, with a hole and a short side tube for the eyepiece
    hole = 0.38
    for sg in (1, -1):
        c.segment((0.0, sg * TUBE), (XD - hole if sg > 0 else XM + 0.25, sg * TUBE), color="ink",
                  width=style.CURVE)
    c.segment((XD + hole, TUBE), (XM + 0.25, TUBE), color="ink", width=style.CURVE)
    for x in (XD - hole, XD + hole):
        c.segment((x, TUBE), (x, YE + 0.25), color="ink", width=style.VECTOR)
    # the concave mirror
    ys = np.linspace(-TUBE + 0.03, TUBE - 0.03, 41)
    face = [(_mirror_x(y), y) for y in ys]
    back = [(XM + 0.22, y) for y in ys[::-1]]
    glass(c, face + back, k=0.6)
    c.path(face, color="ink", width=style.CURVE)
    # the flat mirror
    m0, m1 = np.array([XD - HD, HD]), np.array([XD + HD, -HD])
    c.segment(m0, m1, color="ink", width=2.0)
    # the rays
    for y in (0.95, 0.55, -0.55, -0.95):
        p = np.array([_mirror_x(y), y])
        f_ = np.array([XF, 0.0])
        q = _flat_hit(p, f_)
        assert abs(q[1]) < HD and abs(y) > HD + 0.08
        # the reflected ray heads for the image of F in the flat mirror
        r = IMG - q
        d = (f_ - q) / np.linalg.norm(f_ - q)
        n = np.array([1.0, 1.0]) / math.sqrt(2.0)
        d2 = d - 2 * np.dot(d, n) * n
        assert abs(d2[0] * r[1] - d2[1] * r[0]) < 1e-9 and d2[1] > 0
        e = q + (YE - q[1]) / r[1] * r
        c.arrow((-1.0, y), (1.5, y), color="accent", width=style.VECTOR)
        c.segment((1.5, y), p, color="accent", width=style.VECTOR)
        c.segment(p, q, color="accent", width=style.VECTOR)
        c.segment(q, e, color="accent", width=style.VECTOR)
        ray_top = (e[0], YE + 0.75)
        if abs(y) > 0.9:                    # arrow heads on the outer rays only: the four lie close together
            c.arrow(e, (e[0], YE + 0.45), color="accent", width=style.VECTOR)
            c.segment((e[0], YE + 0.45), ray_top, color="accent", width=style.VECTOR)
        else:
            c.segment(e, ray_top, color="accent", width=style.VECTOR)
        assert abs(e[0] - XD) < hole - 0.1
    _hlens(c, XD, YE, hole - 0.04, 0.07)
    c.point(tuple(IMG), r=1.4)
    # labels
    c.text((XD + hole + 0.05, YE), "eyepiece", pos="right")
    c.segment(m0 + (0.05, -0.05), (2.7, 1.75), color="muted", width=style.CONSTR)
    c.text((2.7, 1.75), "flat mirror", pos="above")
    c.text((XM - 0.6, -TUBE), "concave mirror", pos="below")
    mark(c, (XD, 0.0), (XD - 1.0, 0.0), tuple(m0), r"45^\circ", r=13.0)
    assert math.isclose(np.dot(m1 - m0, [1.0, 0.0]) / np.linalg.norm(m1 - m0), math.cos(math.radians(45)))
