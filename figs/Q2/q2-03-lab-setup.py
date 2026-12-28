"""Q2, Chapter 3, fig:tnl-lab-setup. The lab from the side, to scale but for the curve of the lens: a right-angle prism
with short faces of 25 mm on a plano-convex lens on black paper, a phone that lies screen down on a stack of books
and sticks out to the left of the prism, and the eye that looks down at 45 degrees. One unit is 20 mm.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import RL  # noqa: E402

H = 0.885                                                            # half of the long face, 17.7 mm
TOP = 0.36                                                           # the lens and the long face above the paper
SCREEN = TOP + 4.0                                                   # the phone, 80 mm above the prism
assert f"{17.7 ** 2 / 2 / RL:.2f}" == "0.30" and abs(20 * H - 17.7) < 0.1
ALT = ("Seen from the side. A flat lens with its curved side up lies on a strip of black paper. A prism stands on it "
       "with its long face down and its right angle up. To the left a phone lies on a stack of books with its screen "
       "down and sticks out towards the prism. A ray of light leaves the screen, goes down to the right at 45 "
       "degrees, enters the left short face, is reflected at the long face and leaves through the right short face, "
       "up to an eye.")


@figure("q2-03-lab-setup", size=(FULL, 2.7), alt=ALT)
def lab_setup(c):
    c.polygon([(-9, -0.12), (3.6, -0.12), (3.6, 0), (-9, 0)], fill="muted!50", color="muted", width=style.AXIS)
    c.polygon([(-2.2, 0), (2.2, 0), (2.2, 0.06), (-2.2, 0.06)], fill="ink!85", color="ink", width=style.AXIS)
    arc = [(-1.4 + 2.8 * i / 60, 0.18 + (TOP - 0.18) * (1 - (-1 + i / 30) ** 2)) for i in range(61)]
    c.polygon([(-1.4, 0.06), (1.4, 0.06), *reversed(arc)], fill="accent!40", color="accent", width=style.AXIS)
    c.polygon([(-H, TOP), (H, TOP), (0, TOP + H)], fill="accent!15", color="accent", width=style.VECTOR)
    step = SCREEN / 4
    for i in range(4):
        c.polygon([(-9, step * i), (-6, step * i), (-6, step * (i + 1)), (-9, step * (i + 1))], fill="muted!40",
                  color="ink", width=style.AXIS)
    c.polygon([(-9, SCREEN), (-2.5, SCREEN), (-2.5, SCREEN + 0.4), (-9, SCREEN + 0.4)], fill="ink!75", color="ink",
              width=style.AXIS)
    c.segment((-5.9, SCREEN - 0.03), (-2.7, SCREEN - 0.03), color="accent", width=style.CURVE)
    c.path([(-4, SCREEN - 0.05), (0, TOP)], color="ink", width=style.VECTOR)
    c.arrow((-2.6, TOP + 2.6), (-2, TOP + 2), color="ink", width=style.VECTOR)
    c.arrow((0, TOP), (2.75, TOP + 2.75), color="ink", width=style.VECTOR)
    e = (3.1, TOP + 3.1)
    c.circle(e, 0.32, fill="white", color="ink", width=style.VECTOR)
    c.circle((e[0] - 0.14, e[1] - 0.14), 0.12, fill="ink", color="ink", width=style.AXIS)
    c.text((-4.2, SCREEN + 0.4), "phone, screen down", pos="above", size="footnotesize", gap=3)
    c.text((-7.5, step * 1.5), "books", pos="center", size="footnotesize")
    c.text((H * 0.6, TOP + H * 0.45), "prism", pos="right", size="footnotesize", gap=6)
    c.text((1.4, 0.24), "lens", pos="right", size="footnotesize", gap=4)
    c.text((e[0], e[1] + 0.32), "eye", pos="above", size="footnotesize", gap=3)
