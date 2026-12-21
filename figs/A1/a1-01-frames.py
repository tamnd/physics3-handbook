"""A1, Chapter 1, fig:sky-frames. The horizon frame (s-hat to the south point, z-hat to the zenith) and the equator
frame (m-hat to the equator on the meridian, p-hat to the north celestial pole), drawn in the plane of the meridian.
The east vector e-hat points out of the page and belongs to both. A turn by 90 degrees - phi about e-hat takes z-hat
to p-hat and s-hat to m-hat.

With e-hat out of the page the frames are right-handed (s x e = z, m x e = p) only with the south on the left, so
the drawing is the meridian seen from the east. The vectors are those of der:sky-rotation, m = sin(phi) s +
cos(phi) z and p = -cos(phi) s + sin(phi) z, for phi = 35 degrees.
"""

import math

import numpy as np

import _a1_01 as k
from phb.figlib import WIDE, figure

PHI = 35.0
f = math.radians(PHI)
# the page: x to the right (north), y up, and out of the page the third axis
s3, z3, e3 = np.array([-1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])
m3 = math.sin(f) * s3 + math.cos(f) * z3
p3 = -math.cos(f) * s3 + math.sin(f) * z3
assert np.allclose(np.cross(s3, e3), z3) and np.allclose(np.cross(m3, e3), p3)


def ang(a, b):
    return math.degrees(math.acos(float(np.clip(a @ b, -1, 1))))


assert abs(ang(z3, p3) - (90 - PHI)) < 1e-9 and abs(ang(s3, m3) - (90 - PHI)) < 1e-9
s, z, m, p = (v[:2] for v in (s3, z3, m3, p3))

ALT = ("The plane of the meridian seen from the east, with the south point S on the left, the north point N on "
       "the right and the horizon between them. From the observer O, four unit vectors: s hat to the south, z hat "
       "up to the zenith, m hat up to the left at 90 degrees minus phi above the south, toward the celestial "
       "equator, and p hat up to the right at phi above the north, toward the pole. The angle from z hat to p hat "
       "and the angle from s hat to m hat are both 90 degrees minus phi. The east vector e hat, at O, points out of "
       "the page.")


@figure("a1-01-frames", size=(WIDE, 2.6), alt=ALT)
def frames(c):
    O = np.zeros(2)
    R = 1.25
    c.arc(O, R, 0, 180, color="muted", width=0.4)
    k.horizon(c, -1.45, -0.3, 0.0, depth=0.1, gap=0.12)          # no hatches under O, where the labels go
    k.horizon(c, 0.3, 1.45, 0.0, depth=0.1, gap=0.12)
    c.path([(-0.3, 0.0), (0.3, 0.0)], color="ink", width=k.HORIZON)
    c.text((-R, 0), "S", pos="above left", gap=2)
    c.text((R, 0), "N", pos="above right", gap=2)
    c.text((0, R), "Z", pos="above", gap=2)
    c.text(R * p, "pole", pos="above right", gap=2, color="muted")
    c.text(R * m, "equator", pos="above left", gap=2, color="muted")
    c.segment(O, R * p, color="muted", width=0.4, dash="dashed")
    c.segment(O, R * m, color="muted", width=0.4, dash="dashed")
    # the angles of 90 - phi between z and p, and between s and m
    c.arc(O, 0.52, 90 - (90 - PHI), 90, color="ink", width=0.5)
    c.label(0.52 * np.array([math.cos(math.radians(90 - (90 - PHI) / 2)), math.sin(math.radians(90 - (90 - PHI) / 2))]),
            r"90^\circ - \phi", pos=90 - (90 - PHI) / 2, gap=2, halo=True)
    c.arc(O, 0.52, 180 - (90 - PHI), 180, color="ink", width=0.5)
    a = math.radians(180 - (90 - PHI) / 2)
    c.label(0.52 * np.array([math.cos(a), math.sin(a)]), r"90^\circ - \phi", pos=180 - (90 - PHI) / 2, gap=2,
            halo=True)
    # the vectors
    for v, name, col in ((s, r"\hat{\mathbf{s}}", "ink"), (z, r"\hat{\mathbf{z}}", "ink"),
                         (m, r"\hat{\mathbf{m}}", "accent"), (p, r"\hat{\mathbf{p}}", "accent")):
        c.arrow(O, 0.9 * v, color=col, width=1.2)
        c.label(0.9 * v, name, pos="auto", color=col, gap=2)
    # e out of the page: a dot in a circle at O
    c.circle(O, 0.06, color="ink", width=0.8, fill="white")
    c.point(O, r=1.2)
    c.label(O, r"\hat{\mathbf{e}}", pos="below right", gap=5, halo=True)
    c.label(O, "O", pos="below left", gap=5, halo=True)
