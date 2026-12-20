"""F3, Chapter 1, fig:vec-earth-omega. The angular velocity of the Earth and v = omega x r at the latitude 45 degrees.

The Earth is a ball of radius 1 (R) with omega along +z, from the South Pole to the North Pole, and the point at the
latitude 45 degrees in the xz plane (ex:vec-earth-speed): r = (cos 45, 0, sin 45). omega x r points along +y, to the
east, with the length cos 45 = 0.7071 times omega R; at the scale of the drawing, 328.5 m/s of the text is 0.55 units
long (asserted). The halves of the equator and of the circle of latitude that face away from the eye are dashed.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib.space import Camera

VIEW = (20, 18)
LAT = math.radians(45)
W = np.array([0.0, 0.0, 1.0])
R = np.array([math.cos(LAT), 0.0, math.sin(LAT)])
V = np.cross(W, R)
assert np.allclose(V / np.linalg.norm(V), (0, 1, 0)) and abs(np.linalg.norm(V) - 0.7071) < 1e-4
OMEGA, RE = 2 * math.pi / 86164, 6.371e6
assert abs(OMEGA * RE * math.cos(LAT) - 328.5) < 0.05
VS = 0.55 / np.linalg.norm(V)                   # the scale of the velocity arrow
EYE = Camera(*VIEW).eye

ALT = ("A ball, the Earth, with its axis drawn from the South Pole S to the North Pole N, and an arrow omega that goes "
       "on up from the North Pole along the axis. A small curved arrow round the axis shows the turn from west to "
       "east. The equator and a smaller circle of latitude in the northern half go round the ball. A point on that "
       "circle, at the latitude 45 degrees, is joined to the centre by an arrow r, and the angle of 45 degrees is "
       "marked between r and the plane of the equator. A dashed line from the axis to the point is the radius of the "
       "circle, R cos 45 degrees. From the point an arrow v = omega cross r points along the circle, to the east.")


def ring(c, z, rho, n=180):
    """A circle of latitude at the height z and the radius rho: the near half solid, the far half dashed."""
    t = np.linspace(0, 2 * math.pi, n + 1)
    pts = np.stack([rho * np.cos(t), rho * np.sin(t), np.full_like(t, z)], axis=1)
    near = pts @ EYE >= 0
    for k in range(n):
        dash = "solid" if near[k] and near[k + 1] else "dashed"
        c.path([pts[k], pts[k + 1]], color="muted", width=style.CONSTR, dash=dash)


@figure("f3-01-earth-omega", size=(3.6, 3.2), view=VIEW, alt=ALT)
def earth(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR)
    ring(c, 0.0, 1.0)
    ring(c, R[2], R[0])
    c.path([(0, 0, -1.0), (0, 0, 1.0)], color="muted", width=style.CTRL, dash="dashed")
    c.path([(0, 0, -1.25), (0, 0, -1.0)], color="ink", width=style.CTRL)
    c.text((0, 0, -1.0), "S", pos="below right", size="footnotesize")
    c.text((-0.08, 0, 1.02), "N", pos="above left", size="footnotesize")
    c.path([(0, 0, 1.0), (0, 0, 1.6)], color="ink", width=style.CURVE, arrow="->")
    c.label((0, 0, 1.6), "\\boldsymbol{\\omega}", pos="right")
    t = np.radians(np.linspace(-150, 110, 40))
    c.path(np.stack([0.16 * np.cos(t), 0.16 * np.sin(t), np.full_like(t, 1.3)], axis=1), color="ink",
           width=style.CTRL, arrow="->")
    c.path([(0, 0, 0), (1, 0, 0)], color="muted", width=style.CTRL, dash="dashed")
    c.path([(0, 0, 0), R], color="ink", width=style.VECTOR, arrow="->")
    c.label(R / 2, "\\mathbf{r}", pos="above left")
    a = np.linspace(0, LAT, 20)
    c.path(np.stack([0.32 * np.cos(a), 0 * a, 0.32 * np.sin(a)], axis=1), color="ink", width=style.CTRL)
    c.label((0.36 * math.cos(LAT / 2), 0, 0.36 * math.sin(LAT / 2)), "45^\\circ", pos="left", gap=1)
    c.path([(0, 0, R[2]), R], color="ink", width=style.CTRL, dash="dashed")
    c.label((R[0] * 0.3, 0, R[2]), "R\\cos 45^\\circ", pos="above left", gap=2)
    c.point(R, r=2.0)
    c.path([R, R + VS * V], color="accent", width=style.CURVE, arrow="->")
    c.label(R + VS * V, "\\mathbf{v} = \\boldsymbol{\\omega} \\times \\mathbf{r}", pos="right", color="accent")
