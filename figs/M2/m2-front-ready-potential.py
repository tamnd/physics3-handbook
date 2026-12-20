"""M2, front matter, fig:m2-ready-potential. The potential energy of Question 5 of the test "Are you ready?",
U(x) = U0 (1 - cos(x/a)) with U0 = 2.0 J and a = 0.50 m, from x = -3.2 m to 3.2 m, with the bead at rest at the
bottom, x = 0. The curve repeats every 2 pi a = 3.14 m and has its maxima, 2 U0 = 4.0 J, at x = +-pi a = +-1.57 m.
The figure shows no answer: it does not draw the parabola of the small oscillations.
"""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

U0, A_ = 2.0, 0.50
XMAX = math.pi * A_
assert abs(XMAX - 1.5708) < 1e-4 and abs(U0 * (1 - math.cos(XMAX / A_)) - 4.0) < 1e-12

ALT = ("A graph of the potential energy U in joules against x in metres, from minus 3.2 to 3.2 metres. The curve is "
       "a row of valleys: it is 0 at x equals 0, rises to 4 joules at plus and minus 1.57 metres, and falls to 0 again "
       "at plus and minus 3.14 metres. A bead sits at the bottom of the middle valley.")


@figure("m2-front-ready-potential", size=(FULL, 1.55), aspect="auto", alt=ALT)
def ready_potential(c):
    f = ph.Frame(c, (-3.2, 3.2), (0, 4.6), box=(0, 0, 7.0, 2.0))
    f.axes("x", "U", "m", "J", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0, 2, 4], yat=0)
    f.curve(lambda x: U0 * (1 - math.cos(x / A_)), -3.2, 3.2, n=400)
    f.point(0, 0.12, color="ink", r=3.0)
