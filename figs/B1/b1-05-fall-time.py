"""B1, Chapter 5, fig:bik-fall-time, Section 1 (balance by steering). The lean of a still bicycle against the time,
phi = phi_0 cosh(t / T_f) from eq:bik-fall-time, with h = 1.1 m, T_f = sqrt(h / g) = 0.335 s, for the start angles
1, 2 and 5 degrees. The dashed line marks 30 degrees. The asserts check T_f, the time from 5 to 30 degrees of
ex:bik-fall (0.830 s) and the step T_f ln 2 = 0.23 s between the curves."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, H = 9.81, 1.1
TF = math.sqrt(H / G)
assert round(TF, 3) == 0.335
assert round(round(TF, 3) * math.acosh(6), 3) == 0.830
assert round(TF * math.log(2), 2) == 0.23
STARTS = (1, 2, 5)
COLS = ("series1", "series2", "series3")
T30 = {p: TF * math.acosh(30 / p) for p in STARTS}

ALT = ("A graph of the lean angle in degrees, from 0 to 40, against the time in seconds, from 0 to 1.8. Three "
       "curves, labelled 1, 2 and 5 degrees at their upper ends, start flat at these angles and bend "
       "up more and more steeply. A dashed horizontal line marks 30 degrees. The curve from 5 degrees crosses it "
       "at about 0.83 seconds, the curve from 2 degrees at about 1.14 seconds and the curve from 1 degree at about "
       "1.37 seconds.")


@figure("b1-05-fall-time", size=(3.8, 2.4), aspect="auto", alt=ALT)
def fall_time(c):
    ph.plot_frame(c, 0, 1.8, 0, 40, x="t", xunit="s", y=r"\phi", yunit=r"^\circ",
                  xticks=[0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8], yticks=[0, 10, 20, 30, 40])
    c.path([(0, 30), (1.8, 30)], color="ink", width=0.8, dash="dashed")
    for p, col in zip(STARTS, COLS):
        tmax = TF * math.acosh(40 / p)
        n = 120
        pts = [(tmax * k / n, p * math.cosh(tmax * k / n / TF)) for k in range(n + 1)]
        c.curve(pts, color=col)
        c.label(pts[-1], rf"{p}^\circ", pos="right", color=col)
        c.point((T30[p], 30), color=col, r=1.8)
    assert abs(T30[5] - 0.830) < 2e-3 and abs(T30[2] - 1.14) < 5e-3 and abs(T30[1] - 1.37) < 5e-3
