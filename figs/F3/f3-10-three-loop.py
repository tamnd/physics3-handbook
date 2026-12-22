"""F3, Chapter 10, fig:mtx-three-loop. A ladder of three loops with one battery.

The battery of 9.0 V is on the left side (+ at the top, so it drives the clockwise I1 forward). R1 = 2.0, R2 = 1.0
and R3 = 4.0 kOhm are on the top wires of loops 1 and 2 and on the right side of loop 3; the rungs Ra = Rb = 2.0 kOhm
are each shared by two loops. The matrix is that of eq:mtx-system (asserted in _f3_10).
"""

import numpy as np
from _f3_10 import THREE_A, loop_mark

from phb.figlib import figure
from phb.figlib import physics as ph

R1, R2, R3, RA, RB = 2.0, 1.0, 4.0, 2.0, 2.0
assert np.allclose(THREE_A, [[R1 + RA, -RA, 0], [-RA, RA + R2 + RB, -RB], [0, -RB, RB + R3]])

ALT = ("A ladder of three square loops side by side. The left side has a battery of 9.0 volts with its plus "
       "terminal at the top. The top wire of the first loop has R1, the rung between the first and second loops "
       "has R a, the top wire of the second loop has R2, the rung between the second and third loops has R b, and "
       "the right side of the third loop has R3. Curved arrows in the accent colour mark the clockwise loop "
       "currents I1, I2 and I3.")


@figure("f3-10-three-loop", size=(4.6, 1.75), alt=ALT)
def three_loop(c):
    ph.battery(c, (0, 0.6), (0, 1.4), r"9.0\,\mathrm{V}", side=1)
    ph.wire(c, [(0, 1.4), (0, 2), (0.4, 2)])
    ph.resistor(c, (0.4, 2), (1.6, 2), "R_1", size=0.7)
    ph.wire(c, [(1.6, 2), (2.4, 2)])
    ph.resistor(c, (2.4, 2), (3.6, 2), "R_2", size=0.7)
    ph.wire(c, [(3.6, 2), (6, 2), (6, 1.5)])
    ph.resistor(c, (6, 1.5), (6, 0.5), "R_3", size=0.7, side=1)
    ph.wire(c, [(6, 0.5), (6, 0), (0, 0), (0, 0.6)])
    for x, name in ((2, r"R_\mathrm{a}"), (4, r"R_\mathrm{b}")):
        ph.wire(c, [(x, 2), (x, 1.5)])
        ph.resistor(c, (x, 1.5), (x, 0.5), name, size=0.7, side=-1)
        ph.wire(c, [(x, 0.5), (x, 0)])
        ph.junction(c, (x, 2))
        ph.junction(c, (x, 0))
    for k, x in enumerate((1, 3, 5), 1):
        loop_mark(c, (x, 1), f"I_{k}", r=0.32)
