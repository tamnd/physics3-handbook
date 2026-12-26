"""E2, Chapter 1, fig:ckt-nodes. The network of E1, fig:cur-two-loop, solved by its node voltage.

The node b is the reference node (ground symbol, 0 V). The sources fix the nodes between each source and its
resistor at 12 V and 6.0 V. The one unknown is the node voltage V of node a. Its node equation,
(V - 12)/2.0 + V/6.0 + (V - 6.0)/3.0 = 0, gives V = 8.0 V, and the three currents: (12 - 8)/2 = 2.0 A in from the
left, 8/6 = 1.33 A down through the load, (8 - 6)/3 = 0.67 A out to the right, into the source of 6.0 V.
"""

from _e2_01 import ground

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

E1, R1, E2, R2, R3 = 12.0, 2.0, 6.0, 3.0, 6.0
V = (E1 / R1 + E2 / R2) / (1 / R1 + 1 / R2 + 1 / R3)
assert abs(V - 8.0) < 1e-12
I1, I3, I2 = (E1 - V) / R1, V / R3, (V - E2) / R2
assert abs(I1 - 2.0) < 1e-12 and abs(I3 - 4 / 3) < 1e-12 and abs(I2 - 2 / 3) < 1e-12 and abs(I1 - I2 - I3) < 1e-12

ALT = ("The circuit of three branches between the top node a and the bottom node b. The node b carries the ground "
       "symbol and the voltage 0. The left branch holds a source of 12 volts and above it 2.0 ohms; the node "
       "between them is at 12 volts. The middle branch is the load of 6.0 ohms. The right branch holds a source "
       "of 6.0 volts and above it 3.0 ohms; the node between them is at 6.0 volts. Node a is marked V equals 8.0 "
       "volts. Arrows give the currents: 2.0 amperes along the top wire into a from the left, 1.33 amperes down "
       "through the load, and 0.67 amperes out of a to the right.")


@figure("e2-01-nodes", size=(FULL, 2.2), alt=ALT)
def nodes(c):
    for x, emf, r, side, vnode in ((0.0, r"12\ \mathrm{V}", r"2.0\ \Omega", 1, r"12\ \mathrm{V}"),
                                   (4.0, r"6.0\ \mathrm{V}", r"3.0\ \Omega", -1, r"6.0\ \mathrm{V}")):
        ph.wire(c, [(x, 0.0), (x, 0.25)])
        ph.battery(c, (x, 0.25), (x, 0.85), emf, size=0.12, plate=0.22, side=side)
        ph.wire(c, [(x, 0.85), (x, 1.05)])
        ph.junction(c, (x, 0.95))
        c.label((x, 0.95), vnode, pos="right" if side == 1 else "left", size="footnotesize", color="accent")
        ph.resistor(c, (x, 1.05), (x, 1.85), r, size=0.6, side=side)
        ph.wire(c, [(x, 1.85), (x, 2.0)])
    ph.wire(c, [(0.0, 2.0), (4.0, 2.0)])
    ph.wire(c, [(0.0, 0.0), (4.0, 0.0)])
    ph.resistor(c, (2.0, 2.0), (2.0, 0.0), r"6.0\ \Omega", size=0.8, side=1)
    ph.junction(c, (2.0, 2.0))
    c.label((2.0, 2.0), r"a:\ V = 8.0\ \mathrm{V}", pos="above", color="accent")
    ph.junction(c, (2.0, 0.0))
    ground(c, (2.0, 0.0))
    c.label((2.3, 0.0), r"b:\ 0", pos="below right", color="accent")
    ph.current(c, (0.3, 2.0), (1.7, 2.0), r"2.0\ \mathrm{A}", t=0.5, side=1)
    ph.current(c, (2.3, 2.0), (3.7, 2.0), r"0.67\ \mathrm{A}", t=0.5, side=1)
    ph.current(c, (2.0, 2.0), (2.0, 0.0), r"1.33\ \mathrm{A}", t=0.5, side=-1, off=0.3)
