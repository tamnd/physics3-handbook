"""E1, Chapter 4, fig:pot-eq-plates. The equipotentials and the field lines of two long parallel plates.

A cut across two long plates, each a strip x in [-2, 2], at y = +0.5 (charge +sigma per area) and y = -0.5 (-sigma).
The potential is the sum of the closed-form potentials of the two strips (_e1_04.strip_potential, units 2k = 1), and
the field is minus its gradient. The field lines start on the positive plate at equal steps of the flux that leaves
it (from each face), so their density shows the size of the field, and they are traced by RK4 until they reach the
negative plate or leave the box. The equipotentials are drawn at the levels 0, +-V0/4, +-V0/2, +-3V0/4, with V0 the
potential at the middle of the positive plate.
"""

import numpy as np
from _e1_04 import grad, line_with_arrow, strip_potential, trace

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, YP = 2.0, 0.5
BOX = (-3.3, 3.3, -1.75, 1.75)


def V(x, y):
    return strip_potential(x, y, -A, A, YP) - strip_potential(x, y, -A, A, -YP)


def E(x, y):
    return -grad(V, x, y)


V0 = V(0.0, YP)
assert abs(V(0.0, 0.0)) < 1e-12 and abs(V(0.0, -YP) + V0) < 1e-9
# between the plates, far from the edges, the field is close to uniform: V0 / 0.5 within a few per cent
assert abs(E(0.0, 0.0)[1] / (-2 * V0) - 1) < 0.05
LEVELS = [k * V0 / 4 for k in (-3, -2, -1, 0, 1, 2, 3)]

ALT = ("A cut through two long parallel plates, the positive plate above and the negative plate below. Between the "
       "plates the field lines are straight, evenly spaced and go from the top plate down to the bottom plate, and "
       "the dashed equipotentials are straight lines parallel to the plates and evenly spaced. Near the ends of the "
       "plates the lines bow outward, and a few field lines leave the top face of the positive plate and curve round "
       "the ends to the bottom face of the negative plate.")


def seeds(n_lines):
    """The starting points on the positive plate at equal steps of the flux, on its lower face then its upper face."""
    xs = np.linspace(-A + 1e-3, A - 1e-3, 801)
    d = 1e-3
    down = np.array([-E(x, YP - d)[1] for x in xs])      # the flux density out of the lower face
    up = np.array([E(x, YP + d)[1] for x in xs])         # out of the upper face
    faces = [(xs, np.clip(down, 0, None), YP - 2 * d, -1), (xs, np.clip(up, 0, None), YP + 2 * d, 1)]
    total = sum(np.trapezoid(f, x) for x, f, _, _ in faces)
    out = []
    for x, f, y, side in faces:
        cum = np.r_[0, np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(x))]
        m = cum[-1] / total * n_lines
        for k in range(int(round(m))):
            out.append((float(np.interp((k + 0.5) / round(m) * cum[-1], cum, x)), y, side))
    return out


@figure("e1-04-eq-plates", size=(FULL, 2.8), alt=ALT)
def eq_plates(c):
    c.view(*BOX)
    for lev in LEVELS:
        for pts in ph.contour(V, BOX, lev, n=180):
            c.path(pts, color="muted", width=style.CTRL, dash="dashed")
    S = seeds(26)
    assert 2 <= sum(1 for s in S if s[2] > 0) <= 6       # a few lines leave the outer face
    for x, y, _ in S:
        pts = trace(E, (x, y), BOX, stop=lambda p: abs(p[1] + YP) < 0.012 and abs(p[0]) <= A, h=0.01)
        line_with_arrow(c, pts, at=0.45)
    c.path([(-A, YP), (A, YP)], color="accent", width=2.4)
    c.path([(-A, -YP), (A, -YP)], color="ink", width=2.4)
    c.label((A, YP), "+Q", pos="right", color="accent", gap=4)
    c.label((A, -YP), "-Q", pos="right", gap=4)
    c.label((BOX[0] + 0.05, 0.0), r"V = 0", pos="above right", size="footnotesize", color="mutedtext", halo=True)
