"""R1, Chapter 6, fig:twn-outbound and ex:twn-outbound. The trip on the diagram of the outbound frame S', in years and
light years.

In S' the Earth moves at -0.8c along x' = -0.8 ct'. The star moves at -0.8c along x' = 2.4 - 0.8 ct' and reaches the
traveller, at rest at x' = 0, at ct' = 3 (CTP_TURN of _r1_06). The traveller then chases the Earth at 0.97561c and meets
it at x' = -13.33, ct' = 16.67 (XP_MEET, CTP_MEET). The star is dashed up to ct' = 6.
"""

from _r1_05 import axes_st
from _r1_06 import BETA, CTP_MEET, CTP_TURN, D, G, XP_MEET

from phb.figlib import figure, style

TOP = 17.6
X_STAR0 = D / G
assert round(X_STAR0, 1) == 2.4

ALT = ("A spacetime diagram of the outbound frame, with x prime across from minus 14 to 3 light years and c t prime up "
       "from 0 to 17 years. The world line of the Earth leaves the origin and leans to the left, reaching x prime "
       "equal to minus 13.33 at 16.67 years. A dashed line, the star, starts at x prime equal to 2.4 and leans to the "
       "left, crossing the time axis at 3 years. The world line of the traveller runs up the time axis from 0 to 3 "
       "years, then leans far to the left and meets the Earth at x prime equal to minus 13.33 and c t prime equal to "
       "16.67 years.")


def tick_label(c, p, n, d, pos):
    c.tick(p, n)
    c.label(p, d, pos=pos, size="footnotesize", gap=2.6, tick=True)


@figure("r1-06-outbound", size=(3.2, 3.6), alt=ALT)
def outbound(c):
    c.view(-15.5, 10.0, -2.0, TOP + 1.6)
    axes_st(c, -14.6, 3.2, -0.6, TOP, xname="", yname="")
    c.text((3.45, 0.0), "$x'$ (light years)", pos="right", gap=3)
    c.text((0.0, TOP + 0.25), "$ct'$ (years)", pos="right", gap=4)
    for x in (-12, -8, -4):
        tick_label(c, (float(x), 0.0), (0, 1), str(x), "below")
    for y in (4, 8, 12, 16):
        tick_label(c, (0.0, float(y)), (1, 0), str(y), "right")
    c.path([(0.0, 0.0), (XP_MEET, CTP_MEET)], color="ink", width=style.VECTOR)
    c.path([(X_STAR0, 0.0), (X_STAR0 - BETA * 6.0, 6.0)], color="ink", width=style.CTRL, dash="dashed")
    c.path([(0.0, 0.0), (0.0, CTP_TURN), (XP_MEET, CTP_MEET)], color="accent", width=style.VECTOR)
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.point((0.0, CTP_TURN), color="accent", r=2.2)
    c.point((XP_MEET, CTP_MEET), color="ink", r=2.2)
    c.label((0.0, CTP_TURN), "3", pos="below left", color="accent", gap=3)
    c.text((XP_MEET, CTP_MEET), "meeting", pos="above", gap=4)
    c.text((-0.8 * 9.0, 9.0), "Earth", pos="below left", gap=4)
    c.text((-9.0, CTP_TURN + 9.0 / 0.97561), "traveller", pos="above right", color="accent", gap=4)
    c.text((X_STAR0 - BETA * 1.5, 1.5), "star", pos="above right", gap=3)
