"""F3, Chapter 10, fig:mtx-exr-two-cells. Two batteries and three resistors (exr:mtx-two-cells).

12.0 V on the left and 6.0 V on the right, both with + at the top; R1 = 2.0, R2 = 1.0 and R3 = 4.0 kOhm, R3 in the
middle. The loop matrix is [[6, -4], [-4, 5]] with b = (12, -6), so I1 = 2.571 and I2 = 0.857 mA (asserted).
"""

import numpy as np
from _f3_10 import loop_mark

from phb.figlib import figure
from phb.figlib import physics as ph

A = np.array([[2.0 + 4.0, -4.0], [-4.0, 1.0 + 4.0]])
I = np.linalg.solve(A, [12.0, -6.0])
assert np.allclose(I, (2.571, 0.857), atol=5e-4)

ALT = ("A circuit of two rectangular loops side by side. The left side has a battery of 12.0 volts and the right "
       "side a battery of 6.0 volts, both with the plus terminal at the top. The top wire of the left loop has "
       "R1, the middle wire R3 and the top wire of the right loop R2. Curved arrows in the accent colour mark the "
       "clockwise loop currents I1 and I2.")


@figure("f3-10-exr-two-cells", size=(3.5, 1.7), alt=ALT)
def two_cells(c):
    ph.battery(c, (0, 0.6), (0, 1.4), r"12.0\,\mathrm{V}", side=1)
    ph.wire(c, [(0, 1.4), (0, 2), (0.4, 2)])
    ph.resistor(c, (0.4, 2), (1.6, 2), "R_1", size=0.7)
    ph.wire(c, [(1.6, 2), (2.4, 2)])
    ph.resistor(c, (2.4, 2), (3.6, 2), "R_2", size=0.7)
    ph.wire(c, [(3.6, 2), (4, 2), (4, 1.4)])
    ph.battery(c, (4, 0.6), (4, 1.4), r"6.0\,\mathrm{V}", side=-1)
    ph.wire(c, [(4, 0.6), (4, 0), (0, 0), (0, 0.6)])
    ph.wire(c, [(2, 2), (2, 1.5)])
    ph.resistor(c, (2, 1.5), (2, 0.5), "R_3", size=0.7, side=-1)
    ph.wire(c, [(2, 0.5), (2, 0)])
    ph.junction(c, (2, 2))
    ph.junction(c, (2, 0))
    loop_mark(c, (1, 1), "I_1", r=0.32)
    loop_mark(c, (3, 1), "I_2", r=0.32)
