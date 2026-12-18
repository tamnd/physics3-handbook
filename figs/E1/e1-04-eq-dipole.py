"""E1, Chapter 4, fig:pot-eq-dipole. The equipotentials and the field lines of a dipole.

Charges +1 at (1, 0) and -1 at (-1, 0), with k = 1. The equipotentials V = 0, +-0.2, +-0.4, +-0.7, +-1.2 and +-2 come
from the kit (ph.equipotentials, marching squares on the sum of kq/r), and the field lines from ph.field_lines
(RK4 along E/|E|, 16 lines from +q). V = 0 is the plane x = 0.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

CH = [(1.0, (1.0, 0.0)), (-1.0, (-1.0, 0.0))]
BOX = (-3.4, 3.4, -2.1, 2.1)
LEVELS = [0.0, 0.2, -0.2, 0.4, -0.4, 0.7, -0.7, 1.2, -1.2, 2.0, -2.0]
assert abs(ph.potential_at(CH, (0.0, 1.3))) < 1e-12

ALT = ("A dipole: a positive charge on the right and a negative charge on the left. Field lines leave the positive "
       "charge and curve round to end on the negative charge. Dashed equipotentials are small near-circles round each "
       "charge and larger egg-shaped curves farther out; the vertical line midway between the charges is the "
       "equipotential of zero potential. Each field line crosses the dashed curves at right angles.")


@figure("e1-04-eq-dipole", size=(FULL, 2.9), alt=ALT)
def eq_dipole(c):
    c.view(*BOX)
    ph.equipotentials(c, CH, LEVELS, box=BOX, n=220)
    ph.field_lines(c, CH, n=16, box=BOX, start=0.15)
    c.label((0.0, -1.95), r"V = 0", pos="right", size="footnotesize", color="mutedtext", halo=True)
    c.label((1.0, 0.0), "+q", pos="below right", gap=9, color="accent", halo=True)
    c.label((-1.0, 0.0), "-q", pos="below left", gap=9, halo=True)
