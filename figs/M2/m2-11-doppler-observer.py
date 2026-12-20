"""M2, Chapter 11, fig:wsp-doppler-observer. Position against time for the crests of a source at rest (at x = 0) and
for two observers. Each crest is a line x = v (t - n T), units v = 1, T = 1. An observer at rest at x = 3 meets one
crest each period (ink dots). An observer who moves toward the source at v_obs = v/2 from x = 8 meets the crests at
the rate (v + v_obs)/lambda = 1.5 per period (accent dots). In the window 0 <= t <= 8 the program counts 9 and 13
meetings, so 8 and 12 periods between the first and the last: the ratio 1.5. The two lines end at x = 3 and x = 4,
so their names at the right do not touch."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of position x against time t. Parallel grey lines rising to the right are the crests that move "
       "away from a source at x equal to 0 at the speed v. A horizontal line is an observer at rest; dots mark the "
       "crests it meets, one each period. A line that slopes down is an observer who moves toward the source at "
       "half the speed of sound; its dots, where it meets the crests, are closer together in time.")

T1 = 8.0
X_REST, X0, UO = 3.0, 8.0, 0.5


@figure("m2-11-doppler-observer", size=(FULL, 2.6), aspect="auto", alt=ALT)
def observer(c):
    f = ph.Frame(c, (0, T1), (0, 8.5), box=(0, 0, 6.6, 3.6))
    f.axes("t", "x", xticks=[0, 2, 4, 6, 8], yticks=[0, 2, 4, 6, 8], grid=False,
           xticklabels=["0", "2T", "4T", "6T", "8T"], yticklabels=["0", "2\\lambda", "4\\lambda", "6\\lambda",
                                                                  "8\\lambda"])
    for n in range(-9, 8):
        t0, t1 = max(0.0, float(n)), min(T1, n + 8.5)
        if t1 > t0:
            c.path([f(t0, t0 - n), f(t1, t1 - n)], color="muted", width=style.CONSTR)
    rest = [X_REST + n for n in range(-9, 9) if 0 <= X_REST + n <= T1]          # meets crest n at t = x + n
    c.path([f(0, X_REST), f(T1, X_REST)], color="ink", width=style.VECTOR)
    for t in rest:
        f.point(t, X_REST, color="ink", r=1.8)
    # moving observer x = X0 - UO t meets crest n when t - n = X0 - UO t -> t = (X0 + n)/(1 + UO)
    mov = [(X0 + n) / (1 + UO) for n in range(-8, 9) if 0 <= (X0 + n) / (1 + UO) <= T1]
    c.path([f(0, X0), f(T1, X0 - UO * T1)], color="accent", width=style.CURVE)
    for t in mov:
        f.point(t, X0 - UO * t, color="accent", r=1.8)
    assert len(rest) == 9 and len(mov) == 13      # 8 and 12 periods between the first and the last
    assert abs((mov[1] - mov[0]) - 1 / (1 + UO)) < 1e-12
    c.text(f(T1, X_REST), "observer at rest", pos="right")
    c.text(f(T1, X0 - UO * T1), "observer moving toward the source", pos="right")
    c.text(f(1.6, 0.3), "crests", pos="right", color="mutedtext")
