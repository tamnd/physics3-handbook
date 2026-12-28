"""Q2, Chapter 1, fig:wfn-ex-tube. Two slits with a short metal tube behind each, one at the potential V_0 and one at
zero. A scheme, not to scale. Electrons fly from left to right.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A scheme from the side. Three arrows on the left are the electron beam. It meets an upright wall with two "
       "slits, slit 2 above and slit 1 below. Behind each slit a short tube of the length l lies along the beam. The"
       " upper tube is marked V 0 and the lower one 0. On the right stands the screen.")


@figure("q2-01-ex-tube", size=(WIDE, 1.9), alt=ALT)
def ex_tube(c):
    for y in (-1.0, 0.0, 1.0):
        c.arrow((-1.6, y), (-0.5, y), color="ink")
    for y0, y1 in ((-1.8, -0.85), (-0.55, 0.55), (0.85, 1.8)):
        c.polygon([(0, y0), (0.16, y0), (0.16, y1), (0, y1)], fill="ink", color=None)
    for y, col, name in ((0.7, "accent", "V_0"), (-0.7, "ink", "0")):
        for s in (1, -1):
            c.segment((0.7, y + 0.24 * s), (2.7, y + 0.24 * s), color=col, width=1.6)
        c.arrow((0.3, y), (3.3, y), color="muted", width=style.CTRL)
        c.label((2.7, y + 0.24), name, pos="above right", color=col, gap=1)
    ph.dimension(c, (0.7, 0.94), (2.7, 0.94), "l", offset=0.35)
    c.label((0, 0.7), "2", pos="left")
    c.label((0, -0.7), "1", pos="left")
    c.segment((6.4, -1.8), (6.4, 1.8), color="ink", width=style.CURVE)
    c.text((6.4, 1.8), "screen", pos="left", size="footnotesize", gap=5)
