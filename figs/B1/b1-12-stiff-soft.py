"""B1, Chapter 12, fig:saf-stiff-soft, Section 2 (crumple zones). The spring model of der:saf-spring-front for a car
that hits a wall at v0 = 15.86 m/s: a half sine of peak v0^2 / d and duration pi d / (2 v0). A soft front that
crushes 0.74 m peaks at 34.7 g and stops the car in 73 ms; a front four times as stiff crushes 0.37 m, peaks at
69.3 g and stops it in 37 ms. Both pulses have the area v0 (the same impulse per kilogram). The thin curve is the
measured pulse of the Camry (_b1_12.car)."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, V0, car, half_sine, spring_pulse

T, A, _, _ = car()
SOFT = spring_pulse(V0, 0.74)
STIFF = spring_pulse(V0, 0.37)
assert round(SOFT[0] / G, 1) == 34.7 and round(SOFT[1] * 1000) == 73
assert round(STIFF[0] / G, 1) == 69.3 and round(STIFF[1] * 1000) == 37
for peak, dur in (SOFT, STIFF):
    assert abs(2 * peak * dur / math.pi - V0) < 1e-9

ALT = ("A graph of the deceleration in units of g, 0 to 75, against the time in milliseconds, 0 to 100. A low "
       "smooth hump labelled soft rises to about 35 at 37 ms and returns to zero at 73 ms. A narrow hump labelled "
       "stiff rises to about 69 at 18 ms and returns to zero at 37 ms. A thin wiggly grey curve rises with "
       "wiggles to a peak of about 42 near 64 ms and falls to zero near 90 ms.")


@figure("b1-12-stiff-soft", size=(4.7, 2.5), aspect="auto", alt=ALT)
def stiff_soft(c):
    ph.plot_frame(c, 0, 100, 0, 78, x="t", y=r"a/g", xunit="ms", xticks=[0, 20, 40, 60, 80, 100],
                  yticks=[0, 20, 40, 60], grid=False)
    j = T <= 0.100
    c.curve(np.stack([T[j] * 1000, np.clip(A[j], 0, None) / G], axis=1), color="muted", width=0.6)
    for (peak, dur), name, col in ((SOFT, "soft", "accent"), (STIFF, "stiff", "ink")):
        t, a = half_sine(peak, dur)
        c.curve(np.stack([t * 1000, a / G], axis=1), color=col, width=1.2)
        c.text((dur * 500, peak / G + 2), name, pos="above", color=col, halo=True)
