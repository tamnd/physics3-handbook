"""Q2, Chapter 1, fig:wfn-far-screen. A scheme, not to scale: an electron leaves the slits with the sideways momentum p_x and
lands on a far screen at the angle p_x/p. The curve on the screen is both(t) of _q2_01, the pattern of two slits.
"""

import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01 import GAP, both  # noqa: E402

ALT = ("A scheme from the side. On the left a wall with two narrow slits. From the middle between them a straight line "
       "rises at a small angle theta to a screen far away on the right. An arrow p along the line has a level part and "
       "a short upright part p x. To the right of the screen a curve with stripes under a broad hump is drawn along the "
       "screen, marked as the square of Phi.")


@figure("q2-01-far-screen", size=(WIDE, 2.4), alt=ALT)
def far_screen(c):
    for y0, y1 in ((-1.9, -0.28), (-0.16, 0.16), (0.28, 1.9)):
        c.polygon([(-0.14, y0), (0, y0), (0, y1), (-0.14, y1)], fill="ink", color=None)
    c.segment((0, 0), (6.6, 0), color="muted", dash="dashed", width=style.CTRL)
    y = 1.32
    c.segment((0, 0), (6.6, y), color="muted", width=style.CTRL)
    tip = (3.4, 3.4 * y / 6.6)
    c.arrow((0, 0), tip, color="accent")
    c.arrow((3.4, 0), tip, color="series2")
    c.label((1.7, 1.7 * y / 6.6), "p", pos="above", color="accent", gap=4)
    c.label((3.4, 0.34), "p_x", pos="right", color="series2", gap=4)
    ph.angle_arc(c, (0, 0), (6.6, 0), (6.6, y), r"\theta", r=1.6) if hasattr(ph, "angle_arc") else c.label(
        (1.9, 0.18), r"\theta", pos="center")
    c.segment((6.6, -1.9), (6.6, 1.9), color="ink", width=style.CURVE)
    c.point((6.6, y), r=2.2)
    c.curve([(6.6 + 0.42 * both(k / 300 * 2.9 * GAP), k / 300 * 1.85) for k in range(-300, 301)], color="series2")
    c.label((8.3, 0.1), r"|\Phi|^2", pos="right", color="series2", gap=2)
    c.text((6.6, -1.9), "screen", pos="left", size="footnotesize", gap=5)
