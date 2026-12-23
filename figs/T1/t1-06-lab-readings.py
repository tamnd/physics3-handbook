"""T1, Chapter 6, fig:eng-lab-readings. Simulated readings of part 1 of lab:eng-stirling, and the straight-line fit.

The readings are those of the table of the lab, made from a model and not measured: water that cools from 80 °C
towards a room at 21 °C with a time constant of 45 min, a top plate that sits 0.15 of the way from the room to the
water, the probes rounded to the step 0.0625 K of the DS18B20, and a speed f = a (dT - dT_0) with noise, counted as
whole turns in 20 s. (a) The two temperatures against the time; the engine stops after about 80 min. (b) The speed
against dT with error bars of one turn in 20 s, 0.05 turns/s, and the least-squares line, f = 0.0544 dT - 0.43,
which crosses zero at dT_0 = 7.8 K. The fit is unweighted, with the errors of slope and intercept from the scatter,
as in the text. Asserted: the slope 0.0544(10) /(K s), the intercept -0.43(3) /s, dT_0 = 7.8(4) K, and the residuals
within 0.07 /s.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STEP = 0.0625
# t (min), water (°C), top plate (°C), turns in 20 s
READ = [(0, 80.0, 29.75, 46), (10, 68.25, 28.1875, 35), (20, 58.75, 26.6875, 26), (30, 51.375, 25.5, 21),
        (40, 45.25, 24.5625, 13), (50, 40.375, 23.9375, 10), (60, 36.5625, 23.3125, 6), (70, 33.375, 22.875, 2),
        (80, 31.0625, 22.5625, 1)]
assert all(abs(x / STEP - round(x / STEP)) < 1e-9 for _, a, b, _ in READ for x in (a, b))
DT = [a - b for _, a, b, _ in READ]
F = [k / 20 for *_, k in READ]

n = len(DT)
mx, my = sum(DT) / n, sum(F) / n
sxx = sum((x - mx) ** 2 for x in DT)
SLOPE = sum((x - mx) * (y - my) for x, y in zip(DT, F)) / sxx
CUT = my - SLOPE * mx
RES = [y - CUT - SLOPE * x for x, y in zip(DT, F)]
s = math.sqrt(sum(e * e for e in RES) / (n - 2))
DSLOPE, DCUT = s / math.sqrt(sxx), s * math.sqrt(1 / n + mx * mx / sxx)
T0 = -CUT / SLOPE
DT0 = T0 * math.sqrt((DCUT / CUT) ** 2 + (DSLOPE / SLOPE) ** 2 - 2 * (-mx * s * s / sxx) / (SLOPE * CUT))
assert round(SLOPE, 4) == 0.0544 and round(DSLOPE, 4) == 0.0010
assert round(CUT, 2) == -0.43 and round(DCUT, 2) == 0.03
assert round(T0, 1) == 7.8 and round(DT0, 1) == 0.4 and max(abs(e) for e in RES) < 0.07

ALT = ("Simulated readings, two graphs. (a) The temperature in degrees Celsius against the time in minutes, from 0 to "
       "90. The water starts at 80 degrees and cools along a curve to 31 degrees at 80 minutes. The top plate starts "
       "at 30 degrees and falls to 23. A dashed line at 80 minutes marks where the engine stops. (b) The speed of the "
       "engine in turns a second, from 0 to 2.5, against the difference of temperature from 0 to 55 kelvins. Nine "
       "points with small error bars lie on a straight line, from 0.05 turns a second at 8.5 kelvins to 2.30 at 50. "
       "The fitted line crosses zero at 7.8 kelvins.")


@figure("t1-06-lab-readings", size=(FULL, 2.5), panels=2, alt=ALT)
def lab_readings(a, b):
    f = ph.Frame(a, (0, 90), (10, 90), box=(0, 0, 2.2, 1.9))
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=[0, 20, 40, 60, 80], yticks=[10, 30, 50, 70, 90], grid=True,
           over=0.12)
    f.curve(([r[0] for r in READ], [r[1] for r in READ]), color="muted", width=style.CONSTR)
    f.curve(([r[0] for r in READ], [r[2] for r in READ]), color="muted", width=style.CONSTR)
    for t, w, p, _ in READ:
        f.point(t, w, color="accent", r=1.9)
        f.point(t, p, color="ink", r=1.9, hollow=True)
    a.segment(f(80, 10), f(80, 90), color="muted", width=style.CTRL, dash="dashed")
    a.text(f(80, 86), "stops", pos="left", gap=3)
    a.text(f(20, 58.75), "water", pos="above right", gap=3)
    a.text(f(30, 25.5), "top plate", pos="above right", gap=5)
    a.caption = "the temperatures"
    g = ph.Frame(b, (0, 55), (0, 2.5), box=(0, 0, 2.2, 1.9))
    g.axes(r"\Delta T", "f", "K", "turns/s", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 0.5, 1, 1.5, 2, 2.5],
           grid=True, over=0.12)
    g.curve(lambda x: CUT + SLOPE * x, T0, 53, color="accent", width=style.VECTOR)
    g.errorbars(DT, F, yerr=0.05, color="ink")
    g.point(T0, 0, color="accent", r=1.9)
    b.segment(g(T0, 0), g(15, 0.15), color="ink", width=style.CTRL)
    b.label(g(15, 0.15), r"\Delta T_0 = 7.8\,\mathrm{K}", pos="right", gap=2)
    b.caption = "the speed"
