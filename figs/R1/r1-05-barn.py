"""R1, Chapter 5, fig:std-barn and ex:std-barn. The pole of 10 m and the barn of 6 m at 0.8c, in metres.

(a) The frame S of the barn: the doors are the upright lines x = 0 (front) and x = 6 (back). The pole moves at 0.8c
(gamma = 5/3) and is 6 m long, so it fills the strip between x = 0.8 ct and x = 6 + 0.8 ct. The doors shut at
F = (0, 0) and B = (6, 0), at ct = 0, as the rear end passes the front door and the front end the back door.
(b) The frame S' of the pole: the pole rests from x' = 0 to x' = 10. The barn moves at -0.8c and is 3.6 m long; its
front door is x' = -0.8 ct' and its back door x' = 3.6 - 0.8 ct'. By eq:lrt-boost, F is (0, 0) and B is
(gamma 6, -gamma 0.8 6) = (10, -8): the back door shuts at ct' = -8 m as the front end passes it, and the front door at
ct' = 0, behind the rear end.
"""

from _r1_05 import boost

from phb.figlib import FULL, figure, style

BETA, LP, LB = 0.8, 10.0, 6.0
G = 1 / (1 - BETA ** 2) ** 0.5
xb, ctb = boost(BETA, LB, 0.0)
assert abs(LP / G - LB) < 1e-12 and abs(xb - 10) < 1e-12 and abs(ctb + 8) < 1e-12 and abs(LB / G - 3.6) < 1e-12
T0, T1 = -10.0, 4.0
X0, X1 = -3.6, 13.0

ALT = ("Two spacetime diagrams side by side, in metres. In the first, the frame of the barn, the front door and the "
       "back door are upright lines at x equal to 0 and 6. A shaded strip 6 metres wide, labelled pole, leans to "
       "the right through them. Dots F and B on the two doors at c t equal to 0 mark the shutting of the doors, "
       "with the strip between them. In the second, the frame of the pole, the pole is an upright shaded strip "
       "from x prime equal to 0 to 10, and the two doors are lines that lean to the left, 3.6 metres apart. The dot "
       "B on the back door lies at the front end of the strip at c t prime equal to minus 8, and the dot F on the "
       "front door at the rear end at c t prime equal to 0.")


def frame_axes(c, xname, tname):
    c.path([(X0, 0.0), (X1, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0.0, T0), (0.0, T1 + 0.4)], color="ink", width=style.AXIS, arrow="->")
    c.label((X1, 0.0), xname, pos="right", gap=3)
    c.label((0.0, T1 + 0.4), tname, pos="right", gap=4)


@figure("r1-05-barn", size=(FULL, 3.0), panels=2, alt=ALT)
def barn(a, b):
    a.view(X0 - 0.3, X1 + 1.2, T0 - 1.4, T1 + 1.3)
    a.region([(BETA * T0, T0), (LB + BETA * T0, T0), (LB + BETA * T1, T1), (BETA * T1, T1)], color="accent")
    frame_axes(a, "x", "ct")
    a.path([(LB, T0), (LB, T1)], color="ink", width=style.CURVE)
    a.tick((LB, 0.0), (0, 1))
    a.label((LB, 0.0), "6", pos="below right", size="footnotesize", gap=2.6)
    a.point((0.0, 0.0), color="ink", r=2.2)
    a.label((0.0, 0.0), "F", pos="below left", gap=4)
    a.point((LB, 0.0), color="ink", r=2.2)
    a.label((LB, 0.0), "B", pos="above right", gap=3)
    a.text((LB + BETA * T1, T1), "pole", pos="right", color="accent", gap=3)
    a.text((0.0, T0), "front", pos="left", gap=3)
    a.text((LB, T0), "back", pos="right", gap=3)
    a.caption = "frame of the barn"
    b.view(X0 - 0.3, X1 + 1.2, T0 - 1.4, T1 + 1.3)
    b.region([(0.0, T0), (LP, T0), (LP, T1), (0.0, T1)], color="accent")
    frame_axes(b, "x'", "ct'")
    b.path([(-BETA * T1, T1), (-BETA * T0, T0)], color="ink", width=style.CURVE)
    b.path([(LB / G - BETA * T1, T1), (LB / G - BETA * T0, T0)], color="ink", width=style.CURVE)
    for x in (LP,):
        b.tick((x, 0.0), (0, 1))
    b.label((LP, 0.0), "10", pos="below right", size="footnotesize", gap=2.6)
    b.tick((0.0, -8.0), (1, 0))
    b.label((0.0, -8.0), "-8", pos="left", size="footnotesize", gap=2.6)
    b.point((0.0, 0.0), color="ink", r=2.2)
    b.label((0.0, 0.0), "F", pos="below left", gap=4)
    b.point((xb, ctb), color="ink", r=2.2)
    b.label((xb, ctb), "B", pos="right", gap=4)
    b.text((LP, T1), "pole", pos="right", color="accent", gap=3)
    b.text((-BETA * T0, T0), "front", pos="below", gap=3)
    b.text((LB / G - BETA * T0, T0), "back", pos="below", gap=3)
    b.caption = "frame of the pole"
