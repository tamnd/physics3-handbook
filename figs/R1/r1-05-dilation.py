"""R1, Chapter 5, fig:std-dilation. Time dilation both ways at 0.6c, in years and light years.

Clock A rests at the origin of S (the ct axis) and clock B at the origin of S', x = 0.6 ct. The hyperbola
c^2t^2 - x^2 = 1 passes the first year of each, Q = (0, 1) for A and P = (0.75, 1.25) for B.
(a) In S: the line ct = 1 through Q touches the hyperbola at Q and crosses the world line of B at (0.6, 1), where
B reads 1.25 (1 - 0.36) = 0.8.
(b) In S': the line ct - 0.6 x = 0.8 through P is parallel to the x' axis and touches the hyperbola at P
(der:std-tangent); it crosses the world line of A at ct = 0.8.
"""

from _r1_05 import boost, hyperbola_up, unboost

from phb.figlib import FULL, figure, style

B = 0.6
P = unboost(B, 0.0, 1.0)
Q = (0.0, 1.0)
CROSS_A = (B * 1.0, 1.0)                 # where ct = 1 meets the world line of B
CROSS_B = (0.0, P[1] - B * P[0])         # where the tangent at P meets the world line of A
assert abs(boost(B, *CROSS_A)[1] - 0.8) < 1e-12 and abs(CROSS_B[1] - 0.8) < 1e-12
TOP = 1.75

ALT = ("Two spacetime diagrams side by side, in years and light years. In each, the world line of clock A runs up "
       "the time axis, the world line of clock B leans to the right, and a hyperbola bends upward through Q, at c t "
       "equal to 1 on the world line of A, and through P, at the first year of B. In the first, a dashed horizontal "
       "line through Q touches the hyperbola there and crosses the world line of B at a dot labelled 0.8, below "
       "P. In the second, a dashed line through P, tilted like the x prime axis, touches the hyperbola at P and "
       "crosses the world line of A at a dot labelled 0.8, below Q.")


def base(c):
    c.view(-0.55, 1.75, -0.25, TOP + 0.3)
    c.path([(-0.35, 0.0), (1.45, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.45, 0.0), "x", pos="right", gap=3)
    c.path([(0.0, 0.0), (0.0, TOP)], color="ink", width=style.CURVE)
    c.path([(0.0, 0.0), (B * TOP, TOP)], color="accent", width=style.CURVE)
    c.text((0.0, TOP), "A", pos="above", gap=3)
    c.text((B * TOP, TOP), "B", pos="above", color="accent", gap=3)
    hyperbola_up(c, -0.35, 1.4, color="ink", width=style.VECTOR)
    c.point(Q, color="ink", r=2.2)
    c.label(Q, "Q", pos="above left", gap=3)
    c.point(P, color="accent", r=2.2)
    c.label(P, "P", pos="below right", color="accent", gap=3)


@figure("r1-05-dilation", size=(FULL, 2.7), panels=2, alt=ALT)
def dilation(a, b):
    base(a)
    a.path([(-0.35, 1.0), (1.45, 1.0)], color="ink", width=style.CTRL, dash="dashed")
    a.point(CROSS_A, color="accent", r=2.0, hollow=True)
    a.label(CROSS_A, "0.8", pos="below right", color="accent", gap=3)
    a.caption = "in $S$"
    base(b)
    b.path([(-0.35, CROSS_B[1] - B * 0.35), (1.45, CROSS_B[1] + B * 1.45)], color="accent", width=style.CTRL,
           dash="dashed")
    b.point(CROSS_B, color="ink", r=2.0, hollow=True)
    b.label(CROSS_B, "0.8", pos="below right", gap=3)
    b.caption = "in $S'$"
