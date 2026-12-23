"""S15, Chapter 2, fig:wrk-spring (sec:wrk-graphs), the still of the moving figure wrk-area at its start values. A
hand (a grip) stretches a spring of k = 200 N/m slowly from its natural length (the dotted line) by x = 0.10 m, and
pulls with F = k x = 20 N (SPRING_* of _s15_02a.py). (a), on top: the wall, the spring, the grip and the pull of the
hand as an ink arrow, with the extension x marked below. (b), below: the graph of F against x on the axes of the
moving figure, x to 0.20 m and F to 80 N, with the line F = k x and the triangle under it up to 0.10 m shaded: its
area is the work W = k x^2 / 2 = 1.0 J. One canvas holds both parts, so they share one scale across, 28 cm of the
drawing per metre. The origin of the graph lies under the natural length, and a dashed line drops from the grip to
the corner of the triangle.
"""

from _s15_02a import SPRING_K, SPRING_W1, SPRING_X1

from phb.figlib import figure, style
from phb.figlib import physics as ph


F1 = SPRING_K * SPRING_X1
assert f"{F1:.0f}" == "20" and f"{SPRING_W1:.1f}" == "1.0"

SX = 28.0            # cm of the drawing per metre, across
OX = 3.2             # the natural length of the spring: the end of the spring and the origin of the graph
XE = OX + SX * SPRING_X1
SY = 4.6             # the height of the spring above the x axis of the graph
GW, GH = 0.45, 0.7   # the grip
KP = 0.05            # cm per newton for the pull of the hand

ALT = ("Two parts, one above the other. (a) A spring runs from a hatched wall on the left to a small grip marked"
       " hand. A dotted vertical line marks the natural length of the spring, and a double arrow marks the "
       "extension x from that line to the grip. An arrow F points right from the grip. (b) A graph of the pull F"
       " in newtons, from 0 to 80, against x in metres, from 0 to 0.20, with k = 200 N/m written at the top "
       "right. The origin lies under the dotted line. A straight line F = k x rises from the origin to 40 "
       "newtons at 0.20 metres. The triangle under it from 0 to 0.10 metres is shaded and marked W. A dashed "
       "line drops from the grip to a dot at 20 newtons and 0.10 metres, the corner of the triangle.")


@figure("s15-02-spring", size=(4.6, 3.0), alt=ALT)
def spring(c):
    c.text((-0.5, SY + 0.9), "(a)", pos="right")
    ph.wall(c, 0, SY - 0.55, SY + 0.55, side="left")
    ph.spring(c, (0, SY), (XE, SY), coils=8, width=0.32, lead=0.25)
    c.path([(XE, SY - GH / 2), (XE + GW, SY - GH / 2), (XE + GW, SY + GH / 2), (XE, SY + GH / 2)], color="ink",
           width=style.CTRL, closed=True, fill="light")
    c.text((XE + GW / 2, SY + GH / 2), "hand", pos="above")
    c.arrow((XE + GW, SY), (XE + GW + KP * F1, SY), color="ink", width=style.VECTOR, label="F", pos="right")
    c.path([(OX, SY - 0.45), (OX, SY + 0.55)], color="muted", width=style.CTRL, dash="dotted")
    ph.dimension(c, (OX, SY - 0.75), (XE, SY - 0.75), "x")
    c.text((-0.5, 3.35), "(b)", pos="right")
    f = ph.Frame(c, (0, 0.20), (0, 80), box=(OX, 0, OX + SX * 0.20, 3.0))
    f.axes("x", "F", "m", "N", xticks=[0, 0.05, 0.10, 0.15, 0.20], yticks=[0, 20, 40, 60, 80], over=(0.3, 0.3))
    c.region([f(0, 0), f(SPRING_X1, 0), f(SPRING_X1, F1)], color="accent", k=style.REGION_STRONG)
    c.path([f(0, 0), f(0.20, SPRING_K * 0.20)], color="accent", width=style.CURVE)
    c.path([(XE, SY - GH / 2 - 0.05), f(SPRING_X1, F1)], color="muted", width=style.CTRL, dash="dashed")
    c.point(f(SPRING_X1, F1), r=2.0)
    c.label(f(0.17, SPRING_K * 0.17), "F = k x", pos="above left", color="accent")
    c.label(f(0.072, 6), "W", pos="center")
    c.label(f(0.20, 76), r"k = 200\,\mathrm{N/m}", pos="left")
