"""M2, Chapter 11, exercise exr:wsp-two-meters. A small source S radiates evenly in all directions. Two meters A and
B lie on one line from S, B 4.0 m farther than A. A reads 2.0e-3 W/m^2 and B reads 5.0e-4 W/m^2. Drawn to scale for
the answer r_A = 4.0 m."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A small source S at the left. Two meters A and B lie on one straight line from S, B to the right of A. "
       "The distance from A to B is marked 4.0 metres. The distance from S to A is marked with a question mark. "
       "Two faint arcs round S pass through A and B.")


@figure("m2-11-exr-two-meters", size=(WIDE, 1.5), alt=ALT)
def two(c):
    S, A, B = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([8.0, 0.0])
    for r in (4.0, 8.0):
        c.arc(S, r, -6, 6, color="muted", width=style.CONSTR)
    c.path([S, (8.6, 0)], color="muted", width=style.CONSTR, dash="dashed")
    ph.particle(c, S, "S", pos="left", color="accent")
    ph.particle(c, A, "A", pos="above right")
    ph.particle(c, B, "B", pos="above right")
    ph.dimension(c, S, A, "r_\\mathrm{A} = ?", offset=-1.1)
    ph.dimension(c, A, B, "4.0\\ \\mathrm{m}", offset=-1.1)
