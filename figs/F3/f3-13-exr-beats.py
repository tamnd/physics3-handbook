"""F3, Chapter 13, fig:sod-exr-beats. Beats of an undamped oscillator driven near its frequency, for exr:sod-beats.

x = sin(t) sin(19 t)/38 m, the solution from rest of x'' + 400 x = cos 18t (asserted at t = 1 s by a finite
difference), from 0 to 10 s (accent), on a grid of 1 s and 0.01 m.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def pos(t: float) -> float:
    return math.sin(t) * math.sin(19 * t) / 38


_d, _t = 1e-4, 1.0
assert abs((pos(_t + _d) - 2 * pos(_t) + pos(_t - _d)) / _d ** 2 + 400 * pos(_t) - math.cos(18 * _t)) < 1e-4
assert abs(pos(_t) - (math.cos(18 * _t) - math.cos(20 * _t)) / 76) < 1e-15

ALT = ("A graph of the position in metres against the time from 0 to 10 seconds on a grid. A fast swing grows and "
       "shrinks in groups: it is zero at 0, about 3.1, 6.3 and 9.4 seconds and reaches about 0.026 metres between "
       "them.")


@figure("f3-13-exr-beats", size=(WIDE, 2.1), alt=ALT)
def exr_beats(c):
    f = ph.Frame(c, (0, 10), (-0.03, 0.03), box=(0, 0, 3.3, 1.6))
    f.axes("t", "x", "s", "m", xticks=list(range(11)), yticks=[-0.03, -0.02, -0.01, 0, 0.01, 0.02, 0.03],
           yticklabels=["", "-0.02", "", "0", "", "0.02", ""])
    f.curve(pos, 0, 10, color="accent", n=2500, width=style.CURVE)
