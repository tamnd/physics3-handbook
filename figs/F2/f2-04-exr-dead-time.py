"""F2, Chapter 4, fig:dis-exr-dead-time (exr:dis-dead-time). Simulated random events over 5 ms at the true rate
1000 per second (seed 20261282: a Poisson number of events of mean 5, spread uniformly). Each counted event starts a
dead period of 0.1 ms, shaded; an event inside a dead period is drawn as a hollow tick and is not counted, and it does
not extend the dead period. The asserts check that two events are missed and that no event lies so near the end of
a dead period that the picture would be hard to read.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TAU = 0.1   # ms
_RNG = np.random.default_rng(20261282)
EVENTS = np.sort(_RNG.uniform(0, 5, _RNG.poisson(5)))
COUNTED, MISSED = [], []
for _t in EVENTS:
    if COUNTED and _t < COUNTED[-1] + TAU:
        MISSED.append(float(_t))
    else:
        COUNTED.append(float(_t))
assert len(EVENTS) == 9 and len(MISSED) == 2
assert all(abs(t - max(c for c in COUNTED if c <= t) - TAU) > 0.015 for t in EVENTS if t > COUNTED[0])

ALT = ("Simulated data. A time line from 0 ms to 5 ms with nine thin bars at uneven places. Seven are solid, and "
       "each solid bar starts a narrow shaded band 0.1 ms wide. Two bars, near 1.56 ms and 4.53 ms, fall inside "
       "shaded bands and are drawn hollow.")


@figure("f2-04-exr-dead-time", size=(FULL, 1.1), alt=ALT)
def dead_time(c):
    f = ph.Frame(c, (0, 5), (0, 1), box=(0, 0, 4.8, 0.7))
    for t in COUNTED:
        c.region([f(t, 0), f(t + TAU, 0), f(t + TAU, 0.8), f(t, 0.8)], color="muted", k=0.65)
    c.segment(f(0, 0), f(5, 0), color="ink", width=style.AXIS)
    w = 0.025
    for t in COUNTED:
        c.polygon([f(t - w, 0), f(t + w, 0), f(t + w, 0.6), f(t - w, 0.6)], color="accent", width=style.CTRL,
                  fill="accent")
    for t in MISSED:
        c.polygon([f(t - w, 0), f(t + w, 0), f(t + w, 0.6), f(t - w, 0.6)], color="accent", width=style.CTRL,
                  fill="white")
    for t in range(6):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=3)
    c.label(f(5, 0), r"t\ (\mathrm{ms})", pos="right", gap=6)
