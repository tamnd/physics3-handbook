"""S15, Chapter 6, fig:imp-crash-pulse (ex:imp-camry), from data/M1/nhtsa-crash-pulse (NHTSA test 10146), with
forward positive. (a) The acceleration of the channel PLOT (right primary) of _s15_06b.py against time, every 1 ms
from 0 to 0.200 s; a grey band from the least to the largest of the four channels at each time; the area between
the curve and zero shaded, marked Delta v; a dot at the peak, -388.2 m/s^2 at 0.066 s; and a dashed rectangle
from 0 to Delta t = 0.10 s with the height A_AVG = -183.2 m/s^2, which has the area of the whole record. (b) The
velocity of the same channel: 15.858 m/s plus the running sum of the strips, through 0 at 0.074 s to -2.465 m/s.
No grid, so that the labels meet no grid line.
"""

from _s15_06b import A, A_AVG, CHANNELS, DT, I0, PEAK, PLOT, T, T_PEAK, T_STOP, TV, V0, VV

from phb.figlib import figure, style
from phb.figlib import physics as ph

TS = T[I0:]
AP = A[PLOT][I0:]
LO = [min(A[ch][i] for ch in CHANNELS) for i in range(I0, len(T))]
HI = [max(A[ch][i] for ch in CHANNELS) for i in range(I0, len(T))]
BOX = (0.0, 0.0, 4.1, 1.35)
assert round(A_AVG, 1) == -183.2 and round(PEAK[PLOT], 1) == -388.2 and round(V0, 2) == 15.86

ALT = ("Two graphs, one above the other, with the same time axis from 0 to 0.2 seconds. (a) The acceleration a in "
       "metres per second squared, from minus 500 to 100. The curve starts at zero, falls with wiggles to a lowest "
       "point near minus 390 at about 0.066 seconds, marked peak, and comes back near zero by 0.1 seconds, where "
       "it stays. A narrow grey band follows the curve. The area between the curve and zero is shaded and marked "
       "delta v. A dashed rectangle from 0 to 0.1 seconds reaches down to about minus 183. (b) The velocity v in "
       "metres per second, from minus 7.5 to 20. The curve starts at a dot near 16 metres per second, falls to zero at "
       "about 0.074 seconds, marked v = 0, and ends a little below zero, at about minus 2.5, marked bounces back.")


@figure("s15-06-crash-pulse", size=(5.0, 3.6), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def crash_pulse(a, b):
    for p in (a, b):
        p.view(-0.55, 5.25, -0.32, 1.6)
    a.caption = "acceleration"
    f = ph.Frame(a, (0, 0.2), (-500, 100), box=BOX)
    f.axes("t", "a", "s", "m/s^2", xticks=[0, 0.05, 0.1, 0.15, 0.2], yticks=[-400, -200, 0], grid=False,
           over=(0.3, 0.08))
    a.region([tuple(x) for x in f.pts(TS, AP)] + [f(0.2, 0), f(0, 0)], color="accent")
    band = [tuple(x) for x in f.pts(TS, HI)] + [tuple(x) for x in f.pts(TS[::-1], LO[::-1])]
    a.path(band, color=None, closed=True, fill="muted", opacity=0.35)
    a.path([f(0, 0), f(0.2, 0)], color="muted", width=style.CONSTR)
    a.path([f(0, 0), f(0, A_AVG), f(DT, A_AVG), f(DT, 0)], color="ink", width=style.CTRL, dash="dashed")
    f.curve((TS, AP), color="accent")
    f.point(T_PEAK, PEAK[PLOT], color="accent", r=2.0)
    a.text(f(T_PEAK + 0.005, PEAK[PLOT] - 20), "peak", pos="right")
    a.label(f(0.046, -120), r"\Delta v", pos="center")
    a.text(f(DT + 0.004, A_AVG), "mean", pos="right")

    b.caption = "velocity"
    g = ph.Frame(b, (0, 0.2), (-7.5, 20), box=BOX)
    g.axes("t", "v", "s", "m/s", xticks=[0, 0.05, 0.1, 0.15, 0.2], yticks=[-5, 0, 5, 10, 15, 20], grid=False,
           over=(0.3, 0.08))
    b.path([g(0, 0), g(0.2, 0)], color="muted", width=style.CONSTR)
    g.curve(([0.0] + list(TV), [V0] + list(VV)), color="accent")
    g.point(0, V0, color="accent", r=2.0)
    g.point(T_STOP, 0, color="accent", r=2.0)
    b.label(g(T_STOP - 0.003, -0.6), "v = 0", pos="below left")
    b.text(g(0.203, VV[-1]), "bounces back", pos="right")
