"""E2, Chapter 1, fig:ckt-exr-rms. The wave of Exercise exr:ckt-square-wave.

A pin gives 5.0 V for a quarter of each period of 10 ms (100 Hz) and 0 V for the rest. The dashed line is the mean,
5.0 V x 1/4 = 1.25 V. Three periods are drawn.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HIGH, DUTY, PERIOD = 5.0, 0.25, 10.0          # V, none, ms
MEAN = HIGH * DUTY
assert abs(MEAN - 1.25) < 1e-12 and abs(1000 / PERIOD - 100) < 1e-12

ALT = ("A graph of voltage against time in milliseconds, from 0 to 30. The wave is at 5.0 volts for the first 2.5 "
       "milliseconds of each period of 10 milliseconds and at 0 volts for the rest. A dashed level line at 1.25 "
       "volts is its mean.")


@figure("e2-01-exr-rms", size=(WIDE, 2.0), alt=ALT)
def exr_rms(c):
    f = ph.Frame(c, (0, 32), (0, 6), box=(0, 0, 3.2, 1.6))
    f.axes("t", "V", "ms", "V", xticks=[0, 10, 20, 30], yticks=[0, 5])
    xs, ys = [0.0], [HIGH]
    for k in range(3):
        t0 = k * PERIOD
        xs += [t0 + DUTY * PERIOD, t0 + DUTY * PERIOD, t0 + PERIOD, t0 + PERIOD]
        ys += [HIGH, 0.0, 0.0, HIGH]
    f.curve((xs[:-1], ys[:-1]))
    f.curve(([0, 30], [MEAN, MEAN]), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(30, MEAN), r"1.25\ \mathrm{V}", pos="right", size="footnotesize")
