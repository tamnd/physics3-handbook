"""Q2, Chapter 7, fig:agm-parity. Cuts of |Y| through the axis z for l = 1, 2, 3 with m = 0.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import lobes, theta, zeros  # noqa: E402

ALT = ("Three cuts through the axis z. a: two lobes like balls, the upper one red with a plus sign and the lower one white with a minus "
       "sign. b: two long red lobes with plus signs along the axis and two small white lobes with minus signs at the sides. c: a long "
       "red lobe with a plus sign at the top and a long white one with a minus sign at the bottom. Of the four small lobes at the "
       "sides the upper two are white with minus signs and the lower two are red with plus signs.")


@figure("q2-07-parity", size=(FULL, 2.45), panels=3, share=False, alt=ALT)
def parity(a, b, c):
    for p, l in ((a, 1), (b, 2), (c, 3)):
        p.view(-1.5, 1.5, -2.35, 2.45)
        p.arrow((0, -2.3), (0, 2.35), color="ink", width=style.AXIS, layer=0)
        p.label((0, 2.35), "z", pos="right", size="footnotesize", gap=4)
        k = 2.1 / theta(3, 0, 0)
        cuts = [0] + zeros(l, 0) + [180]
        for t0, t1 in zip(cuts, cuts[1:]):
            mid = 0 if t0 == 0 else 180 if t1 == 180 else (t0 + t1) / 2
            plus = theta(l, 0, mid) > 0
            sides = [(-t1, t1)] if t0 == 0 else [(t0, 360 - t0)] if t1 == 180 else [(t0, t1), (360 - t1, 360 - t0)]
            for u0, u1 in sides:
                line = lobes(lambda t: k * abs(theta(l, 0, abs(t))), u0, u1, 90)
                p.path(line, color="ink", width=style.VECTOR, closed=True, fill="accent!45" if plus else "white", layer=1)
                far = max(line, key=lambda q: math.hypot(*q))
                h = 0.62
                p.label((h * far[0], h * far[1]), "+" if plus else "-", pos="center", size="footnotesize")
        p.caption = f"$l = {l}$"
