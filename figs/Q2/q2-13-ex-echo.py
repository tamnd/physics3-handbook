"""Q2, Chapter 13, fig:tdp-ex-echo. Four arrows that run apart, are turned over and meet again.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import arrow, near, turn  # noqa: E402

RUN = (-55, -20, 20, 65)  # degrees that each arrow runs during the time T
LOOK = (("ink", "solid"), ("ink", "dashed"), ("accent", "dashed"), ("accent", "solid"))


def places(run):
    """The angles of one arrow from the x axis: after the first pulse, after T, after the turn by 180 degrees and at 2T."""
    b, out = turn((1, 0), 1, 0, math.pi / 2), []
    for om, d, th in ((0, 1, 0), (0, 1, math.radians(run)), (1, 0, math.pi), (0, 1, math.radians(run))):
        b = turn(b, om, d, th)
        x, y, z = arrow(b)
        assert near(z, 0, 9)
        out.append(math.atan2(y, x))
    return out


WAYS = [places(r) for r in RUN]
assert all(near(math.degrees(w[0]), -90, 6) and near(math.degrees(w[3]), 90, 6) for w in WAYS)
ALT = ("Four circles, the equator seen from above, each with the x axis to the right. Picture a: all four arrows point down. Picture b: the arrows have spread like a fan around the "
       "downward direction. Picture c: the fan is mirrored at the x axis and points up. Picture d: all four arrows point up together.")


@figure("q2-13-ex-echo", size=(FULL, 1.7), panels=4, alt=ALT)
def echo(*cs):
    for k, c in enumerate(cs):
        c.circle((0, 0), 1.0, color="muted", width=style.AXIS)
        c.arrow((-1.1, 0), (1.35, 0), color="muted", width=style.AXIS)
        c.label((1.35, 0), "x", pos="below", gap=3)
        for (col, dash), w in zip(LOOK, WAYS):
            c.arrow((0, 0), (math.cos(w[k]), math.sin(w[k])), color=col, dash=dash if k in (1, 2) else "solid", width=style.CURVE)
        c.view(-1.15, 1.5, -1.15, 1.15)
        c.caption = ("after the pulse", "time $T$", "turned over", "time $2T$")[k]
