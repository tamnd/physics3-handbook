"""E4, Chapter 1, fig:bnd-wires. Two long wires: circles of Apollonius, and the capacitance per metre.

(a) Units with c = 1. Line charges -lambda at x = -c and +lambda at x = +c; the potential is proportional to
u = ln(r2/r1), with r1 and r2 the distances to -c and +c. The equipotential u is the
circle with centre x = -c coth u and radius c/|sinh u| (eq:bnd-apollonius). The wires are the circles u = +-ln 3:
centres at h = 1.25 c, radius a = 0.75 c, and h^2 - a^2 = c^2 (asserted). Thin grey circles u = +-0.3, +-0.65,
+-1.3 (eq:bnd-line-pair) outside the wires. The field lines are the circles through (+-c, 0), centre (0, k), radius
sqrt(1 + k^2), and the x axis, drawn outside the wires.
(b) C' = pi eps0 / arccosh(D/2a) (eq:bnd-two-wires) and the thin-wire form pi eps0 / ln(D/a), in pF/m, against
D/2a on a log axis from 1.2 to 100. The dot is ex:bnd-wires, D/2a = 50, C' = 6.04 pF/m (asserted).
"""

import math

import numpy as np

from _e4_01 import EPS0
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

C = 1.0
U_WIRE = math.log(3.0)
H = C / math.tanh(U_WIRE)
A = C / math.sinh(U_WIRE)
assert abs(H - 1.25) < 1e-12 and abs(A - 0.75) < 1e-12 and abs(H * H - A * A - C * C) < 1e-12

PIE = math.pi * EPS0 * 1e12


def exact(r):
    return PIE / math.acosh(r)


def thin(r):
    return PIE / math.log(2 * r)


assert abs(exact(50) - 6.04) < 0.005 and abs(thin(50) - 6.04) < 0.005
BOX = (-3.2, 3.2, -2.2, 2.2)


def outside(x, y):
    return math.hypot(x - H, y) > A and math.hypot(x + H, y) > A


def arc(cx, cy, r, n=400):
    t = np.linspace(0, 2 * math.pi, n + 1)
    return np.stack([cx + r * np.cos(t), cy + r * np.sin(t)], axis=1)


def clip(pts):
    """The parts of a polyline outside the wires and inside the box."""
    out, cur = [], []
    for x, y in pts:
        if outside(x, y) and BOX[0] <= x <= BOX[1] and BOX[2] <= y <= BOX[3]:
            cur.append((x, y))
        elif cur:
            if len(cur) > 1:
                out.append(np.array(cur))
            cur = []
    if len(cur) > 1:
        out.append(np.array(cur))
    return out


ALT = ("(a) Two grey discs, the wires, sit left and right of the centre. A dot inside each, off its centre toward "
       "the middle, marks the line charges minus lambda on the left and plus lambda on the right. Thin grey circles "
       "round each wire are the equipotentials, bigger and further out the weaker they are. Ink circles pass through "
       "both dots and cross the grey circles at right angles; the horizontal axis is one of them. (b) The "
       "capacitance per metre against D over 2a on a log axis from 1.2 to 100. The exact curve starts near 45 "
       "picofarads per metre and the dashed thin-wire curve near 32; they merge by D over 2a of about 5 and fall "
       "slowly together to a dot at 50, 6.04.")


@figure("e4-01-wires", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def wires(a, b):
    a.view(*BOX)
    for u in (0.3, 0.65, 1.3):
        for s in (1, -1):
            for p in clip(arc(-s * C / math.tanh(u), 0.0, C / math.sinh(u))):
                a.path(p, color="muted", width=style.GRID)
    for k in (-2.5, -1.2, -0.5, 0.0, 0.5, 1.2, 2.5):
        for p in clip(arc(0.0, k, math.hypot(1.0, k))):
            a.path(p, color="ink", width=style.VECTOR)
    for p in clip([(x, 0.0) for x in np.linspace(BOX[0], BOX[1], 400)]):
        a.path(p, color="ink", width=style.VECTOR)
    for s in (1, -1):
        a.circle((s * H, 0.0), A, color="ink", width=style.CURVE, fill=tint("muted", 0.75))
    a.point((C, 0.0), "+\\lambda", pos="above right", color="accent")
    a.point((-C, 0.0), "-\\lambda", pos="above left")
    a.caption = "equipotentials and field lines"

    lg = math.log10
    f = ph.Frame(b, (0.0, 2.0), (0.0, 50.0), box=(0, 0, 2.6, 1.8))
    ticks = [1, 2, 5, 10, 20, 50, 100]
    f.axes("D/2a", "C'", "", "pF/m", xticks=[lg(t) for t in ticks], xticklabels=[str(t) for t in ticks],
           yticks=[0, 10, 20, 30, 40, 50], grid=False)
    f.curve(lambda x: exact(10 ** x), lg(1.2), 2.0, color="ink", n=300)
    f.curve(lambda x: thin(10 ** x), lg(1.2), 2.0, color="ink", dash="dashed", n=300)
    f.point(lg(50), exact(50), color="accent")
    b.caption = "capacitance per metre"
