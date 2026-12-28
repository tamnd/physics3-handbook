"""Q2, Chapter 7, fig:agm-side-step. A step to the side changes the distance by s^2/2r and the direction by s/r.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import near  # noqa: E402

R, S = 8.0, 2.6
assert near(math.hypot(R, S) - R, S * S / (2 * R), 1)
ALT = ("A long line of the length r goes to the right from a centre. At its end a short red arrow s points straight up. A second line "
       "leads from the centre to the tip of the arrow. An arc around the centre with the radius r crosses this line shortly before "
       "the tip. The piece beyond the arc is s squared over 2 r, and the angle between the lines is s over r.")


@figure("q2-07-side-step", size=(FULL, 1.75), alt=ALT)
def step(c):
    a = math.atan2(S, R)
    q = (R * math.cos(a), R * math.sin(a))
    c.segment((0, 0), (R, 0), color="ink", width=style.VECTOR)
    c.segment((0, 0), q, color="ink", width=style.VECTOR)
    c.segment(q, (R, S), color="accent", width=2.4)
    c.arrow((R, 0), (R, S), color="accent", width=style.CURVE)
    c.arc((0, 0), R, -4, math.degrees(a) + 6, color="muted", width=style.CTRL, dash="dashed")
    c.arc((0, 0), 2.2, 0, math.degrees(a), color="ink", width=style.CTRL)
    c.point((0, 0), color="ink", r=2.2)
    c.label((2.2 * math.cos(a / 2), 2.2 * math.sin(a / 2)), "s/r", pos="right", size="footnotesize", gap=4)
    c.label((R / 2, 0), "r", pos="below", size="footnotesize", gap=3)
    c.label((R, S / 2), "s", pos="right", size="footnotesize", gap=4)
    m = ((q[0] + R) / 2, (q[1] + S) / 2)
    c.segment((m[0] - 0.05, m[1] + 0.08), (m[0] - 0.75, m[1] + 0.35), color="muted", width=style.CTRL)
    c.label((m[0] - 0.75, m[1] + 0.35), "s^2/2r", pos="left", size="footnotesize", gap=2)
