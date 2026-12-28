"""F5, Chapter 7, fig:ham-lab. Simulated readings of a phone swung on two strings from 90 degrees.

The readings are the simulated data set data/F5/phone-pendulum: a damped pendulum with L = 0.75 m, g = 9.81 m/s^2 and
gamma = 0.004 1/s, let go from 90 degrees at t = 1 s, read by a gyroscope every 0.01 s with the bias 0.003 rad/s and the
noise 0.010 rad/s. swing of _f5_07 repeats the analysis of Example_swing: the bias 0.0022 rad/s and the noise 0.0097
rad/s from the readings before 0.95 s, 59 turning points, and 29 periods. (a) The rate less the bias for the first 8 s,
from -5.1 to 5.1 rad/s. (b) Each measured period against its amplitude in degrees (accent dots), from 2.0481 s at 89.55
degrees to about 1.97 s near 79 degrees; the leapfrog period LeapfrogPeriod(a, 0.001)/omega0 for amplitudes from 78 to
91 degrees (ink curve); and the small-swing period 2 pi sqrt(L/g) = 1.7373 s (dashed).
"""

import math

from _f5_07 import leapfrog_period, swing

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, W, BIAS, NOISE, TURNS, PERIODS = swing()
W0 = math.sqrt(9.81 / 0.75)
SMALL = 2 * math.pi / W0
assert f"{BIAS:.4f}" == "0.0022" and f"{NOISE:.4f}" == "0.0097" and len(TURNS) == 59 and len(PERIODS) == 29
assert f"{math.degrees(PERIODS[0][0]):.2f}" == "89.55" and f"{PERIODS[0][1]:.4f}" == "2.0481"
assert f"{SMALL:.4f}" == "1.7373"
EARLY = [(t, w) for t, w in zip(T, W) if t <= 8]
PEAK = max(abs(w) for _, w in EARLY)
assert f"{PEAK:.1f}" == "5.1"
CURVE = [(d, leapfrog_period(math.radians(d), 0.001) / W0) for d in [78 + k * 0.5 for k in range(27)]]
LOWEST = min(math.degrees(a) for a, _ in PERIODS)
assert 78 < LOWEST < 80

ALT = ("Two panels. Left: the rate of turn in rad/s, from -6 to 6, against the time from 0 to 8 s. The line is "
       "flat at 0 with a little scatter until 1 s, then swings smoothly down and up between about -5 and 5 "
       "rad/s; about three and a half whole swings fill the time from 1 to 8 s. Right: the period in s, from 1.7 "
       "to 2.1, against the amplitude from 78 to 91 degrees. Accent dots rise from about 1.97 s at 79 degrees to "
       "2.05 s at 89.5 degrees and lie on a rising black curve labelled leapfrog. A dashed horizontal line at "
       "1.737 s, labelled small swings, runs far below them.")


@figure("f5-07-lab", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_fig(a, b):
    g = ph.Frame(a, (0, 8), (-6, 6), box=(0, 0, 2.2, 1.8))
    g.axes("t", "\\omega", "s", "rad/s", xticks=[0, 2, 4, 6, 8], yticks=[-5, 0, 5], grid=False)
    g.curve(([t for t, _ in EARLY], [w for _, w in EARLY]), color="ink", width=style.CURVE)
    a.caption = "the gyroscope, simulated"
    h = ph.Frame(b, (78, 91), (1.7, 2.1), box=(0, 0, 2.2, 1.8))
    h.axes("\\theta_0", "T", "°", "s", xticks=[80, 85, 90], yticks=[1.7, 1.8, 1.9, 2.0, 2.1], grid=False)
    h.curve(([d for d, _ in CURVE], [p for _, p in CURVE]), color="ink", width=style.VECTOR)
    for amp, per in PERIODS:
        h.point(math.degrees(amp), per, r=1.6, color="accent")
    a_ = 84.0
    b.text(h(a_, leapfrog_period(math.radians(a_), 0.001) / W0), "leapfrog", pos="above left")
    b.path(h.pts([78, 91], [SMALL, SMALL]), color="ink", width=style.CONSTR, dash="dashed")
    b.text(h(84.5, SMALL), "small swings", pos="above")
    b.caption = "period against amplitude"
