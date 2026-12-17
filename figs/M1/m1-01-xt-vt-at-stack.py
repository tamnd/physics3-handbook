"""M1, Chapter 1, fig:xt-vt-at-stack. The three graphs of one motion, on one time axis.

A car starts from rest at x = 0, speeds up at 2.5 m/s^2 for 4 s, runs at 10 m/s for 6 s and brakes at -2 m/s^2 for
5 s to rest. x: 20 m at 4 s, 80 m at 10 s, 105 m at 15 s. The dashed line at t = 12 s is the time cursor of the moving
figure (static state); there x = 96 m, v = 6 m/s, a = -2 m/s^2.
"""

from _m1_01 import Frame

from phb.figlib import FULL, figure, style

T1, T2, T3 = 4.0, 10.0, 15.0
A1, A3 = 2.5, -2.0
V = A1 * T1


def a(t):
    return A1 if t < T1 else (0.0 if t < T2 else A3)


def v(t):
    if t < T1:
        return A1 * t
    if t < T2:
        return V
    return V + A3 * (t - T2)


def x(t):
    if t < T1:
        return A1 * t * t / 2
    if t < T2:
        return A1 * T1 * T1 / 2 + V * (t - T1)
    s = t - T2
    return A1 * T1 * T1 / 2 + V * (T2 - T1) + V * s + A3 * s * s / 2


assert x(T1) == 20 and x(T2) == 80 and x(T3) == 105 and v(T3) == 0
TC = 12.0
assert x(TC) == 96 and v(TC) == 6

ALT = ("Three graphs stacked on one time axis from 0 to 15 seconds. Top, position: a curve bending up to 20 metres, a "
       "straight rise to 80 metres, and a curve bending down to 105 metres. Middle, velocity: a straight rise to 10 "
       "metres per second, a flat part, and a straight fall to zero. Bottom, acceleration: 2.5, then 0, then minus "
       "2. A dashed vertical line at 12 seconds crosses all three.")


@figure("m1-01-xt-vt-at-stack", size=(FULL, 3.6), alt=ALT)
def stack(c):
    ts = [k * 0.05 for k in range(int(T3 / 0.05) + 1)]
    fx = Frame(c, (0, 15.5), (0, 110), (0, 6.6, 11.5, 9.6))
    fv = Frame(c, (0, 15.5), (0, 11), (0, 3.2, 11.5, 5.4))
    fa = Frame(c, (0, 15.5), (-2.5, 3), (0, 0, 11.5, 2.2))
    fx.axes(ylabel="x\\,(\\mathrm{m})", xticks=[4, 10, 15], yticks=[20, 80, 105])
    c.curve([fx(t, x(t)) for t in ts])
    fv.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[4, 10, 15], yticks=[5, 10])
    c.curve([fv(t, v(t)) for t in ts])
    fa.axes(ylabel="a\\,(\\mathrm{m/s^2})", xticks=[4, 10, 15], yticks=[-2, 2.5], xticklabels=["4", "10", "15"])
    for (p, q), val in (((0, T1), A1), ((T1, T2), 0.0), ((T2, T3), A3)):
        c.curve([fa(p, val), fa(q, val)])
    c.helper(fa(TC, -2.5), fx(TC, 110))
    for f, val in ((fx, x(TC)), (fv, v(TC)), (fa, a(TC))):
        c.point(f(TC, val), color="ink", r=2.0)
