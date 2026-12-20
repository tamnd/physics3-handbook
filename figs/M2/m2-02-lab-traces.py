"""M2, Chapter 2, fig:dmp-lab-traces. The simulated readings of lab:dmp-pendulum-decay (_m2_02_lab). Not a
measurement.

(a) The amplitude A of the bottle in air at each of the 101 maxima on the side of the release, from 150.7 mm at
t = 0 to 91.5 mm at t = 200.6 s. (b) The amplitude in water at each of the 13 turning points on both sides, from
80.7 mm at t = 0 to its last value at t = 21.7 s. The error of each amplitude is SIG = 0.83 mm, smaller than the dots.
"""

from _m2_02_lab import AW, A, T_S, TW_S

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert len(A) == 101 and len(AW) == 13
assert round(A[0], 1) == 150.7 and round(A[-1], 1) == 91.5 and round(AW[0], 1) == 80.7
assert T_S[-1] < 205 and TW_S[-1] < 22

ALT = ("Simulated readings. (a) A graph of the amplitude of the bottle in air in millimetres, from 0 to 160, against "
       "time in seconds, from 0 to 210. The 101 dots fall slowly along a gentle curve, from about 151 millimetres "
       "at the start to about 92 at 200 seconds. (b) A graph of the amplitude of the bottle in water in "
       "millimetres, from 0 to 90, against time in seconds, from 0 to 24. Thirteen dots fall fast at first, from "
       "81 to 50 millimetres in the first half swing, and then more and more slowly, to about 10 millimetres at 22 "
       "seconds.")


@figure("m2-02-lab-traces", size=(FULL, 2.3), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def lab_traces(a, b):
    f = ph.Frame(a, (0, 210), (0, 160), box=(0, 0, 3.3, 2.0))
    f.axes("t", "A", "s", "mm", xticks=[0, 50, 100, 150, 200], yticks=[0, 40, 80, 120, 160], over=0.15)
    for t, x in zip(T_S, A, strict=True):
        f.point(t, x, color="series1", r=1.2)
    a.caption = "in air"
    g = ph.Frame(b, (0, 24), (0, 90), box=(0, 0, 2.8, 2.0))
    g.axes("t", "A", "s", "mm", xticks=[0, 4, 8, 12, 16, 20, 24], yticks=[0, 30, 60, 90], over=0.15)
    for t, x in zip(TW_S, AW, strict=True):
        g.point(t, x, color="series1", r=1.7)
    b.caption = "in water"
