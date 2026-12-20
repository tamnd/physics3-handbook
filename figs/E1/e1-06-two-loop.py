"""E1, Chapter 6, fig:cur-two-loop. The network of Example ex:cur-two-loop.

Three branches join the junctions a (top) and b (bottom). Left: the source E1 = 12 V and R1 = 2.0 ohm. Middle: the load
R3 = 6.0 ohm. Right: the source E2 = 6.0 V and R2 = 3.0 ohm. The arrows are the directions chosen for I1 (up the left
branch), I2 (up the right branch) and I3 (down the middle). The solution: V_ab = 8.0 V, I1 = 2.0 A, I2 = -0.67 A,
I3 = 1.33 A.
"""

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

E1, R1, E2, R2, R3 = 12.0, 2.0, 6.0, 3.0, 6.0
# the junction rule and the two loops of the example, in the unknowns I1, I2, I3
I1, I2, I3 = np.linalg.solve([[1, 1, -1], [R1, 0, R3], [0, R2, R3]], [0, E1, E2])
assert abs(I1 - 2.0) < 1e-12 and abs(I2 + 2 / 3) < 1e-12 and abs(I3 - 4 / 3) < 1e-12 and abs(I3 * R3 - 8.0) < 1e-12

ALT = ("A circuit of three vertical branches between a top wire with the junction a and a bottom wire with the "
       "junction b. The left branch holds a source script E1 of 12 volts, plus plate up, and above it a resistor "
       "R1 of 2.0 ohms. The middle branch holds the load R3 of 6.0 ohms. The right branch holds a source script "
       "E2 of 6.0 volts, plus plate up, and above it a resistor R2 of 3.0 ohms. Arrows show the chosen currents: "
       "I1 along the top wire from the left branch to a, I2 along the top wire from the right branch to a, and "
       "I3 down through R3.")


@figure("e1-06-two-loop", size=(FULL, 2.0), alt=ALT)
def two_loop(c):
    for x, emf, r, side in ((0.0, r"\mathcal{E}_1 = 12\ \mathrm{V}", r"R_1 = 2.0\ \Omega", 1),
                            (4.0, r"\mathcal{E}_2 = 6.0\ \mathrm{V}", r"R_2 = 3.0\ \Omega", -1)):
        ph.wire(c, [(x, 0.0), (x, 0.25)])
        ph.battery(c, (x, 0.25), (x, 0.85), emf, size=0.12, plate=0.22, side=side)
        ph.wire(c, [(x, 0.85), (x, 1.05)])
        ph.resistor(c, (x, 1.05), (x, 1.85), r, size=0.6, side=side)
        ph.wire(c, [(x, 1.85), (x, 2.0)])
    ph.wire(c, [(0.0, 2.0), (4.0, 2.0)])
    ph.wire(c, [(0.0, 0.0), (4.0, 0.0)])
    ph.resistor(c, (2.0, 2.0), (2.0, 0.0), r"R_3 = 6.0\ \Omega", size=0.8, side=1)
    ph.junction(c, (2.0, 2.0), "a", pos="above")
    ph.junction(c, (2.0, 0.0), "b", pos="below")
    ph.current(c, (0.3, 2.0), (1.7, 2.0), "I_1", t=0.5, side=1)
    ph.current(c, (3.7, 2.0), (2.3, 2.0), "I_2", t=0.5, side=-1)
    ph.current(c, (2.0, 2.0), (2.0, 0.0), "I_3", t=0.5, side=-1, off=0.3)
