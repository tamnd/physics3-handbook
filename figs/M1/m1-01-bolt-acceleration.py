"""M1, Chapter 1, fig:bolt-acceleration. The average acceleration of Bolt between the middles of his 10 m intervals.

From fig:bolt-velocity: a = (v2 - v1) / (t2 - t1) between the mid times of two neighbouring intervals. The
uncertainty comes from the 0.02 s of each of the three times. The two velocities share the middle time, so their
errors are not independent, and the uncertainty is propagated from the times. The first value is 3.10 +- 0.26 m/s^2;
after 5 s the values scatter about zero with uncertainties near 0.9 m/s^2.
"""

import math

from _m1_01 import BOLT_SIGMA_T, Frame, bolt_intervals

from phb.figlib import WIDE, figure, style

IV = bolt_intervals()
TIMES = [IV[0][1]] + [iv[2] for iv in IV]


def _acc(t, k):
    v1 = 10.0 / (t[k + 1] - t[k])
    v2 = 10.0 / (t[k + 2] - t[k + 1])
    return (v2 - v1) / ((t[k + 2] - t[k]) / 2)


ACC = []
for k in range(len(IV) - 1):
    a = _acc(TIMES, k)
    var = 0.0
    for j in (k, k + 1, k + 2):
        if j == 0:
            continue  # the start of motion has no timing error of its own
        tp = list(TIMES)
        tp[j] += 1e-6
        var += ((_acc(tp, k) - a) / 1e-6 * BOLT_SIGMA_T) ** 2
    ACC.append(((IV[k][0] + IV[k + 1][0]) / 2, a, math.sqrt(var)))
assert abs(ACC[0][1] - 3.10) < 0.01 and abs(ACC[0][2] - 0.26) < 0.01

ALT = ("Nine points of acceleration against time with error bars. The first point, at about 1.6 seconds, is near "
       "3.1 metres per second squared. The next ones fall toward zero, and from about 5 seconds on they scatter "
       "around zero with error bars larger than the values.")


@figure("m1-01-bolt-acceleration", size=(WIDE, 2.3), alt=ALT)
def bolt_acc(c):
    f = Frame(c, (0, 9.2), (-2, 4), (0, 0, 9.0, 4.4))
    f.axes(ylabel="\\bar a\\,(\\mathrm{m/s^2})", xticks=[2, 4, 6, 8], yticks=[-2, -1, 1, 2, 3, 4])
    for t, a, s in ACC:
        f.errbar(t, a, sy=s, color="ink")
        c.point(f(t, a), color="accent", r=2.0)
