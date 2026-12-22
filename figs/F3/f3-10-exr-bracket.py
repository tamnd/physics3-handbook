"""F3, Chapter 10, fig:mtx-exr-bracket. A shelf bracket of two bars (exr:mtx-bracket).

A at (0, 0.80) m and B at (0, 0) m on the wall, C at (1.2, 0) m with a load of 2.0 kN. The balance at C gives
T_AC = 3.606 kN (tension) and T_BC = -3.00 kN (compression) (asserted).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

PA, PB, PC = np.array([0, 0.8]), np.array([0.0, 0.0]), np.array([1.2, 0.0])
u_ca = (PA - PC) / np.linalg.norm(PA - PC)
u_cb = (PB - PC) / np.linalg.norm(PB - PC)
T_AC, T_BC = np.linalg.solve(np.column_stack([u_ca, u_cb]), [0, 2.0])
assert abs(T_AC - 3.606) < 1e-3 and abs(T_BC + 3.0) < 1e-12

ALT = ("A wall on the left, hatched. A level bar BC sticks out from the point B on the wall, 1.2 metres long, "
       "and a slanting bar AC runs from the point A on the wall, 0.80 metres above B, down to C. A load of 2.0 "
       "kilonewtons hangs from C.")


@figure("f3-10-exr-bracket", size=(2.8, 1.7), alt=ALT)
def bracket(c):
    ph.wall(c, 0, -0.4, 1.2, side="left")
    c.path([PA, PC], color="ink", width=style.CURVE + 1.2)
    c.path([PB, PC], color="ink", width=style.CURVE + 1.2)
    for p in (PA, PB, PC):
        c.circle(p, 0.04, color="ink", fill="white", width=style.VECTOR)
    c.label(PA, "A", pos="above right", gap=4)
    c.label(PB, "B", pos="below right", gap=4)
    c.label(PC, "C", pos="above right", gap=4)
    ph.force(c, PC + (0, -0.04), (0, -0.55), r"2.0\,\mathrm{kN}", color="ink")
    ph.dimension(c, PB + (0, -0.25), PC + (0, -0.25), r"1.2\,\mathrm{m}", ext=False)
    ph.dimension(c, PA + (0.0, 0), PB + (0.0, 0), r"0.80\,\mathrm{m}", offset=-0.5)
