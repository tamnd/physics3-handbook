"""T1, Chapter 13, fig:rgs-throttle. One mole of gas on its way through a porous plug between two pistons.

A drawing of an idea, not to scale. Above, the mole is on the left of the plug at p1, T1 and V1. Below, it is on the
right at p2, T2 and V2. The left piston does the work p1 V1 on it, and it does the work p2 V2 on the right piston.
"""

from _t1_13 import GLASS, STEEL, rect

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph  # noqa: F401  the physics marks are registered on import

X0, P0, P1, X1, HIGH = 0.0, 1.35, 1.65, 4.0, 0.5
DOTS = [(0.08, 0.12), (0.2, 0.36), (0.33, 0.2), (0.45, 0.4), (0.58, 0.1), (0.7, 0.3), (0.83, 0.17), (0.94, 0.38)]

ALT = ("A tube with a porous plug, drawn twice. Before: a piston on the left holds one mole of dense gas against the "
       "plug, marked p 1, V 1 and T 1, and a piston on the right touches the plug. After: the left piston has "
       "reached the plug, and the mole fills a much longer part of the tube on the right, marked p 2, V 2 and T 2. "
       "Arrows show that both pistons moved to the right.")


def tube(c, y, left, right, gas, fill):
    rect(c, X0, y, X1, y + HIGH, None, color=None)
    rect(c, gas[0], y, gas[1], y + HIGH, fill, color=None)
    for u, v in DOTS:
        c.point((gas[0] + 0.06 + u * (gas[1] - gas[0] - 0.12), y + v), color="series1", r=1.3)
    rect(c, P0, y, P1, y + HIGH, tint("muted", 0.75), color="muted", width=style.CONSTR)
    for k in range(5):
        for m in range(4):
            c.point((P0 + 0.035 + 0.052 * k + 0.015 * (m % 2), y + 0.07 + 0.12 * m), color="muted", r=0.9)
    for h in (y, y + HIGH):
        c.path([(X0, h), (X1, h)], color="ink", width=style.VECTOR)
    for x, d in ((left, -1), (right, 1)):
        rect(c, min(x, x + 0.09 * d), y, max(x, x + 0.09 * d), y + HIGH, STEEL)


@figure("t1-13-throttle", size=(WIDE, 2.4), alt=ALT)
def throttle(c):
    top, low = 1.25, 0.0
    tube(c, top, 0.35, P1, (0.35, P0), tint("series1", 0.6))
    tube(c, low, P0, 3.6, (P1, 3.6), GLASS)
    c.path([(-0.35, top + 0.25), (0.2, top + 0.25)], color="ink", width=style.VECTOR, arrow="->")
    c.path([(3.75, low + 0.25), (4.3, low + 0.25)], color="ink", width=style.VECTOR, arrow="->")
    c.label((0.85, top), r"p_1,\ V_1,\ T_1", pos="below", gap=4)
    c.label((2.62, low), r"p_2,\ V_2,\ T_2", pos="below", gap=4)
    c.text((1.5, top + HIGH), "porous plug", pos="above", gap=4)
    c.text((-0.45, top + 0.25), "before", pos="left", gap=3)
    c.text((-0.45, low + 0.25), "after", pos="left", gap=3)
