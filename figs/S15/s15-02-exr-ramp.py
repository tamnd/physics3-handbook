"""S15, Chapter 2, fig:wrk-exr-ramp (exr:wrk-ramp). A ramp of 1 in 12 that rises 0.60 m over a run of 7.20 m to a
landing at a wall (RP_* of _s15_02c.py). The ramp is drawn at 15 degrees, not at its 4.76 degrees, so that the
angle can be seen; the caption says so. An empty wheelchair stands on the ramp, tilted with it. The angle alpha at the
foot has its label inside the angle, and the run and the rise are marked as lengths. No forces (the reader draws
those).
"""

import numpy as np

from _s15_02b import angle_mark, unit
from _s15_02c import RP_A, RP_H, RP_RUN

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (RP_H, round(RP_RUN, 6)) == (0.60, 7.20) and f"{RP_A:.2f}" == "4.76"

ALT = ("A ramp rises from the ground on the left to a level landing on the right, in front of a wall. The angle at "
       "the foot of the ramp is marked alpha. The run along the ground is marked 7.20 m, and the rise of the landing "
       "is marked 0.60 m. An empty wheelchair stands on the ramp, tilted with it.")

DRAWN = 15.0                        # the angle as drawn, degrees
RUN = 3.0                           # the run as drawn
RISE = RUN * np.tan(np.radians(DRAWN))
END = RUN + 0.75                    # the end of the landing


def wheelchair(c, p, u, n):
    """An empty wheelchair seen from the side, its big wheel touching the ramp at p; u along the ramp, n out of it."""
    def at(x, y):
        return tuple(np.asarray(p) + x * u + y * n)

    c.circle(at(0.0, 0.2), 0.2, color="ink", width=style.VECTOR, fill="white")
    c.circle(at(0.0, 0.2), 0.15, color="ink", width=style.CONSTR)
    c.point(at(0.0, 0.2), r=1.4)
    c.circle(at(0.44, 0.05), 0.05, color="ink", width=style.VECTOR, fill="white")
    kw = dict(color="ink", width=style.CURVE)
    c.path([at(-0.24, 0.74), at(-0.12, 0.74), at(-0.04, 0.36), at(0.34, 0.36), at(0.44, 0.1)], **kw)
    c.path([at(-0.07, 0.52), at(0.24, 0.52)], color="ink", width=style.VECTOR)
    c.path([at(0.36, 0.3), at(0.5, 0.2)], color="ink", width=style.VECTOR)


@figure("s15-02-exr-ramp", size=(3.8, 1.9), alt=ALT)
def ramp(c):
    c.path([(0.0, 0.0), (END, 0.0), (END, RISE), (RUN, RISE)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!20")
    c.path([(END - 0.14, RISE), (END, RISE), (END, RISE + 1.0), (END - 0.14, RISE + 1.0)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!45")
    ph.ground(c, -0.4, END + 0.5, 0.0)
    angle_mark(c, (0.0, 0.0), (1.0, 0.0), tuple(unit(DRAWN)), r"\alpha", r=24.0, at=1.0)
    ph.dimension(c, (0.0, 0.0), (RUN, 0.0), r"7.20\,\mathrm{m}", offset=-0.3)
    ph.dimension(c, (END, 0.0), (END, RISE), r"0.60\,\mathrm{m}", offset=-0.25)
    u, n = unit(DRAWN), unit(DRAWN + 90.0)
    wheelchair(c, 1.75 * u, u, n)
