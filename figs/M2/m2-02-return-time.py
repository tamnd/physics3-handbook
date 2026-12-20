"""M2, Chapter 2, fig:dmp-return-time. How long the motion takes to settle, against the damping.

The settling time t_s is the time after which the motion released from rest at x0 stays within 2 % of x0 of zero,
from the exact solutions of Section 2.3, in units of 1/omega0, against gamma/omega0. Critical damping
(gamma = 2 omega0) settles at omega0 t_s = 5.834: the fastest of all the motions that do not cross zero. A little less
damping crosses zero once with an overshoot below 2 % and settles sooner, at best omega0 t_s = 3.6 near
gamma = 1.56 omega0. To the left the curve jumps each time one more swing leaves the 2 % band. To the right, strong
damping settles more and more slowly, as omega0 t_s grows nearly in proportion to gamma.
"""

import numpy as np
from _m2_02 import settle_time, split_jumps

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

EPS = 0.02
G = np.round(np.arange(0.2, 6.0001, 0.01), 4)
TS = np.array([settle_time(1.0, g, EPS, t1=max(40.0, 12.0 / g), n=20001) for g in G])
T_CRIT = settle_time(1.0, 2.0, EPS, 40.0, 400001)
i_best = int(np.argmin(TS))
G_BEST, T_BEST = float(G[i_best]), float(TS[i_best])
assert abs(T_CRIT - 5.834) < 2e-3
assert abs(G_BEST - 1.56) < 0.03 and abs(T_BEST - 3.605) < 0.05

ALT = ("A graph of the settling time, in units of one over omega zero, against gamma over omega zero from 0 to 6. "
       "On the left, for weak damping, the time starts above the top of the graph and falls in steps as the "
       "damping grows, to a sharp minimum of about 3.6 near gamma equal to 1.56 omega zero. It then jumps up to "
       "5.8 at critical damping, gamma equal to 2 omega zero, and from there it rises steadily to about 23 at "
       "gamma equal to 6 omega zero. The region left of critical damping is shaded and marked overshoot.")


@figure("m2-02-return-time", size=(FULL, 2.6), alt=ALT)
def return_time(c):
    f = ph.Frame(c, (0, 6), (0, 30), box=(0, 0, 8.0, 3.6))
    f.axes(r"\gamma/\omega_0", r"\omega_0 t_\mathrm{s}", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[0, 10, 20, 30], over=0.2)
    c.region([f(0, 0), f(2, 0), f(2, 30), f(0, 30)], color="muted", k=0.9)
    c.text(f(1.0, 27.5), "overshoot", size="small", color="mutedtext")
    c.text(f(4.0, 27.5), "no overshoot", size="small", color="mutedtext")
    for xs, ys in split_jumps(G, TS, 0.5):
        keep = ys <= 30.0          # the weakest dampings settle later than the top of the frame
        if keep.sum() > 1:
            f.curve((xs[keep], ys[keep]), color="accent")
    f.point(2.0, T_CRIT, color="accent", r=2.2)
    c.label(f(2.0, T_CRIT), r"\text{critical: } 5.83", pos="right", gap=4)
    f.point(G_BEST, T_BEST, color="accent", r=2.2)
    c.label(f(G_BEST, T_BEST), r"3.6", pos="below left", gap=3)
