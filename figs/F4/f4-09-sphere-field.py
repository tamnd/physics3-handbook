"""F4, Chapter 9, fig:lgd-sphere-field. An insulated metal ball in a uniform field E0 along z, eq:lgd-ball.

Units a = E0 = 1, in a plane through the axis (z up). Outside the ball V = -(r - 1/r^2) cos(theta) and the field lines
are the lines of the Stokes stream function psi = sin^2(theta) (r^2/2 + 1/r), which far away is rho^2/2. (a) The field
lines with the far distances rho = 0.3 to 2.1 in steps of 0.3 from the axis (psi = rho^2/2) and the axis itself; those
with rho < 3^(1/2) = 1.732 end on the ball (psi < 1.5 on the sphere), the others pass round it (asserted for 1.5 and
1.8). The equipotentials V = +-0.5, +-1, +-1.5, +-2 are thin. All lines come from marching squares (physics.contour, 241
x 241 on the box -2.4 to 2.4) and are cut to r >= 1. The pieces of field line that reach the top of the box carry arrows
there. (b) The field strength along the axis, E0 (1 + 2 a^3/r^3) (accent), from 3 E0 at the surface, and along the
equator, E0 (1 - a^3/r^3) (dashed), from 0 at the surface, against r/a from 1 to 4; at r = 2 a they are 1.25 and 0.875
(asserted)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOX = 2.4


def psi(x, z):
    r = math.hypot(x, z)
    if r < 1e-9:
        return 0.0
    return (x / r) ** 2 * (r * r / 2 + 1 / r)


def pot(x, z):
    r = math.hypot(x, z)
    return -z * (1 - 1 / max(r, 1e-9) ** 3)


RHOS = [0.3 * k for k in range(1, 8)]
assert psi(1.0, 0.0) == 1.5 and 1.5 ** 2 / 2 < 1.5 < 1.8 ** 2 / 2
VLEV = (-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2)


def outside(lines):
    """The parts of the polylines with r >= 1."""
    out = []
    for p in lines:
        cur = []
        for q in p:
            if math.hypot(q[0], q[1]) >= 1.0:
                cur.append(q)
            elif cur:
                if len(cur) > 1:
                    out.append(np.array(cur))
                cur = []
        if len(cur) > 1:
            out.append(np.array(cur))
    return out


BOXT = (-BOX, BOX, -BOX, BOX)
FIELD = [line for rho in RHOS for line in outside(ph.contour(psi, BOXT, rho * rho / 2, 240))]
EQUI = [line for v in VLEV for line in outside(ph.contour(pot, BOXT, v, 240))]
R = np.linspace(1, 4, 301)
assert 1 + 2 / 8 == 1.25 and 1 - 1 / 8 == 0.875

ALT = ("(a) A disc, the metal ball, in a field pointing up. Far above and below, the field lines are straight and "
       "evenly spaced; near the ball they bend toward it and meet its surface at right angles, crowded at the top "
       "and the bottom, while the lines that pass by the sides bow outward round it. Thin equipotentials run across "
       "and wrap round the ball. (b) Against the distance from the centre over the radius, from 1 to 4: the "
       "highlighted field along the axis falls from 3 E0 at the surface toward E0; the dashed field along the "
       "equator rises from 0 at the surface toward E0.")


@figure("f4-09-sphere-field", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def sphere_field(a, b):
    a.view(*BOXT)
    for p in EQUI:
        a.path(p, color="muted", width=style.CONSTR)
    a.path([(0, -BOX), (0, -1)], color="ink", width=style.VECTOR)
    a.path([(0, 1), (0, BOX)], color="ink", width=style.VECTOR, arrow="->")
    for p in FIELD:
        if p[0][1] > p[-1][1]:
            p = p[::-1]
        up = p[-1][1] > BOX - 0.05
        a.path(p, color="ink", width=style.VECTOR, arrow="->" if up else None)
    a.circle((0, 0), 1.0, color="ink", width=style.CURVE, fill=tint("ink", 0.85))
    a.label((BOX, BOX), "E_0", pos="above left", gap=2, halo=True)
    a.caption = "the field lines"

    g = ph.Frame(b, (1, 4), (0, 3.2), box=(0, 0, 2.0, 1.6))
    g.axes("r/a", "E/E_0", xticks=[1, 2, 3, 4], yticks=[0, 1, 2, 3], grid=False)
    b.path([g(1, 1), g(4, 1)], color="light", width=style.GRID)
    g.curve((R, 1 + 2 / R ** 3), color="accent", width=style.CURVE)
    g.curve((R, 1 - 1 / R ** 3), color="ink", width=style.VECTOR, dash="dashed")
    b.text(g(1.6, 1 + 2 / 1.6 ** 3), "axis", pos="above right", size="small", gap=2)
    b.text(g(1.6, 1 - 1 / 1.6 ** 3), "equator", pos="below right", size="small", gap=2)
    b.caption = "the field near the ball"
