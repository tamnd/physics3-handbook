"""E2, Chapter 1, fig:ckt-superposition. Superposition in the network of fig:ckt-nodes.

(a) The source of 12 V acting by itself, the source of 6.0 V made a wire: 6.0 ohm and 3.0 ohm in parallel make 2.0 ohm, so node a
is at 12 x 2.0/(2.0 + 2.0) = 6.0 V. (b) The source of 6.0 V acting by itself, the source of 12 V made a wire: 2.0 ohm and 6.0
ohm in parallel make 1.5 ohm, so node a is at 6.0 x 1.5/(3.0 + 1.5) = 2.0 V. With both sources node a is at the sum,
8.0 V, as in fig:ckt-nodes.
"""

from _e2_01 import ground

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def par(x: float, y: float) -> float:
    return x * y / (x + y)


E1, R1, E2, R2, R3 = 12.0, 2.0, 6.0, 3.0, 6.0
VA1 = E1 * par(R2, R3) / (R1 + par(R2, R3))
VA2 = E2 * par(R1, R3) / (R2 + par(R1, R3))
assert abs(VA1 - 6.0) < 1e-12 and abs(VA2 - 2.0) < 1e-12 and abs(VA1 + VA2 - 8.0) < 1e-12

ALT = ("Two circuits, each the network of the node figure with one source left. In the first, the 12 volt source "
       "stays on the left and the 6.0 volt source on the right is replaced by a wire; node a is at 6.0 volts. In "
       "the second, the 6.0 volt source stays on the right and the 12 volt source is replaced by a wire; node a is "
       "at 2.0 volts. The sum is 8.0 volts.")


def network(c, left: bool, va: float):
    for x, emf, r, side, on in ((0.0, r"12\ \mathrm{V}", r"2.0\ \Omega", 1, left),
                                (3.0, r"6.0\ \mathrm{V}", r"3.0\ \Omega", -1, not left)):
        if on:
            ph.wire(c, [(x, 0.0), (x, 0.25)])
            ph.battery(c, (x, 0.25), (x, 0.85), emf, size=0.12, plate=0.22, side=side)
            ph.wire(c, [(x, 0.85), (x, 1.05)])
        else:
            ph.wire(c, [(x, 0.0), (x, 1.05)], color="accent")
        ph.resistor(c, (x, 1.05), (x, 1.75), r, size=0.55, side=side)
        ph.wire(c, [(x, 1.75), (x, 2.0)])
    ph.wire(c, [(0.0, 2.0), (3.0, 2.0)])
    ph.wire(c, [(0.0, 0.0), (3.0, 0.0)])
    ph.resistor(c, (1.5, 2.0), (1.5, 0.0), r"6.0\ \Omega", size=0.7, side=1)
    ph.junction(c, (1.5, 2.0))
    ph.junction(c, (1.5, 0.0))
    ground(c, (1.5, 0.0))
    c.label((1.5, 2.0), rf"V_\mathrm{{a}} = {va:.1f}\ \mathrm{{V}}", pos="above", color="accent")


@figure("e2-01-superposition", size=(FULL, 2.0), panels=2, alt=ALT)
def superposition(a, b):
    network(a, True, VA1)
    a.caption = r"$12\ \mathrm{V}$ acting"
    network(b, False, VA2)
    b.caption = r"$6.0\ \mathrm{V}$ acting"
