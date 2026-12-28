"""F4, Chapter 12, fig:tns-mirror. A spinning wheel and its image in a mirror, the plane x = 0.

The drawing is in the oblique view P3 of _f4_12 (x to the right, z up, y into the page); the mirror is a
tinted upright plate 1.8 wide, seen at a slant. The wheel has the radius 0.55
and its centre 1.3 from the mirror; omega is drawn 0.8 long from the centre. Every point of the image is the point of
the wheel with x turned to -x, and so is the arrow that shows the way the rim moves.
(a) The axle along x, at right angles to the mirror. The rim of the image moves the same way, so its omega (accent) is
+x like the wheel's, while the image of the arrow omega points along -x.
(b) The axle along z, parallel to the mirror. The image of the arrow points along +z, but the rim of the image turns
the other way, so its omega (accent) is -z. In both, the omega of the image is minus the image of the arrow.
"""

import math

import numpy as np

from _f4_12 import P3

from phb.figlib import FULL, figure, style, tint

R, X0, W = 0.55, 1.3, 0.8

ALT = ("Two drawings, each with a mirror as an upright plate in the middle, seen at a slant, and a wheel on each "
       "side, the real wheel on the left and its image on the right. (a) The axle points at the mirror. A curved "
       "arrow on each rim shows it turning the same way. The real omega points at the mirror; the image of that "
       "arrow, dashed, points back at the mirror from the other side, but the highlighted omega of the image wheel "
       "points away from the mirror, the same way in the room as the real one. (b) The axle is upright, parallel to "
       "the mirror. The real omega points up and its image, dashed, points up too, but the curved arrows show the "
       "image wheel turning the other way, and its highlighted omega points down.")


def rim(axis, t0, t1, n=60):
    """Points of the rim about the centre (0, 0, 0) for the axle along `axis` ("x" or "z"), from t0 to t1 degrees."""
    t = np.radians(np.linspace(t0, t1, n))
    a, b = R * np.cos(t), R * np.sin(t)
    z = np.zeros_like(t)
    return np.stack([z, a, b], axis=1) if axis == "x" else np.stack([a, b, z], axis=1)


def mirrored(pts):
    p = np.array(pts, dtype=float)
    p[..., 0] = -p[..., 0]
    return p


def wheel(c, axis, side, spin):
    """The wheel (side -1) or its image (side +1) with the arrow of its rim, and the axle."""
    o = np.array([-X0, 0.0, 0.0])
    full = rim(axis, 0, 360, 120) + o
    arc = rim(axis, *spin) + o
    if side > 0:
        full, arc = mirrored(full), mirrored(arc)
    c.path([P3(p) for p in full], color="ink", width=style.CTRL, closed=True)
    c.path([P3(p) for p in arc], color="ink", width=style.VECTOR, arrow="->")
    c.point(P3(side * X0, 0, 0), r=1.4)


def mirror(c, axis):
    h = 1.1 if axis == "x" else 0.95
    c.path([P3(0, -0.9, -h), P3(0, 0.9, -h), P3(0, 0.9, h), P3(0, -0.9, h)], color="ink", width=style.CTRL,
           closed=True, fill=tint("ink", 0.9))


@figure("f4-12-mirror", size=(FULL, 2.0), panels=2, alt=ALT)
def mirrors(a, b):
    mirror(a, "x")
    for side in (-1, 1):
        wheel(a, "x", side, (125, 235))
    a.arrow(P3(-X0, 0, 0), P3(-X0 + W, 0, 0), color="ink", width=style.VECTOR)
    a.label(P3(-X0 + W, 0, 0), "\\boldsymbol{\\omega}", pos="above", gap=3)
    a.arrow(P3(X0, 0, 0), P3(X0 - W, 0, 0), color="ink", width=style.VECTOR, dash="dashed")
    a.arrow(P3(X0, 0, 0), P3(X0 + W, 0, 0), color="accent", width=style.CURVE)
    a.label(P3(X0 + W, 0, 0), "\\boldsymbol{\\omega}", pos="above", gap=3)
    a.caption = "axle at right angles"

    mirror(b, "z")
    for side in (-1, 1):
        wheel(b, "z", side, (-150, -30))
    b.arrow(P3(-X0, 0, 0), P3(-X0, 0, W), color="ink", width=style.VECTOR)
    b.label(P3(-X0, 0, W), "\\boldsymbol{\\omega}", pos="right", gap=3)
    b.arrow(P3(X0, 0, 0), P3(X0, 0, W), color="ink", width=style.VECTOR, dash="dashed")
    b.arrow(P3(X0, 0, 0), P3(X0, 0, -W), color="accent", width=style.CURVE)
    b.label(P3(X0, 0, -W), "\\boldsymbol{\\omega}", pos="right", gap=3)
    b.caption = "axle parallel"


assert math.isclose(float(np.linalg.norm(rim("x", 0, 0)[0])), R)
