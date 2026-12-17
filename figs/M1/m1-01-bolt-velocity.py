"""M1, Chapter 1, fig:bolt-velocity. Bolt's average velocity over each 10 m of the 2009 final.

Each bar spans one interval of time from the start of motion (the reaction time of 0.146 s is taken off). Its height is
10 m divided by the time of the interval; the error bar comes from 0.02 s on each time. The fastest interval is 60 m
to 70 m, 10 m in 0.81 s, or 12.35 m/s.
"""

from _m1_01 import Frame, bolt_intervals

from phb.figlib import WIDE, figure, style

IV = bolt_intervals()
assert abs(IV[0][3] - 5.734) < 1e-3 and max(range(10), key=lambda i: IV[i][3]) == 6
assert abs(IV[6][3] - 12.346) < 1e-3

ALT = ("A step graph of velocity against time from 0 to 9.4 seconds. The first step is at about 5.7 metres per "
       "second, the second at 10.1, and the steps rise to about 12.3 at 6 to 7 seconds and then drop a little. "
       "Each step has an error bar at its middle.")


@figure("m1-01-bolt-velocity", size=(WIDE, 2.5), alt=ALT)
def bolt_velocity(c):
    f = Frame(c, (0, 9.8), (0, 13.5), (0, 0, 9.0, 5.0))
    f.axes(ylabel="\\bar v\\,(\\mathrm{m/s})", xticks=range(2, 10, 2), yticks=[2, 4, 6, 8, 10, 12])
    for mid, t0, t1, v, s in IV:
        c.region([f(t0, 0), f(t1, 0), f(t1, v), f(t0, v)], color="accent", k=0.85)
        c.segment(f(t0, v), f(t1, v), color="accent", width=style.CURVE)
        f.errbar(mid, v, sy=s, color="ink")
