"""E1, Chapter 4, fig:pot-opening. A tray of salt water with two round electrodes joined to a 9 V battery.

The potential in the water is computed, not drawn by hand. In a thin layer of salt water the current density is
proportional to the field, and no charge piles up in the water, so V obeys Laplace's equation in the plane of the
tray. The walls of the tray let no current through, so the normal derivative of V is zero on them. The electrodes
are held at 9 V and 0 V. _e1_04.relax solves this on a grid of 5 mm cells by over-relaxation. The equipotentials are
drawn at 1, 2, ..., 8 V, and the field lines follow -grad V from the + electrode to the - electrode.
The tray is 30 cm by 20 cm, the electrodes 2.5 cm in radius with their centres 15 cm apart.
"""

import math

import numpy as np
from _e1_04 import bilinear, grad, line_with_arrow, relax, trace

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

W, H, h = 30.0, 20.0, 0.5            # the tray (cm) and the cell of the grid
P, M, R = (7.5, 10.0), (22.5, 10.0), 2.5
V0 = 9.0

nx, ny = int(W / h) + 1, int(H / h) + 1
X, Y = np.meshgrid(np.linspace(0, W, nx), np.linspace(0, H, ny))
plus = np.hypot(X - P[0], Y - P[1]) <= R
minus = np.hypot(X - M[0], Y - M[1]) <= R
V, SWEEPS = relax(plus | minus, np.where(plus, V0, 0.0))
BOX = (0.0, W, 0.0, H)
f = bilinear(V, BOX)
assert abs(f(15.0, 10.0) - 4.5) < 0.05          # the middle is at half the voltage, by symmetry
assert abs(f(15.0, 19.9) - 4.5) < 0.05


def efield(x, y):
    return -grad(f, x, y, 0.05)


ALT = ("A rectangular tray of salt water seen from above, with a round electrode on the left joined to the plus "
       "terminal of a 9 volt battery and a round electrode on the right joined to the minus terminal. Dashed curves "
       "join the points at 1, 2, up to 8 volts; they curve round the electrodes and are straight in the middle. "
       "Solid lines with arrows run from the left electrode to the right one and cross each dashed curve at a right "
       "angle.")


@figure("e1-04-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    c.rounded_rect(-0.6, -0.6, W + 0.6, H + 0.6, 1.0, color="ink", width=style.CURVE, fill=tint("muted", 0.88))
    for lev in range(1, 9):
        for pts in ph.contour(f, BOX, float(lev), n=120):
            if len(pts) > 1:
                c.path(pts, color="muted", width=style.CTRL, dash="dashed")
        # the label of each equipotential near the bottom wall
        a, b = 0.0, W
        for _ in range(50):
            m = (a + b) / 2
            if f(m, 1.2) > lev:
                a = m
            else:
                b = m
        c.label((a, 1.2), rf"{lev}\,\mathrm{{V}}", pos="center", size="footnotesize", color="mutedtext",
                halo=True, tick=True)
    n = 14
    for i in range(n):
        t = 2 * math.pi * (i + 0.5) / n
        s = (P[0] + (R + 0.3) * math.cos(t), P[1] + (R + 0.3) * math.sin(t))
        pts = trace(efield, s, (0.05, W - 0.05, 0.05, H - 0.05), h=0.15,
                    stop=lambda p: math.hypot(p[0] - M[0], p[1] - M[1]) < R + 0.3)
        line_with_arrow(c, pts, at=0.5 if abs(math.sin(t)) > 0.3 else 0.35)
    for ctr, col, sign in ((P, "accent", "+"), (M, "ink", "-")):
        c.circle(ctr, R, color=col, width=style.CURVE, fill=tint(col, 0.75))
        c.label(ctr, sign, pos="center", color=col, gap=0)
    # the wires and the battery above the tray
    yb = H + 3.2
    ph.wire(c, [P, (P[0], yb), (12.5, yb)])
    ph.battery(c, (17.5, yb), (12.5, yb), r"9\ \mathrm{V}", cells=1, size=0.8, plate=1.1, side=-1)
    ph.wire(c, [(17.5, yb), (M[0], yb), M])
    c.label((P[0], P[1] - R), r"9\ \mathrm{V}", pos="below", gap=3, color="accent", halo=True)
    c.label((M[0], M[1] - R), r"0\ \mathrm{V}", pos="below", gap=3, halo=True)
    assert SWEEPS < 20000
