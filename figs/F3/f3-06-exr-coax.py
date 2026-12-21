"""F3, Chapter 6, fig:dvc-exr-coax. The cross-section of the coaxial cable of exr:dvc-coax.

a = 0.45 mm, b = 1.5 mm and c = 1.8 mm, drawn to scale. The inner wire carries the current out of the page (dots), the
tube between b and c carries it back into the page (crosses). Three radii from the centre are marked a, b and c.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

A, B, C = 0.45, 1.5, 1.8
assert A < B < C

ALT = ("The cross-section of a coaxial cable: a small shaded disc at the centre, the inner wire of radius a, marked "
       "with dots for a current out of the page; an empty gap; and a shaded ring between the radii b and c, the "
       "outer tube, marked with crosses for a current into the page. Three lines from the centre mark the radii a, "
       "b and c.")


def dot(c, p):
    c.circle(p, 0.07, color="ink", width=style.AXIS, fill="white")
    c.point(p, r=0.8)


def cross(c, p):
    c.circle(p, 0.07, color="ink", width=style.AXIS, fill="white")
    d = 0.05
    c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color="ink", width=style.AXIS)
    c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color="ink", width=style.AXIS)


@figure("f3-06-exr-coax", size=(3.6, 2.2), alt=ALT)
def coax(c):
    c.view(-2.6, 2.6, -1.95, 1.95)
    t = np.linspace(0, 2 * math.pi, 145)
    ring = np.vstack([np.stack([C * np.cos(t), C * np.sin(t)], 1), np.stack([B * np.cos(t), B * np.sin(t)], 1)[::-1]])
    c.path(ring, color=None, closed=True, fill=tint("ink", 0.8), layer=0)
    c.circle((0, 0), C, color="ink", width=style.VECTOR)
    c.circle((0, 0), B, color="ink", width=style.VECTOR)
    c.circle((0, 0), A, color="ink", width=style.VECTOR, fill=tint("accent", 0.8))
    dot(c, (0, 0))
    for k in range(8):
        s = math.radians(22.5 + 45 * k)
        cross(c, ((B + C) / 2 * math.cos(s), (B + C) / 2 * math.sin(s)))
    for r, ang, name in ((A, 90.0, "a"), (B, 200.0, "b"), (C, -45.0, "c")):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        c.arrow((0, 0), r * u, color="ink", width=style.CTRL)
        c.label(r * u, name, pos={"a": "above", "b": "left", "c": "right"}[name], gap=3)
