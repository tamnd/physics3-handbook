"""E2, Chapter 1, fig:ckt-exr-network. The network of Exercise exr:ckt-two-node.

A source of 9.0 V feeds node 1 through 1.0 kohm. Node 1 has 2.0 kohm to the reference node and 1.0 kohm to node 2.
Node 2 has 1.0 kohm to the reference node, and an ideal current source pushes 1.0 mA into it from the reference node.
The solution (in the solutions): V_1 = 4.75 V, V_2 = 2.875 V.
"""

import numpy as np
from _e2_01 import current_source, ground

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

v = np.linalg.solve([[2.5, -1.0], [-1.0, 2.0]], [9.0, 1.0])
assert np.allclose(v, [4.75, 2.875])

ALT = ("A circuit. On the left a source of 9.0 volts feeds, through a resistor of 1.0 kilohm, the node 1. From node "
       "1 a resistor of 2.0 kilohms goes down to the bottom wire, the reference node, with the ground symbol. A "
       "resistor of 1.0 kilohm joins node 1 to node 2. From node 2 a resistor of 1.0 kilohm goes down to the bottom "
       "wire, and beside it an ideal current source of 1.0 milliampere pushes current up into node 2.")


@figure("e2-01-exr-network", size=(WIDE, 1.9), alt=ALT)
def exr_network(c):
    ph.wire(c, [(0, 0), (0, 0.4)])
    ph.battery(c, (0, 0.4), (0, 1.2), r"9.0\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.2), (0, 1.6)])
    ph.resistor(c, (0, 1.6), (1.3, 1.6), r"1.0\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.resistor(c, (1.3, 1.6), (1.3, 0), r"2.0\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.resistor(c, (1.3, 1.6), (2.6, 1.6), r"1.0\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.resistor(c, (2.6, 1.6), (2.6, 0), r"1.0\ \mathrm{k}\Omega", size=0.6, side=1)
    ph.wire(c, [(2.6, 1.6), (3.6, 1.6)])
    current_source(c, (3.6, 0), (3.6, 1.6), r"1.0\ \mathrm{mA}", side=-1)
    ph.wire(c, [(0, 0), (3.6, 0)])
    for x, name in ((1.3, "1"), (2.6, "2")):
        ph.junction(c, (x, 1.6))
        ph.junction(c, (x, 0))
        c.label((x, 1.6), name, pos="above", color="accent")
    ground(c, (1.95, 0))
