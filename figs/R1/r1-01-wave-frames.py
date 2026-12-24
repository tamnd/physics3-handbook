"""R1, Chapter 1, fig:gal-wave. One pulse of light in two frames, if the Galilean transformation held.

The pulse E_y = exp(-((x - x0 - c t)/w)^2) at the times 0, dt and 2 dt, in units with c dt = 1.5. (a) In S it moves
c dt each step. (b) In S', which moves after it at v = 0.3c, the same pulse moves (c - v) dt = 1.05 each step.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

STEP = 1.5
BETA = 0.3
STEP2 = (1 - BETA) * STEP
assert abs(STEP2 / STEP - 0.7) < 1e-12
X0, W = 0.9, 0.28
COLS = ("series1", "series2", "series3")

ALT = ("Two graphs of the electric field of a short pulse against position, each at three times, zero, delta t "
       "and two delta t. In the first, in the frame S, the three humps stand at equal steps of c delta t. In the "
       "second, in a frame S prime moving after the pulse at 0.3 c, the humps stand at shorter equal steps of c "
       "minus v times delta t.")


def pulse(x, centre):
    return math.exp(-((x - centre) / W) ** 2)


def panel(c, step, xname, steplabel):
    f = ph.Frame(c, (0, 4.6), (0, 1.3), box=(0, 0, 3.6, 1.4))
    f.axes(xname, "E_y", "", "", xticks=[], yticks=[], grid=False)
    for k, (lab, col) in enumerate(zip(("0", r"\Delta t", r"2\Delta t"), COLS)):
        x = X0 + k * step
        f.curve(lambda s, x=x: pulse(s, x), max(0, x - 0.9), x + 0.9, color=col)
        c.label(f(x, 1.0), lab, pos="above", color=col)
    ph.dimension(c, f(X0, 0), f(X0 + step, 0), steplabel, offset=-0.35)


@figure("r1-01-wave-frames", size=(FULL, 1.7), panels=2, aspect="auto", alt=ALT)
def wave(a, b):
    panel(a, STEP, "x", r"c\,\Delta t")
    a.caption = "in $S$"
    panel(b, STEP2, "x'", r"(c - v)\,\Delta t")
    b.caption = "in $S'$, at $v = 0.3c$"
