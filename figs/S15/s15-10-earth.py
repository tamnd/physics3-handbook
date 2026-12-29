"""S15, Chapter 10, fig:rot-earth (ex:rot-equator). The Earth as a round ball, cut through its axis. A point at
latitude 0, 30 or 60 degrees goes round a circle of radius R_E cos(latitude), drawn as a line from the axis to the
surface; beside each, its speed: 465, 403 and 233 m/s (_s15_10b.EAR_*). The angle of 60 degrees is marked at the
centre. A curved arrow above the north pole shows the turn, counterclockwise seen from above.
"""

import math

import numpy as np

from _s15_10b import EAR_LATS, EAR_V, unit

from phb.figlib import figure, style

assert [f"{v:.0f}" for v in EAR_V] == ["465", "403", "233"]

ALT = ("A circle for the Earth, with its axis drawn as a dashed vertical line through the centre and past both "
       "poles. A curved arrow round the axis above the north pole shows the turn. Three horizontal lines run from "
       "the axis to the right edge of the circle: one along the equator, one at 30 degrees of latitude and one at "
       "60 degrees. The line at the equator is marked R sub E. A thin line from the centre to the end of the line "
       "at 60 degrees makes an angle of 60 degrees with the equator. Beside the ends of the three lines, the speeds "
       "are marked 465 m/s, 403 m/s and 233 m/s.")


@figure("s15-10-earth", size=(3.1, 2.3), alt=ALT)
def earth(c):
    c.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE, fill="light")
    c.path([(0.0, -1.18), (0.0, 1.3)], color="muted", width=style.CTRL, dash="dashed")
    t = np.radians(np.linspace(200.0, 340.0, 40))
    c.path([(0.2 * math.cos(a), 1.17 + 0.06 * math.sin(a)) for a in t], color="ink", width=style.VECTOR,
           arrow="->")
    p60 = unit(60.0)
    c.path([(0.0, 0.0), tuple(p60)], color="muted", width=style.CTRL)
    c.angle((0.0, 0.0), (1.0, 0.0), tuple(p60), label=r"60^\circ", r=16.0)
    for lat, v in zip(EAR_LATS, EAR_V):
        q = unit(lat)
        c.path([(0.0, q[1]), tuple(q)], color="accent", width=style.CURVE)
        c.point(tuple(q))
        c.label(tuple(q), rf"{v:.0f}\,\mathrm{{m/s}}", pos=lat, gap=3)
    c.label((0.5, 0.0), r"R_E", pos="below", gap=3)
