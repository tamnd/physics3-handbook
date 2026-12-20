"""M2, Chapter 5, fig:chn-dispersion. omega/omega_0 = 2|sin(ka/2)| (eq:chn-dispersion) for ka from 0 to pi, from the
program `chain` (dispersion.csv, column omega). The dots are the five modes of a chain of five masses, ka = n pi/6.
The dashed line is omega = vk with v = a omega_0, i.e. omega/omega_0 = ka. The cut-off 2 omega_0 and the zone edge
k = pi/a are marked."""

import math

from _m2_05 import omega, table
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of omega over omega 0, from 0 to 2, against k a, from 0 to pi. The curve rises from the origin, "
       "straight at first, and bends over to reach 2 at k a equals pi with a flat top. Five dots lie on it at pi "
       "over 6, 2 pi over 6 and so on up to 5 pi over 6. A dashed straight line leaves the origin along the curve "
       "and rises above it at large k a. A horizontal line at 2 marks the cut-off frequency, and a vertical line at "
       "pi marks the edge k equals pi over a.")


@figure("m2-05-dispersion", size=(FULL * 0.9, 2.7), alt=ALT)
def dispersion(c):
    d = table("dispersion.csv")
    f = ph.Frame(c, (0, math.pi), (0, 2.5), box=(0, 0, 3.9, 2.3))
    f.axes("ka", r"\omega/\omega_0", xticks=[0, math.pi / 2, math.pi], yticks=[0, 1, 2], grid=False,
           xticklabels=["0", r"\pi/2", r"\pi"], over=(0.45, 0.2))
    c.path([f(0, 2), f(math.pi, 2)], color="muted", width=style.CTRL)
    c.path([f(math.pi, 0), f(math.pi, 2.5)], color="muted", width=style.CTRL)
    f.curve(lambda x: x, 0, 2.45, color="ink", width=style.CTRL, dash="dashed")
    f.curve((d["qa"], d["omega"]), color="accent")
    for n in range(1, 6):
        f.point(n * math.pi / 6, omega(n, 5), r=2.4)
    c.label(f(2.3, 2.3), r"\omega = vk", pos="right")
    c.label(f(0.15, 2), r"\text{cut-off}\ 2\omega_0", pos="above right")
    c.label(f(math.pi, 1.0), r"k = \pi/a", pos="right")
