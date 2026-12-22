"""F3, Chapter 10, fig:mtx-exr-bridge. A bridge with a meter between B and D (exr:mtx-bridge).

A on the left, B at the top, C on the right, D at the bottom. R1 = A-B, R2 = B-C, R3 = A-D, R4 = D-C, and the meter
Rg from B to D. The battery is on a wire under the bridge from C to A, with + at its left end. Loop 1 is ABD, loop 2
BCD, loop 3 the region under the bridge; all clockwise. The system gives I = (3.140, 2.930, 4.814) mA, and the meter
carries 0.209 mA from B to D (asserted).
"""

import numpy as np
from _f3_10 import loop_mark

from phb.figlib import figure
from phb.figlib import physics as ph

R1, R2, R3, R4, RG, E = 1.0, 2.0, 2.0, 3.0, 1.0, 9.0
M = np.array([[R1 + RG + R3, -RG, -R3], [-RG, R2 + R4 + RG, -R4], [-R3, -R4, R3 + R4]])
I = np.linalg.solve(M, [0, 0, E])
assert np.allclose(M, [[4, -1, -2], [-1, 6, -3], [-2, -3, 5]]) and round(np.linalg.det(M)) == 43
assert np.allclose(I, (3.1395, 2.9302, 4.8140), atol=5e-4) and abs(I[0] - I[1] - 0.209) < 1e-3

PA, PB, PC, PD = (0, 0), (1.6, 1.3), (3.2, 0), (1.6, -1.3)
Y = -2.2                                      # the wire of the battery

ALT = ("A bridge circuit in the shape of a diamond. A is the left corner, B the top, C the right and D the bottom. "
       "R1 joins A to B, R2 joins B to C, R3 joins A to D and R4 joins D to C. A meter G with the resistance R g "
       "joins B to D down the middle. Below the diamond a wire goes from C down, along the bottom through a "
       "battery of 9.0 volts with its plus terminal on the left, and up to A. Curved arrows in the accent colour "
       "mark the clockwise loop currents: I1 in the left triangle, I2 in the right triangle, and I3 in the region "
       "below the diamond.")


@figure("f3-10-exr-bridge", size=(3.6, 2.6), alt=ALT)
def bridge(c):
    ph.resistor(c, PA, PB, "R_1", size=0.7)
    ph.resistor(c, PB, PC, "R_2", size=0.7)
    ph.resistor(c, PA, PD, "R_3", size=0.7, side=-1)
    ph.resistor(c, PD, PC, "R_4", size=0.7, side=-1)
    ph.meter(c, PB, PD, kind="G", label=r"R_\mathrm{g}", side=-1)
    ph.wire(c, [PC, (3.2 + 0.6, 0), (3.8, Y), (2.1, Y)])
    ph.battery(c, (2.1, Y), (1.1, Y), r"9.0\,\mathrm{V}", side=1)
    ph.wire(c, [(1.1, Y), (-0.6, Y), (-0.6, 0), PA])
    for p, name, pos in ((PA, "A", "above left"), (PB, "B", "above"), (PC, "C", "above right"), (PD, "D", "below")):
        ph.junction(c, p, name, pos=pos)
    loop_mark(c, (0.75, 0), "I_1", r=0.24)
    loop_mark(c, (2.45, 0), "I_2", r=0.24)
    loop_mark(c, (2.85, -1.55), "I_3", r=0.24)
