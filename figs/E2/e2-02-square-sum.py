"""E2, Chapter 2, fig:sig-square-sum. A square wave of amplitude A and the sums of the first 1, 3 and 20 terms of
its series (4A/pi) sum sin(n omega t)/n over odd n.

One term has the amplitude 4/pi = 1.27 A. Twenty terms go up to n = 39; near each jump the sum overshoots the level
A by about 9 percent of the jump 2A (the Gibbs overshoot, 0.0895 of the jump in the limit).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(4 / math.pi - 1.273) < 0.001


def partial(t: float, terms: int) -> float:
    """The sum of the first `terms` odd harmonics at t (in periods), for A = 1."""
    return 4 / math.pi * sum(math.sin(2 * math.pi * n * t) / n for n in range(1, 2 * terms, 2))


_TT = np.linspace(0, 0.5, 4001)
_PEAK = max(partial(t, 20) for t in _TT[:400])
assert abs((_PEAK - 1) / 2 - 0.09) < 0.005

ALT = ("Three graphs, each of one and a half periods of a square wave between minus A and plus A, drawn as a thin "
       "grey line, with a sum of sines over it. In the first the sum is one sine, which rises to 1.27 A. In the "
       "second it is three sines, which follow the flat tops with ripples. In the third it is twenty sines, which "
       "follow the square wave closely, with a small overshoot beside each jump.")


@figure("e2-02-square-sum", size=(FULL, 1.5), panels=3, alt=ALT)
def square_sum(a, b, c):
    for cv, terms, cap in ((a, 1, "one term"), (b, 3, "three terms"), (c, 20, "twenty terms")):
        f = ph.Frame(cv, (0, 1.5), (-1.45, 1.45), box=(0, 0, 1.4, 1.0))
        f.axes("t", "", "", "", xticks=[], yticks=[-1, 1], yticklabels=[r"-A", r"A"], grid=False, xat=0)
        f.curve(([0, 0.5, 0.5, 1.0, 1.0, 1.5], [1, 1, -1, -1, 1, 1]), color="muted", width=style.CTRL)
        f.curve(lambda t, m=terms: partial(t, m), 0, 1.5, n=900)
        cv.caption = cap
