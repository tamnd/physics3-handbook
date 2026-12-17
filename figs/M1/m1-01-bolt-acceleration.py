"""M1, Chapter 1, fig:bolt-acceleration. The average acceleration of Bolt between the middles of his 10 m intervals.

From fig:bolt-velocity: a = (v2 - v1) / (t2 - t1) between the mid times of two neighbouring intervals, with the
uncertainty from those of v1 and v2 (taken as independent). The first value is 3.19 m/s^2; after 5 s the values
scatter about zero with uncertainties near 0.7 m/s^2.
"""

import math

from _m1_01 import Frame, bolt_intervals

from phb.figlib import WIDE, figure, style

IV = bolt_intervals()
ACC = []
for (m1, _, _, v1, s1), (m2, _, _, v2, s2) in zip(IV, IV[1:]):
    ACC.append(((m1 + m2) / 2, (v2 - v1) / (m2 - m1), math.hypot(s1, s2) / (m2 - m1)))
assert abs(ACC[0][1] - 3.19) < 0.01

ALT = ("Nine points of acceleration against time with error bars. The first point, at about 1.6 seconds, is near "
       "3.2 metres per second squared. The next ones fall toward zero, and from about 5 seconds on they scatter "
       "around zero with error bars about as large as the values.")


@figure("m1-01-bolt-acceleration", size=(WIDE, 2.3), alt=ALT)
def bolt_acc(c):
    f = Frame(c, (0, 9.2), (-2, 4), (0, 0, 9.0, 4.4))
    f.axes(ylabel="\\bar a\\,(\\mathrm{m/s^2})", xticks=[2, 4, 6, 8], yticks=[-2, -1, 1, 2, 3, 4])
    for t, a, s in ACC:
        f.errbar(t, a, sy=s, color="ink")
        c.point(f(t, a), color="accent", r=2.0)
