"""M1, Chapter 6, fig:crash-pulse. The acceleration of the cabin in NHTSA test 10146 (refs/nhtsa10146.yaml), a 2018
Toyota Camry of 1719 kg into a rigid barrier at 57.09 km/h: the mean of the four rear-seat accelerometers (CFC 60,
1 ms steps) in units of g, with a band of one standard deviation of the four on each side."""

import math

from _m1_06 import G, Frame, crash

from phb.figlib import FULL, figure, style

T, A = crash()
N = len(T)
MEAN = [sum(a[i] for a in A) / 4 for i in range(N)]
SD = [math.sqrt(sum((a[i] - MEAN[i]) ** 2 for a in A) / 3) for i in range(N)]
IPEAK = min(range(N), key=lambda i: MEAN[i])
assert abs(MEAN[IPEAK] / G + 41.7) < 0.1 and abs(T[IPEAK] - 0.064) < 1e-9
assert abs(T[0] + 0.010) < 1e-9 and abs(T[-1] - 0.200) < 1e-9

ALT = ("A graph of the acceleration of the cabin in units of g against time in milliseconds from -10 to 200. The "
       "curve is near zero before contact, falls in a ragged way to about -42 g at 64 ms, and comes back to near "
       "zero by about 100 ms, with small swings after. A light band around the curve, the spread of four "
       "accelerometers, is a few g wide at the bottom of the pulse and thin elsewhere.")


@figure("m1-06-crash-pulse", size=(FULL, 2.4), alt=ALT)
def pulse(c):
    f = Frame(c, (-10, 200), (-50, 10), (0, 0, 9.0, 3.4))
    f.axes(xlabel=r"t\ (\mathrm{ms})", ylabel=r"a/g", xticks=(50, 100, 150, 200), yticks=(-40, -30, -20, -10, 10),
           xat=0, yat=0)
    up = [f(1000 * t, (m + s) / G) for t, m, s in zip(T, MEAN, SD)]
    dn = [f(1000 * t, (m - s) / G) for t, m, s in zip(T, MEAN, SD)]
    c.region(up + dn[::-1], color="accent", k=0.7)
    c.curve([f(1000 * t, m / G) for t, m in zip(T, MEAN)], color="accent", width=style.VECTOR)
    c.point(f(1000 * T[IPEAK], MEAN[IPEAK] / G), color="accent")
    c.label(f(1000 * T[IPEAK], MEAN[IPEAK] / G), r"-41.7\,g", pos="right", size="footnotesize")
