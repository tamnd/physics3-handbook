"""E1, Chapter 4, fig:pot-mean-value. The potential at a point of empty space is the mean of the potentials round it.

The potential is that of the tray of fig:pot-opening (30 cm by 20 cm, electrodes of radius 2.5 cm at (7.5, 10) and
(22.5, 10) cm at 9 V and 0 V, insulating walls), computed by solve_tray on a grid of 2.5 mm cells with the edges of the
electrodes as true circles, the model of fig:pot-tray-setup. (a) The node (12.5, 14) cm and its four neighbours 1 cm
away, with their computed values: 6.01 V at the node, and 6.60, 5.41, 6.15 and 5.89 V at the left, right, bottom
and top neighbours, whose mean is 6.01 V (eq:pot-mean-value). (b) V on the circle of radius 2 cm round the same
point, against the angle theta from the +x direction, counterclockwise: it runs from 4.80 V to 7.31 V, and its mean
is 6.0139 V against 6.0138 V at the centre.
"""

import math

import numpy as np
from _e1_04 import bilinear

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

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


f = solve_tray(0.25)

C0, RC = (12.5, 14.0), 2.0
V0 = f(*C0)
NB = {"left": f(11.5, 14.0), "right": f(13.5, 14.0), "below": f(12.5, 13.0), "above": f(12.5, 15.0)}
TH = np.linspace(0.0, 360.0, 721)
VC = np.array([f(C0[0] + RC * math.cos(math.radians(t)), C0[1] + RC * math.sin(math.radians(t))) for t in TH])
MEAN = float(VC[:-1].mean())
assert abs(V0 - 6.01) < 0.005 and abs(sum(NB.values()) / 4 - V0) < 0.005
assert abs(MEAN - V0) < 0.01
assert VC.min() < 4.85 and VC.max() > 7.2           # the caption: from about 4.8 V to 7.3 V

ALT = ("Two panels. The first is a node of a square grid with its four neighbours at the step h, labelled with "
       "their potentials from the tray of salt water: 6.01 volts at the node, and 6.60, 5.41, 6.15 and 5.89 volts "
       "at the neighbours, whose mean is 6.01 volts. The second is a graph of the potential on a circle of radius 2 "
       "centimetres round the same point, against the angle from 0 to 360 degrees. It rises to about 7.3 volts and "
       "falls to about 4.8 volts, and a dashed line at its mean, 6.01 volts, passes through a dot at the value at the "
       "centre.")


@figure("e1-04-mean-value", size=(FULL, 2.4), panels=2, share=False, ratios=(1.0, 1.5), alt=ALT)
def mean_value(a, b):
    a.view(-1.6, 1.6, -1.5, 1.5)
    for t in (-1.0, 0.0, 1.0):
        a.path([(-1.5, t), (1.5, t)], color="muted", width=style.GRID)
        a.path([(t, -1.4), (t, 1.4)], color="muted", width=style.GRID)
    pos = {"left": (-1.0, 0.0), "right": (1.0, 0.0), "below": (0.0, -1.0), "above": (0.0, 1.0)}
    for k, p in pos.items():
        a.point(p, color="ink", r=2.4)
        a.label(p, f"{NB[k]:.2f}", pos={"left": "above", "right": "above", "below": "right",
                                         "above": "right"}[k], size="footnotesize")
    a.point((0, 0), color="accent", r=2.8)
    a.label((0, 0), f"{V0:.2f}", pos="above right", color="accent", size="footnotesize")
    a.label((0.5, 0.0), "h", pos="below", size="footnotesize")
    a.caption = r"$V_0$ and its four neighbours, in volts"
    g = ph.Frame(b, (0, 360), (4, 8), box=(0, 0, 3.6, 2.2))
    g.axes(r"\theta", "V", "°", "V", xticks=[0, 90, 180, 270, 360], yticks=[4, 5, 6, 7, 8])
    g.curve((TH, VC), color="accent")
    b.path([g(0, MEAN), g(360, MEAN)], color="ink", width=style.CTRL, dash="dashed")
    g.point(180, V0, color="ink")
    b.label(g(180, V0), r"V_0", pos="below right", size="footnotesize", halo=True)
    b.text(g(330, MEAN), "mean", pos="above", size="footnotesize", halo=True)
    b.caption = r"$V$ on a circle of radius $2\,\mathrm{cm}$"
