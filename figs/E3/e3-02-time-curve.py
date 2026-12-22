"""E3, Chapter 2, fig:rfr-time-curve (ex:rfr-lifeguard). The time T(x) of eq:rfr-lifeguard against the point x where
the lifeguard enters the water: the straight line at x = 20 m takes 14.14 s, the least time is 12.53 s at x = 27.9 m,
and the point opposite the swimmer, x = 30 m, gives 12.68 s (all asserted in _e3_02).
"""

import numpy as np

from _e3_02 import LG_D, T_BEST, T_STRAIGHT, X_BEST, X_STRAIGHT, W, lifeguard_time
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(float(lifeguard_time(0.0)), 1) == 24.4

ALT = ("A graph of the time of the lifeguard, from 12 to 26 seconds, against the point where she enters the water, "
       "from 0 to 30 metres along the shore. The curve falls from 24.4 seconds at 0 metres to a flat lowest point "
       "of 12.53 seconds at 27.9 metres and rises a little to 30 metres. A dot at 20 metres marks the straight line, "
       "14.14 seconds. A dashed horizontal line touches the curve at its lowest point.")


@figure("e3-02-time-curve", size=(W(0.75), 2.4), alt=ALT)
def time_curve(c):
    f = ph.Frame(c, (0, 30), (12, 26), box=(0.0, 0.0, 7.0, 3.0))
    f.axes("x", "T", "m", "s", xticks=[0, 10, 20, 30], yticks=[12, 16, 20, 24])
    xs = np.linspace(0, LG_D, 301)
    f.curve((xs, lifeguard_time(xs)))
    f.curve(([X_BEST - 6, LG_D], [T_BEST, T_BEST]), color="ink", width=style.CTRL, dash="dashed")
    f.point(X_STRAIGHT, T_STRAIGHT, r=2.4)
    c.text(f(X_STRAIGHT, T_STRAIGHT), "straight line", pos="below left")
    f.point(X_BEST, T_BEST, r=2.4)
    c.text(f(X_BEST, T_BEST + 0.7), "least time", pos="above")
