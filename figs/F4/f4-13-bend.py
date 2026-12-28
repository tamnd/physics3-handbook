"""F4, Chapter 13, fig:var-bend. Bending the straight line: the extra length is of second order in the bend.

(a) The ramp y = x/2 from (0, 0) to (2.0, 1.0) m (ink), drawn to scale with the depth downward, and the bent tracks
y = x/2 + eps sin(pi x/2) for eps = -0.20, -0.10, 0.10 and 0.20 m (accent, thin).
(b) The extra length L(eps) - sqrt(5) in mm for eps from -0.30 to 0.30 m: the exact value, from the length
integral by the midpoint rule with 4000 steps (solid), and the estimate 0.883 eps^2 from the second variation,
(pi^2/8)/1.25^1.5 (dashed). The dots are the four tracks of (a): 8.83 mm at 0.10 m and 35.3 mm at 0.20 m. The two
curves differ by less than 0.2 mm over the whole range.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = 2.0
C2 = (math.pi ** 2 / 8) / 1.25 ** 1.5
EPS = (-0.2, -0.1, 0.1, 0.2)


def extra(e, n=4000):
    x = (np.arange(n) + 0.5) * X / n
    yp = 0.5 + e * (math.pi / 2) * np.cos(math.pi * x / 2)
    return 1000 * (float(np.sum(np.sqrt(1 + yp * yp))) * X / n - math.sqrt(5))


ES = np.linspace(-0.3, 0.3, 121)
EXACT = np.array([extra(e) for e in ES])
assert round(C2, 3) == 0.883 and round(extra(0.1), 2) == 8.83 and round(extra(0.2), 1) == 35.3
assert float(np.max(np.abs(EXACT - 1000 * C2 * ES ** 2))) < 0.2

ALT = ("(a) The straight ramp from the start down to the end, 2 metres along and 1 metre lower, with four smooth "
       "bent tracks between the same ends: two bowed below the ramp by 0.10 and 0.20 metres at the middle, and two "
       "bowed above it by the same amounts. (b) A graph of the extra length in millimetres against the bend "
       "epsilon from minus 0.30 to 0.30 metres. It is a parabola that touches zero at epsilon = 0 with a level "
       "bottom, and reaches about 80 millimetres at the ends. The exact curve and the dashed estimate 0.883 "
       "epsilon squared lie on top of each other. Dots mark 8.83 millimetres at 0.10 metres and 35.3 at 0.20.")


@figure("f4-13-bend", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def bend(a, b):
    xs = np.linspace(0, X, 200)
    for e in EPS:
        a.path(np.stack([xs, -(xs / 2 + e * np.sin(math.pi * xs / 2))], axis=1), color="accent",
               width=style.VECTOR)
    a.path([(0, 0), (X, -1.0)], color="ink", width=style.CURVE)
    a.point((0, 0), r=2.0)
    a.point((X, -1.0), r=2.0)
    a.label((0.9, -(0.45 + 0.2 * math.sin(0.45 * math.pi))), "\\varepsilon = 0.20", pos="below left", gap=3)
    a.label((1.0, -0.3), "\\varepsilon = -0.20", pos=63, gap=2.5)
    a.caption = "the ramp, bent"

    f = ph.Frame(b, (-0.3, 0.3), (0, 85), box=(0, 0, 2.6, 2.0))
    f.axes("\\varepsilon", "\\Delta L", "m", "mm", xticks=(-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3),
           yticks=(0, 20, 40, 60, 80), yat=-0.3)
    f.curve((ES, EXACT), color="accent")
    f.curve((ES, 1000 * C2 * ES ** 2), color="ink", width=style.VECTOR, dash="dashed")
    for e in EPS:
        f.point(e, extra(e), r=2.0)
    b.caption = "extra length"
