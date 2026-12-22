"""Q1, Chapter 1, fig:cri-cavity-waves. The first three standing waves between two conducting walls a distance L apart.

The field is sin(n pi x / L): zero at both walls, with n half wavelengths between them, so lambda = 2 L / n.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L = 4.0
for n in (1, 2, 3):
    assert abs(math.sin(n * math.pi * L / L)) < 1e-12

ALT = ("A box of width L drawn as two vertical walls. Between the walls three standing waves, one above the "
       "other: one half wavelength, two half wavelengths and three half wavelengths fit between the walls. Each "
       "wave is zero at both walls. Labels give n equals 1, 2 and 3.")


@figure("q1-01-cavity-waves", size=(WIDE, 2.2), alt=ALT)
def cavity_waves(c):
    for x in (0, L):
        c.region([(x - 0.15 if x == 0 else x, -0.5), (x if x == 0 else x + 0.15, -0.5),
                  (x if x == 0 else x + 0.15, 3.9), (x - 0.15 if x == 0 else x, 3.9)], color="muted", k=0.6)
        c.segment((x, -0.5), (x, 3.9), color="ink", width=style.VECTOR)
    for n in (1, 2, 3):
        y0 = 0.6 + 1.25 * (n - 1)
        c.segment((0, y0), (L, y0), color="light", width=style.CTRL)
        c.function(lambda x, n=n, y0=y0: y0 + 0.45 * math.sin(n * math.pi * x / L), 0, L, color="accent",
                   width=style.CURVE)
        c.label((L + 0.2, y0), rf"n = {n}", pos="right")
    ph.dimension(c, (0, -0.3), (L, -0.3), "L")
