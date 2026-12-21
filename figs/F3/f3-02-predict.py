"""F3, Chapter 2, fig:ser-predict. Four pendulums of one length, released at 10, 30, 60 and 90 degrees.

The four hang from one bar on short hooks and are drawn at their release angles, each with its dashed rest line and
the arc of its angle. The pivots are spaced so that no pendulum reaches the next (asserted). The figure shows no
periods: the reader predicts them before reading on.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ANGLES = (10, 30, 60, 90)
L = 1.6                                     # the string, the same for all four
HOOK = 0.35                                 # the pivots hang this far below the bar
BOB = 0.11
PIVOTS = (0.0, 0.85, 2.3, 4.35)
for k in range(3):                          # each bob stays clear of the next string
    assert PIVOTS[k] + L * math.sin(math.radians(ANGLES[k])) + BOB + 0.25 < PIVOTS[k + 1]

ALT = ("Four pendulums of the same length hang side by side from one horizontal bar. Each is pulled out to the right "
       "and held at its release angle from a dashed vertical line: 10 degrees, 30 degrees, 60 degrees and 90 "
       "degrees, so that the last string is horizontal. A small arc at each pivot marks the angle.")


@figure("f3-02-predict", size=(FULL, 1.9), alt=ALT)
def predict(c):
    x1 = PIVOTS[-1] + L + BOB + 0.25
    ph.ceiling(c, -0.45, x1, 0.0)
    for x0, th in zip(PIVOTS, ANGLES, strict=True):
        p = np.array([x0, -HOOK])
        c.segment((x0, 0), p, color="ink", width=style.VECTOR)
        c.segment(p, p + (0, -L - 0.2), color="muted", width=style.CTRL, dash="dashed")
        t = math.radians(th)
        q = p + L * np.array([math.sin(t), -math.cos(t)])
        c.segment(p, q, color="ink", width=style.VECTOR)
        c.circle(q, BOB, color="ink", width=style.VECTOR, fill="light")
        c.point(p, r=1.3)
        c.angle(p, p + (0, -1), q, label=f"{th}^\\circ", r=30 if th < 20 else 20)
