"""E2, Chapter 1, fig:ckt-transform-chain. The network of fig:ckt-nodes cut down by source transformations.

The network has 12 V behind 2.0 ohm and 6.0 V behind 3.0 ohm, both to node a, with 6.0 ohm from node a to the
reference node. (a) Each source with its resistor turned into the Norton form: 12/2.0 = 6.0 A beside 2.0 ohm and
6.0/3.0 = 2.0 A beside 3.0 ohm. (b) The two current sources in parallel add to 8.0 A, and the three resistors in
parallel make 1.0 ohm, so node a is at 8.0 A x 1.0 ohm = 8.0 V, the answer of the node method.
"""

from _e2_01 import current_source, ground

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

I1, I2 = 12.0 / 2.0, 6.0 / 3.0
G = 1 / 2.0 + 1 / 3.0 + 1 / 6.0
assert abs(I1 - 6.0) < 1e-12 and abs(I2 - 2.0) < 1e-12 and abs(G - 1.0) < 1e-12
assert abs((I1 + I2) / G - 8.0) < 1e-12

ALT = ("Two circuits in a row. In the first, the two sources of the node figure and their resistors are replaced "
       "by current sources beside resistors: 6.0 amperes beside 2.0 ohms on the left and 2.0 amperes beside 3.0 ohms "
       "on the right, all in parallel with the 6.0 ohms from node a to the reference node. In the second a single "
       "current source of 8.0 amperes is beside 1.0 ohm, and node a is at 8.0 volts.")


@figure("e2-01-transform-chain", size=(FULL, 2.0), panels=2, ratios=(2.7, 1.3), alt=ALT)
def transform_chain(b, c):
    # (a) the two sources of fig:ckt-nodes in the Norton form
    current_source(b, (0.0, 0.0), (0.0, 2.0), r"6.0\ \mathrm{A}", side=1)
    ph.resistor(b, (1.15, 2.0), (1.15, 0.0), r"2.0\ \Omega", size=0.6, side=1)
    ph.resistor(b, (2.3, 2.0), (2.3, 0.0), r"6.0\ \Omega", size=0.6, side=1)
    ph.resistor(b, (3.45, 2.0), (3.45, 0.0), r"3.0\ \Omega", size=0.6, side=1)
    current_source(b, (4.6, 0.0), (4.6, 2.0), r"2.0\ \mathrm{A}", side=-1)
    ph.wire(b, [(0.0, 2.0), (4.6, 2.0)])
    ph.wire(b, [(0.0, 0.0), (4.6, 0.0)])
    for x in (1.15, 2.3, 3.45):
        ph.junction(b, (x, 2.0))
        ph.junction(b, (x, 0.0))
    b.label((2.3, 2.0), "a", pos="above")
    ground(b, (2.3, 0.0))
    b.caption = "Norton forms"
    # (b) one source, one resistor
    current_source(c, (0.0, 0.0), (0.0, 2.0), r"8.0\ \mathrm{A}", side=1)
    ph.resistor(c, (1.2, 2.0), (1.2, 0.0), r"1.0\ \Omega", size=0.6, side=1)
    ph.wire(c, [(0.0, 2.0), (1.2, 2.0)])
    ph.wire(c, [(0.0, 0.0), (1.2, 0.0)])
    c.label((0.6, 2.0), r"V_\mathrm{a} = 8.0\ \mathrm{V}", pos="above", color="accent")
    ground(c, (0.6, 0.0))
    c.caption = "one source"
