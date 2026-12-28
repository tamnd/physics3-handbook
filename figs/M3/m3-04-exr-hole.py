"""M3, Chapter 4, fig:noe-exr-hole. A puck on a smooth table in an oblique view, tied by a string through a hole to a
block that hangs below. Not to scale."""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

HOLE = np.array([0.2, 0.55])
PUCK = np.array([1.35, 0.85])
ALT = ("A table top drawn as a parallelogram with a front edge. A small hole near its middle. A disc on the table "
       "is tied by a string to the hole; the string is marked r, and the angle phi is marked from a dotted line. "
       "Below the table the string hangs straight down to a block.")


@figure("m3-04-exr-hole", size=(3.0, 2.4), alt=ALT)
def exr_hole(a):
    top = [(-1.3, 0.0), (1.7, 0.0), (2.3, 1.1), (-0.7, 1.1)]
    a.polygon(top, fill=None, color="ink", width=style.VECTOR)
    a.path([(-1.3, 0.0), (-1.3, -0.12), (1.7, -0.12), (1.7, 0.0)], color="ink", width=style.VECTOR)
    a.circle(HOLE, 0.03, color="ink", width=style.CTRL, fill="white")
    a.segment(HOLE, (1.6, HOLE[1]), color="muted", width=style.CONSTR, dash="dotted")
    a.segment(HOLE, PUCK, color="ink", width=style.CTRL)
    ph.ball(a, PUCK, r=0.1, color="ink", fill="series1", k=0.6)
    a.label((HOLE + PUCK) / 2, "r", pos="above left", gap=2)
    a.arc(HOLE, 0.35, 0, 15.0, color="ink", width=style.CTRL)
    a.label(HOLE + (0.38, 0.05), r"\phi", pos="right", gap=2)
    a.segment(HOLE, (HOLE[0], -0.12), color="ink", width=style.CTRL, dash="dashed")
    a.segment((HOLE[0], -0.12), (HOLE[0], -0.8), color="ink", width=style.CTRL)
    ph.block(a, center=(HOLE[0], -0.93), w=0.32, h=0.26)
