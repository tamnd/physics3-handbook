"""E1, Chapter 1, fig:chg-ground-flow. Grounding works both ways.

A metal sphere on an insulating stand is connected to the ground by a wire. (a) A negative rod near the sphere pushes
free electrons through the wire down into the ground; the near side of the sphere is left positive. (b) A positive
rod near the sphere pulls electrons up from the ground into the sphere; they gather on the near side. The arrows
along the wire show the direction in which the electrons move.
"""

from _e1_01 import NEG, ground, ring_signs, rod, sign, sphere

from phb.figlib import FULL, figure, style

C, R = (0.55, 0.0), 0.55      # the sphere
XW = 1.55                     # the ground wire
YG = -1.6                     # the top of the ground symbol
CASES = [(-1, "negative rod"), (+1, "positive rod")]

ALT = ("Two panels of a metal sphere connected to the ground by a wire. In the first, a negative rod is near the "
       "sphere, and the arrows show electrons flowing from the sphere down into the ground. In the second, a positive "
       "rod is near the sphere, and the arrows show electrons flowing from the ground up into the sphere.")


def panel(c, s):
    """s is the sign of the rod; the electrons in the wire move down for a negative rod and up for a positive rod."""
    rod(c, -1.75, -0.11, -0.25, 0.11, s, n=5)
    sphere(c, C, R, stand=1.0)
    ring_signs(c, C, R - 0.13, 3, -s, a0=125, a1=235)       # induced charge on the near side, opposite to the rod
    c.path([(C[0] + R, 0.0), (XW, 0.0), (XW, YG)], color="ink", width=style.CTRL)
    ground(c, (XW, YG))
    down = s < 0
    for y in (-0.35, -1.05):
        y0, y1 = (y + 0.2, y - 0.2) if down else (y - 0.2, y + 0.2)
        c.arrow((XW + 0.17, y0), (XW + 0.17, y1), color=NEG, width=style.VECTOR)
        sign(c, (XW - 0.13, y), -1)
    c.text((XW + 0.3, -0.7), "electrons", pos="right", size="footnotesize", color=NEG)
    c.text((XW, YG - 0.3), "ground", pos="below", size="footnotesize")
    assert down == (s < 0)
    c.caption = dict(CASES)[s]


@figure("e1-01-ground-flow", size=(FULL, 2.3), panels=2, alt=ALT)
def ground_flow(a, b):
    panel(a, -1)
    panel(b, +1)
