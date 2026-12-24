"""F1, Chapter 12, fig:san-atwood. Left: an Atwood machine at the mass ratios m2/m1 = 0, 1 and 3, the blocks drawn
with areas in proportion to their masses, and an arrow for the acceleration of m1 (g down, none, g/2 up). Right:
the acceleration of m1 downward in units of g against m2/m1, (1 - x)/(1 + x) from eq:san-atwood-a, with the two
limits of ex:san-atwood-checks as dots and the line a = -g that it tends to.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib.physics import block, pulley, rope

from _f1_01 import Frame

ALT = ("Left: three Atwood machines, each a pulley hanging from a bar with a string over it and a block at each end. "
       "Over them are the ratios m2 over m1 equal to 0, 1 and 3. In the first there is no block on the right, and an "
       "arrow at m1 marked g points down. In the second the two blocks are equal, and nothing moves. In the third the "
       "block m2 is three times larger, and an arrow at m1 marked g over 2 points up. Right: a graph of a over g, from "
       "minus 1 to 1 up, against m2 over m1 from 0 to 6 across. The curve in the accent falls from 1 at 0 through 0 at "
       "1 and tends to minus 1, shown by a dashed line. Dots mark the points at 0 and 1, labelled free fall and rest.")

S = 0.30          # the side of a block of mass m1, in inches


def machine(c, x0, ratio, top=2.25):
    c.path([(x0 - 0.35, top), (x0 + 0.35, top)], color="ink", width=style.VECTOR)
    for i in range(5):
        u = x0 - 0.3 + 0.15 * i
        c.path([(u, top), (u + 0.08, top + 0.08)], color="ink", width=style.CONSTR)
    r = 0.17
    py = top - 0.28
    pulley(c, (x0, py), r=r, support=(x0, top))
    xl, xr = x0 - r, x0 + r
    y1 = 1.45 if ratio > 1 else 0.95
    rope(c, [(xl, py), (xl, y1 + S / 2)])
    block(c, (xl, y1), w=S, h=S, label=None)
    c.label((xl, y1 - S / 2), "m_1", pos="below", gap=2)
    if ratio > 0:
        s2 = S * math.sqrt(ratio)
        y2 = y1 if ratio == 1 else 0.85
        rope(c, [(xr, py), (xr, y2 + s2 / 2)])
        block(c, (xr, y2), w=s2, h=s2, label=None)
        c.label((xr, y2 - s2 / 2), "m_2", pos="below", gap=2)
    else:
        rope(c, [(xr, py), (xr, 1.55)])
    a = (1 - ratio) / (1 + ratio)
    if abs(a) > 1e-9:
        p = (xl - S / 2 - 0.1, y1 + 0.18 if a > 0 else y1 - 0.12)
        q = (p[0], p[1] - 0.45 * a)
        c.arrow(p, q, color="accent", width=style.VECTOR)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "g" if a == 1 else "g/2", pos="left", color="accent", gap=2)
    c.label((x0, top + 0.12), rf"m_2/m_1 = {ratio:g}", pos="above", gap=2)


@figure("f1-12-atwood", size=(FULL, 2.6), alt=ALT)
def atwood(c):
    for x0, ratio in ((0.45, 0), (1.45, 1), (2.5, 3)):
        machine(c, x0, ratio)
    f = Frame(c, (0.0, 6.0), (-1.1, 1.1), (3.45, 0.45, 5.2, 2.25))
    f.axes(xlabel=r"$m_2/m_1$", ylabel=r"$a/g$", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-1, 0, 1], grid=False)
    f.hline(0)
    f.hline(-1, color="ink", width=style.CTRL, dash="dashed")
    c.curve([f(6 * i / 120, (1 - 6 * i / 120) / (1 + 6 * i / 120)) for i in range(121)])
    f.mark(0, 1, color="accent", r=2.4)
    f.mark(1, 0, color="accent", r=2.4)
    c.text(f(0, 1), "free fall", pos="below right", gap=4)
    c.text(f(1, 0), "rest", pos="above right", gap=4)
