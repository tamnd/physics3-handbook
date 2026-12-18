"""M1, Chapter 6, fig:energy-diagram-general (moving figure energy-diagram-general). A potential energy U(x) (any
units) with a steep wall on the left, a well, a hill and a flat part on the right, and three energy lines. E1 lies in
the well only, E2 lies below the top of the hill and above the flat part, and E3 lies above the hill. The allowed
regions, where U(x) <= E, are shaded along each line, and the turning points of E1 and E2 are marked. On the site the
reader drags the line E; the turning points follow, and a ball moves in the well with 1/2 m v^2 = E - U(x)."""

import math

from _m1_06 import Frame, roots

from phb.figlib import FULL, figure, style, tint


def U(x):
    return (2.5 * math.exp(-2.5 * (x - 0.6)) - 1.5 * math.exp(-(x - 1.9) ** 2 / 0.35)
            + 1.4 * math.exp(-(x - 4.0) ** 2 / 0.6) + 1.8)


X0, X1 = 0.35, 7.0
E1, E2, E3 = 0.9, 2.4, 3.6
TOP = max(U(X0 + (4.0 - X0) * i / 4000) for i in range(4000) if X0 + (4.0 - X0) * i / 4000 > 3.0)
BOTTOM = min(U(1.0 + i / 1000) for i in range(2000))
assert BOTTOM < E1 < E2 < TOP < E3, (BOTTOM, TOP)
assert U(X1) < E2  # the flat part on the right lies below E2
R1 = roots(lambda x: U(x) - E1, X0, X1)
R2 = roots(lambda x: U(x) - E2, X0, X1)
R3 = roots(lambda x: U(x) - E3, X0, X1)
assert len(R1) == 2 and len(R2) == 3 and len(R3) == 1, (R1, R2, R3)

ALT = ("An energy diagram: a curve of potential energy against position, with a steep wall on the left, a well, a "
       "hill and a level part on the right. Three horizontal energy lines cross it. The lowest, E1, meets the curve "
       "only at the two sides of the well, at x1 and x2. The middle one, E2, meets the curve on the wall, on the left "
       "side of the hill at x3 and on its right side at x4, so it has two shaded allowed parts. The top one, E3, lies "
       "above the hill and meets only the wall. A ball sits in the well at the height of E1.")


@figure("m1-06-energy-diagram-general", size=(FULL, 3.0), alt=ALT)
def diagram(c):
    f = Frame(c, (0.0, 7.3), (0.0, 4.4), (0, 0, 9.2, 4.6))
    f.axes(xlabel="x", ylabel="U", xticks=(), yticks=(), grid=False)
    xs = [X0 + (X1 - X0) * i / 600 for i in range(601)]
    pts = [f(x, U(x)) for x in xs if U(x) <= 4.3]
    c.curve(pts, color="ink")
    lines = [(E1, R1, [(R1[0], R1[1])], "series1", "E_1"),
             (E2, R2, [(R2[0], R2[1]), (R2[2], 7.25)], "series2", "E_2"),
             (E3, R3, [(R3[0], 7.25)], "series3", "E_3")]
    band = 0.11
    for E, rs, parts, col, name in lines:
        c.segment(f(0.0, E), f(7.25, E), color=col, width=style.VECTOR)
        for a, b in parts:
            p, q = f(a, E), f(b, E)
            c.polygon([(p[0], p[1] - band), (q[0], q[1] - band), q, p], fill=tint(col, 0.6), color=None)
        c.label(f(7.25, E), name, pos="right", color=col)
    names = {E1: ["x_1", "x_2"], E2: [None, "x_3", "x_4"]}
    for E, rs, _, col, _ in lines[:2]:
        for x, nm in zip(rs, names[E]):
            c.point(f(x, E), color=col)
            if nm:
                c.helper(f(x, E), f(x, 0))
                c.label(f(x, 0), nm, pos="below", gap=2.6)
    # a ball in the well at the energy E1, on its way down the left side
    xb = 0.5 * (R1[0] + R1[1]) - 0.18
    p = f(xb, U(xb))
    c.circle((p[0], p[1] + 0.11), 0.1, color="ink", width=style.VECTOR, fill=tint("muted", 0.3))
