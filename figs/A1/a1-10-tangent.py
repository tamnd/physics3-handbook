"""A1, Chapter 10, fig:mwy-tangent. The geometry of the tangent points (der:mwy-radial-velocity, eq:mwy-tangent),
drawn to scale in kiloparsecs for the galactic longitude l = 30 degrees.

The disk is seen from the north galactic pole, so it turns clockwise. C is the centre and S the Sun, R0 = 8.2 kpc
from it (the dashed arc is part of the orbit of the Sun). The line of sight leaves the Sun at the angle l from the
direction of the centre. It crosses the circle of radius R at the point P, where the gas moves at v_c(R) at right
angles to CP, at the angle alpha from the line of sight. Nearest to the centre it touches the circle of radius
R0 sin l = 4.1 kpc at the tangent point T, where CT is at right angles to the line of sight and the gas moves
straight along it. The arrows of the velocities have a common scale: v0 = 230 km/s, and v_c = 225 km/s at T and at P
(ex:mwy-tangent finds 225 km/s at T).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_10 import R0

L = math.radians(30)
C = np.array([0.0, 0.0])
S = np.array([0.0, -R0])
D = np.array([-math.sin(L), math.cos(L)])     # the direction of the line of sight
T = S + R0 * math.cos(L) * D
P = S + 4.0 * D
R_P = float(np.hypot(*P))
K = 2.6 / 230.0                                # the length of an arrow per km/s


def clockwise(p: np.ndarray) -> np.ndarray:
    """The unit vector of the motion of the gas at p, on a clockwise circle about C."""
    return np.array([p[1], -p[0]]) / np.hypot(*p)


assert abs(np.hypot(*T) - R0 * math.sin(L)) < 1e-9 and abs(np.dot(T - C, D)) < 1e-9
assert np.allclose(clockwise(T), D)

ALT = ("A diagram to scale of part of the disk seen from above. The centre C is at the top and the Sun S below it, "
       "8.2 kiloparsecs away, on a dashed arc of its orbit, with an arrow for its velocity v0 pointing left. A line "
       "of sight leaves the Sun at the angle l, 30 degrees, to the left of the direction of the centre. It passes a "
       "point P on a circle of radius R, where an arrow for the velocity of the gas, at right angles to the radius, "
       "makes the angle alpha with the line of sight. Farther on, the line of sight just touches a smaller circle of "
       "radius R0 sin l at the tangent point T, where the radius from C meets it at a right angle and the arrow of "
       "the velocity of the gas lies along the line of sight.")


def arc(c, r: float, a0: float, a1: float, **kw):
    c.arc((0, 0), r, a0, a1, **kw)


@figure("a1-10-tangent", size=(WIDE, 3.0), alt=ALT)
def tangent(c):
    arc(c, R0, 195, 345, color="muted", width=style.CTRL, dash="dashed")
    arc(c, R_P, 180, 360, color="muted", width=style.CONSTR)
    arc(c, R0 * math.sin(L), 150, 390, color="ink", width=style.CTRL)
    c.path([S, S + 11.5 * D], color="accent", width=style.CURVE)
    c.text(S + 11.5 * D, "line of sight", pos="above", gap=2, color="accent")
    c.path([S, C], color="muted", width=style.CONSTR)
    c.path([C, T], color="ink", width=style.CTRL)
    c.path([C, P], color="muted", width=style.CONSTR, dash="dashed")
    c.right_angle(T, C, S)
    c.angle(S, C, S + D, "l", r=26)
    c.arrow(S, S + K * 230 * np.array([-1.0, 0.0]), label="v_0", pos="below")
    out = (T - C) / np.hypot(*T)
    c.arrow(T + 0.45 * out, T + 0.45 * out + K * 225 * clockwise(T), label=r"v_\mathrm{c}", pos="left")
    c.arrow(P, P + K * 225 * clockwise(P), label=r"v_\mathrm{c}(R)", pos="above left")
    c.angle(P, P + D, P + clockwise(P), r"\alpha", r=20)
    c.point(C, "C", pos="above right")
    c.point(S, "S", pos="below right")
    c.point(T, "T", pos=75)
    c.point(P, "P", pos="right")
    c.label(0.5 * (C + T), r"R_0 \sin l", pos=120, gap=3)
    c.label(0.5 * (C + S) + (0, -1.5), "R_0", pos="right", gap=2)
    c.label(R_P * np.array([math.cos(math.radians(300)), math.sin(math.radians(300))]), "R", pos="below right")
    ph.dimension(c, (4.5, 1.2), (6.5, 1.2), r"2\ \mathrm{kpc}")
