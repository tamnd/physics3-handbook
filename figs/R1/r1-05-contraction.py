"""R1, Chapter 5, fig:std-contraction. Length contraction both ways at 0.6c, in light years.

(a) A rod of one light year at rest in S': its rear end has the ct' axis x = 0.6 ct as its world line, its front end
the parallel line x - 0.6 ct = 0.8 through R = (1.25, 0.75), the first light year of the x' axis on the hyperbola
x^2 - c^2t^2 = 1. The strip between them is shaded. It crosses the x axis from 0 to 0.8.
(b) A rod of one light year at rest in S: the upright strip 0 <= x <= 1. The x' axis ct = 0.6 x leaves it at (1, 0.6),
where x' = 1.25 (1 - 0.36) = 0.8, inside the hyperbola, short of R.
"""

from _r1_05 import boost, hyperbola_side, unboost

from phb.figlib import FULL, figure, style

B = 0.6
R = unboost(B, 1.0, 0.0)
FRONT = R[0] - B * R[1]
assert abs(FRONT - 0.8) < 1e-12 and abs(boost(B, 1.0, B)[0] - 0.8) < 1e-12
T0, T1 = -0.3, 1.6

ALT = ("Two spacetime diagrams side by side, in light years. In the first, a shaded strip leans to the right "
       "between two parallel world lines: the c t prime axis and the line through R, the dot where the x prime "
       "axis meets a hyperbola that bends to the right through x equal to 1. The strip crosses the x axis from 0 "
       "to a dot labelled 0.8. In the second, an upright shaded strip runs from x equal to 0 to x equal to 1. The "
       "x prime axis rises through it and leaves it at a dot labelled 0.8, inside the hyperbola and short of R.")


def base(c):
    c.view(-0.5, 2.35, -0.45, T1 + 0.3)
    c.path([(-0.4, 0.0), (1.95, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.95, 0.0), "x", pos="right", gap=3)
    c.path([(0.0, T0), (0.0, T1 + 0.1)], color="ink", width=style.AXIS, arrow="->")
    c.label((0.0, T1 + 0.1), "ct", pos="left", gap=3)
    c.path([(-0.4, -0.4 * B), (1.9, 1.9 * B)], color="accent", width=style.VECTOR, arrow="->")
    c.label((1.9, 1.9 * B), "x'", pos="right", color="accent", gap=3)
    hyperbola_side(c, T0, 1.35, color="ink", width=style.VECTOR)
    c.tick((1.0, 0.0), (0, 1))
    c.point(R, color="accent", r=2.0)
    c.label(R, "R", pos="below right", color="accent", gap=3)


@figure("r1-05-contraction", size=(FULL, 2.6), panels=2, alt=ALT)
def contraction(a, b):
    base(a)
    pts = [(B * T0, T0), (B * T0 + FRONT, T0), (B * T1 + FRONT, T1), (B * T1, T1)]
    a.region(pts, color="accent")
    a.path([pts[0], pts[3]], color="accent", width=style.CURVE)
    a.path([pts[1], pts[2]], color="accent", width=style.CURVE)
    a.label(pts[3], "ct'", pos="above", color="accent", gap=3)
    a.point((FRONT, 0.0), color="ink", r=2.0)
    a.label((FRONT, 0.0), "0.8", pos="above left", gap=3)
    a.caption = "a rod at rest in $S'$"
    base(b)
    pts = [(0.0, T0), (1.0, T0), (1.0, T1), (0.0, T1)]
    b.region(pts, color="accent")
    b.path([pts[1], pts[2]], color="ink", width=style.CURVE)
    b.point((1.0, B), color="ink", r=2.0)
    b.label((1.0, B), "0.8", pos="above left", gap=3)
    b.caption = "a rod at rest in $S$"
