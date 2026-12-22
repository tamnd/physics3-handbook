"""S14, Chapter 9, fig:wgt-lift-ride (made-up values). The lift of ex:wgt-lift-60 rides up and down (RIDE_STAGES of
_s14_09b): each stage of speeding up or slowing lasts 1.5 s at 1.2 m/s^2, the steady speed is 1.8 m/s, each steady part
lasts 8.0 s, and the lift waits 3.0 s at the top; 27 s in all. (a) The velocity, positive up, against the time.
(b) The reading of the scale under a person of 60 kg, F_N = m (g + a): steps of 660.6, 588.6 and 516.6 N; the dashed
line is the weight, 588.6 N.
"""

from _s14_09b import FN_STEADY, G, M, RIDE_END, RIDE_STAGES, ride_v

from phb.figlib import figure
from phb.figlib import physics as ph

TS = sorted({t for s in RIDE_STAGES for t in s[:2]})
assert RIDE_END == 27.0 and len(RIDE_STAGES) == 9

ALT = ("Two graphs, one above the other, against the time in seconds from 0 to 27. (a) The velocity in metres per "
       "second: it rises in a straight line from 0 to 1.8, stays flat, falls back to 0 near 12 seconds, stays at 0 "
       "for 3 seconds, falls to minus 1.8, stays flat, and rises back to 0 at 26 seconds. The two humps are marked "
       "up and down. (b) The reading of the scale in newtons, from 450 to 700, made of flat steps, with a dashed "
       "line marked weight at 588.6. From the start, the steps are on the line, above it, on it, below it, on it, "
       "below it, on it, above it and on it again.")


@figure("s14-09-lift-ride", size=(4.8, 3.4), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def lift_ride(a, b):
    for p in (a, b):
        p.view(-0.4, 4.65, -0.32, 1.42)        # one window for both panels, so that the time axes line up
    f = ph.Frame(a, (0, 28), (-2.2, 2.2), box=(0.0, 0.0, 3.9, 1.15))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 28, 3), yticks=[-1.8, 0, 1.8], over=(0.05, 0.08))
    f.curve(([t for t in TS], [ride_v(t) for t in TS]), color="accent")
    a.text(f(6.5, 1.8), "up", pos="above", gap=3)
    a.text(f(20.5, -1.8), "down", pos="above", gap=3)

    g = ph.Frame(b, (0, 28), (450, 700), box=(0.0, 0.0, 3.9, 1.15))
    g.axes("t", "F_N", "s", "N", xticks=range(0, 28, 3), yticks=[500, 550, 600, 650, 700], over=(0.05, 0.08))
    xs, ys = [], []
    for t0, t1, acc in RIDE_STAGES:
        fn = M * (G + acc)
        xs += [t0, t1]
        ys += [fn, fn]
    b.path([g(0.0, FN_STEADY), g(27.0, FN_STEADY)], color="muted", dash="dashed")
    b.text(g(27.0, FN_STEADY), "weight", pos="right", gap=3)
    g.curve((xs, ys), color="accent")
