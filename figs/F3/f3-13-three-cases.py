"""F3, Chapter 13, fig:sod-three-cases. The three cases of the damped oscillator.

Solutions of x'' + 2 gamma x' + omega0^2 x = 0 (eq:sod-damped) with omega0 = 2 pi 1/s, from x(0) = 1 at rest, against
t from 0 to 3 s: underdamped, gamma = 0.1 omega0 (accent, solid), which swings with omega_d = 0.99499 omega0 inside
exp(-gamma t); critically damped, gamma = omega0 (accent, dashed), x = (1 + omega0 t) exp(-omega0 t); overdamped,
gamma = 4 omega0 (accent, dotted), whose slow root -omega0 (4 - sqrt 15) = -0.7981 1/s makes it the slowest to return
(asserted: at 1 s the overdamped curve is at 0.458, the critical at 0.014).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi


def motion(g: float):
    if g < W0:
        wd = math.sqrt(W0 ** 2 - g * g)
        return lambda t: math.exp(-g * t) * (math.cos(wd * t) + g / wd * math.sin(wd * t))
    if g == W0:
        return lambda t: (1 + W0 * t) * math.exp(-W0 * t)
    q = math.sqrt(g * g - W0 ** 2)
    s1, s2 = -g + q, -g - q
    return lambda t: (s2 * math.exp(s1 * t) - s1 * math.exp(s2 * t)) / (s2 - s1)


CASES = [(0.1 * W0, "solid"), (W0, "dashed"), (4 * W0, "dotted")]
assert round(-W0 * (4 - math.sqrt(15)), 4) == -0.7981
assert round(motion(4 * W0)(1.0), 3) == 0.458 and round(motion(W0)(1.0), 3) == 0.014

ALT = ("Three curves against the time from 0 to 3 seconds, all starting at 1. A solid curve swings about zero with a "
       "period near one second and an amplitude that falls to about a sixth by 3 seconds. A dashed curve falls to "
       "nearly zero within one second without crossing it. A dotted curve falls slowly, to about 0.46 at one "
       "second and 0.09 at three seconds, never crossing zero.")


@figure("f3-13-three-cases", size=(WIDE, 2.0), alt=ALT)
def three_cases(c):
    f = ph.Frame(c, (0, 3), (-0.8, 1.05), box=(0, 0, 3.0, 1.55))
    f.axes("t", "x", "s", "", xticks=[0, 1, 2, 3], yticks=[-0.5, 0, 0.5, 1], grid=False)
    c.segment(f(0, 0), f(3, 0), color="muted", width=style.CONSTR)
    for g, d in CASES:
        f.curve(motion(g), 0, 3, color="accent", dash=d, n=500)
