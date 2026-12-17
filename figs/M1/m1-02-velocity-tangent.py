"""M1, Chapter 2, fig:velocity-tangent.

The chord from r(t) to r(t + dt) turns toward the tangent as dt shrinks, and Delta r / Delta t tends to the velocity,
which is tangent to the path. The path is r(t) = (2t, 1.6 t - 0.3 t^2) in units of the drawing, with t from 0 to 5.
"""

import numpy as np

from phb.figlib import WIDE, figure


def r(t):
    return np.array([2.0 * t, 1.6 * t - 0.3 * t * t])


def v(t):
    return np.array([2.0, 1.6 - 0.6 * t])


T0 = 1.0
DTS = (2.4, 1.4, 0.6)

ALT = ("A curved path with the origin O below it. Arrows from O to two points on the path are the position vectors "
       "r(t) and r(t + Delta t). Three chords go from the first point to later points, nearer each time. The velocity "
       "arrow at the first point lies along the tangent, the limit of the chords.")


@figure("m1-02-velocity-tangent", size=(WIDE, 2.3), alt=ALT)
def velocity_tangent(c):
    ts = np.linspace(0, 5.0, 120)
    c.curve([r(t) for t in ts], color="ink", width=0.8)
    O = np.array([1.2, -1.2])
    c.point(O, "O", pos="below")
    p = r(T0)
    c.arrow(O, p, color="muted", width=0.6)
    c.label((O + p) / 2, r"\mathbf{r}(t)", pos="left", color="muted")
    q = r(T0 + DTS[0])
    c.arrow(O, q, color="muted", width=0.6)
    c.label((O + q) / 2, r"\mathbf{r}(t+\Delta t)", pos="right", color="muted")
    for k, dt in enumerate(DTS):
        q = r(T0 + dt)
        c.arrow(p, q, color="ink", width=0.6, dash="dashed" if k else "solid")
        c.point(q, None, r=1.3)
    c.label((p + r(T0 + DTS[0])) / 2, r"\Delta\mathbf{r}", pos="above left")
    c.arrow(p, p + 0.9 * v(T0), color="accent", width=1.2, label=r"\mathbf{v}", pos="above")
    c.point(p, None)
