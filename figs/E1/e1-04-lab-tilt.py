"""E1, Chapter 4, fig:pot-tray-tilt. The lab of the salt-water tray: what a box that does not stand level does.

The tray, the tins and the battery are those of fig:pot-tray-setup: a tray 30 cm by 20 cm, tins of radius 2.5 cm
with their centres at (7.5, 10) and (22.5, 10) cm, at 9 V and 0 V, and walls that carry no current. In a thin layer
of depth d the current per unit width is sigma d E, so with no charge piling up the potential obeys
div(d grad V) = 0, not Laplace's equation, unless d is the same all over. The box is tilted along its long side, so
d grows linearly with x. The equation is solved by red-black over-relaxation on a grid of 2.5 mm cells, with the
depth of each face between two nodes as its weight and the edges of the tins as true circles (solve_tray, the same
solver as in fig:pot-tray-setup).

(a) The change in V when the depth goes from 0.8 cm at the left wall to 1.2 cm at the right wall (a tilt of 4 mm
over 30 cm, under one degree), along the centre line y = 10 cm and along the line y = 17.5 cm. The shallow side
near the + tin has the larger resistance, so more of the 9 V is lost there and V falls everywhere between the tins.
The change is 0 in the tins and largest near the middle: -0.21 V at the centre, -0.245 V at x = 15 cm on y = 17.5 cm.
(b) The reading at the centre (15, 10) against the difference in depth between the right and the left wall. The
symmetry argument of the lab gives 4.5 V only for a level box. The reading moves by about 0.05 V for each mm of
difference, so 4 mm moves it by 0.21 V, as much as the 0.2 V that the lab allows. Tilting the other way gives
9 V minus the value, by the mirror symmetry of the tray.
"""

import math

import numpy as np
from _e1_04 import bilinear

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, H = 30.0, 20.0
P, M, R = (7.5, 10.0), (22.5, 10.0), 2.5


def solve_tray(h: float, dl: float = 1.0, dr: float = 1.0, tol: float = 1e-9):
    """V in the tray as a function f(x, y). It solves div(d grad V) = 0, with the depth d of the water going linearly
    from dl at the left wall to dr at the right wall (Laplace's equation when dl = dr), by red-black over-relaxation
    on a grid with the step h. The tins are true circles (the Shortley-Weller rule): where the link from a node to a
    neighbour crosses the edge of a tin at the part t of the step, the neighbour is replaced by the potential of the
    tin at the crossing, and the difference quotient by the one for the shorter link. The grid error then falls as h^2;
    a staircase of whole cells leaves an error that falls only as h, 0.015 V at x = 14 cm with h = 2.5 mm. The walls
    mirror the node inside them."""
    nx, ny = int(round(W / h)) + 1, int(round(H / h)) + 1
    xs = np.linspace(0, W, nx)
    X, Y = np.meshgrid(xs, np.linspace(0, H, ny))
    plus, minus = np.hypot(X - P[0], Y - P[1]) <= R, np.hypot(X - M[0], Y - M[1]) <= R
    fixed = plus | minus
    ts, vbs = [], []
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):          # the links to the left, right, lower, upper node
        t, vb = np.ones_like(X), np.zeros_like(X)
        for (cx, cy), vc in ((P, 9.0), (M, 0.0)):
            b, q = (X - cx) * dx + (Y - cy) * dy, (X - cx) ** 2 + (Y - cy) ** 2 - R * R
            s = (-b - np.sqrt(np.maximum(b * b - q, 0.0))) / h   # the part of the step to the edge of the tin
            hit = (q > 0) & (b * b >= q) & (s > 0) & (s <= 1) & (s < t)
            t, vb = np.where(hit, s, t), np.where(hit, vc, vb)
        ts.append(t)
        vbs.append(vb)
    tl, tr, td, tu = ts

    def depth(x):
        return dl + (dr - dl) * x / W
    cs = [depth(X - tl * h / 2) / (tl * (tl + tr)), depth(X + tr * h / 2) / (tr * (tl + tr)),
          depth(X) / (td * (td + tu)), depth(X) / (tu * (td + tu))]
    total = sum(cs)
    bound = sum(np.where(t < 1, c * vb, 0.0) for c, t, vb in zip(cs, ts, vbs))
    gl, gr, gd, gu = (np.where(t < 1, 0.0, c) for c, t in zip(cs, ts))
    v = np.where(plus, 9.0, np.where(minus, 0.0, 4.5))
    jj, ii = np.mgrid[0:ny, 0:nx]
    red, black = ((ii + jj) % 2 == 0) & ~fixed, ((ii + jj) % 2 == 1) & ~fixed
    omega = 2 / (1 + math.sin(math.pi / nx))
    for _ in range(20000):
        change = 0.0
        for mask in (red, black):
            p = np.pad(v, 1, mode="reflect")
            avg = (gl * p[1:-1, :-2] + gr * p[1:-1, 2:] + gd * p[:-2, 1:-1] + gu * p[2:, 1:-1] + bound) / total
            new = v + omega * (avg - v)
            change = max(change, float(np.abs(new - v)[mask].max()))
            v = np.where(mask, new, v)
        if change < tol:
            return bilinear(v, (0.0, W, 0.0, H))
    raise RuntimeError("the relaxation did not converge")


GRID = 0.25                                                             # the grid step, cm
LEVEL = solve_tray(GRID)
TILT = solve_tray(GRID, 0.8, 1.2)
STEPS = [0.0, 0.1, 0.2, 0.3, 0.4]                                      # dr - dl in cm, about a mean of 1 cm
CENTRE = {s: (LEVEL if s == 0 else TILT if s == 0.4 else solve_tray(GRID, 1 - s / 2, 1 + s / 2))(15, 10)
          for s in STEPS}

assert abs(LEVEL(15, 10) - 4.5) < 0.005 and abs(LEVEL(14, 10) - 5.25) < 0.005      # as in fig:pot-tray-setup
assert round(TILT(15, 10) - LEVEL(15, 10), 2) == -0.21                              # -0.21 V at the centre
assert abs(TILT(15, 17.5) - LEVEL(15, 17.5) + 0.245) < 0.002                      # -0.245 V near the wall
assert all(abs(CENTRE[s] - 4.5 + 0.52 * s) < 0.02 for s in STEPS)                   # about 0.05 V per mm

ALT = ("Two panels about a box of salt water that does not stand level, so the water is 0.8 centimetres deep at the "
       "left wall and 1.2 centimetres at the right. The first is a graph of the change in the potential that the "
       "tilt makes, against the position x across the tray from 0 to 30 centimetres, along the centre line and "
       "along a line near the wall. The change is zero in the two tins and dips to about minus 0.2 volts between "
       "them, a little more near the wall than on the centre line. The second is a graph of the reading at the "
       "centre of the tray against the difference in depth between the two ends, from minus 4 to plus 4 "
       "millimetres. The points lie on a straight line that falls through 4.5 volts at zero difference, by about "
       "0.05 volts for each millimetre, so 4 millimetres move the reading by about 0.2 volts.")


@figure("e1-04-lab-tilt", size=(0.95 * FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_tilt(a, b):
    f = ph.Frame(a, (0, 30), (-0.3, 0.05), box=(0, 0, 3.0, 2.0))
    for x0, x1 in ((P[0] - R, P[0] + R), (M[0] - R, M[0] + R)):
        a.region([f(x0, -0.3), f(x1, -0.3), f(x1, 0.05), f(x0, 0.05)], color="muted", k=0.85)
    f.axes("x", r"\Delta V", "cm", "V", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[-0.3, -0.2, -0.1, 0],
           yticklabels=["-0.3", "-0.2", "-0.1", "0"], grid=True)
    f.curve(lambda x: TILT(x, 10.0) - LEVEL(x, 10.0), 0, 30, color="accent", n=600)
    f.curve(lambda x: TILT(x, 17.5) - LEVEL(x, 17.5), 0, 30, color="ink", dash="dashed", n=300)
    a.text(f(26.8, -0.19), r"$y = 10\,\mathrm{cm}$", pos="center", color="accent", size="footnotesize", halo=True)
    a.text(f(26.8, -0.25), r"$y = 17.5\,\mathrm{cm}$", pos="center", size="footnotesize", halo=True)
    a.caption = r"the change in $V$ from the tilt"

    g = ph.Frame(b, (-0.45, 0.45), (4.2, 4.8), box=(0, 0, 2.6, 2.0))
    g.axes(r"\Delta d", r"V(15, 10)", "mm", "V", xticks=[-0.4, -0.2, 0, 0.2, 0.4],
           xticklabels=["-4", "-2", "0", "2", "4"], yticks=[4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8],
           yticklabels=["4.2", "4.3", "4.4", "4.5", "4.6", "4.7", "4.8"], grid=True, xat=4.2)
    b.region([g(-0.45, 4.3), g(0.45, 4.3), g(0.45, 4.7), g(-0.45, 4.7)], color="muted", k=0.88)
    pts = sorted([(s, CENTRE[s]) for s in STEPS] + [(-s, 9.0 - CENTRE[s]) for s in STEPS if s > 0])
    b.path(g.pts([p[0] for p in pts], [p[1] for p in pts]), color="accent", width=style.CURVE)
    for s, v in pts:
        g.point(s, v, color="accent")
    b.text(g(-0.42, 4.31), r"$\pm 0.2\,\mathrm{V}$", pos="right", size="footnotesize")
    b.caption = "the reading at the centre"
