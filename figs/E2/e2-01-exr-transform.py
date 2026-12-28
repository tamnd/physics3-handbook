"""E2, Chapter 1, fig:ckt-exr-transform. The ladder of Exercise exr:ckt-transform-ladder.

A source of 10 V behind 2.0 kohm feeds node a, which has 2.0 kohm to the reference node; 1.0 kohm joins a to b, and
node b has 2.0 kohm to the reference node and an ideal current source of 1.0 mA pushing into it. Seen from b, the
ladder is V_Th = 3.5 V behind R_Th = 1.0 kohm (the answer, not drawn).
"""

from _e2_01 import current_source, ground, terminal

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A circuit. A 10 volt source on the left feeds node a through 2.0 kilohms. Node a has 2.0 kilohms down to "
       "the reference node, and 1.0 kilohm joins it to node b. Node b has 2.0 kilohms down to the reference node, "
       "and a current source of 1.0 milliampere on the right pushes current up into it. Node b and the reference "
       "node are the two terminals.")


@figure("e2-01-exr-transform", size=(FULL, 1.9), alt=ALT)
def exr_transform(c):
    ph.wire(c, [(0, 0.0), (0, 0.6)])
    ph.battery(c, (0, 0.6), (0, 1.4), r"10\ \mathrm{V}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.4), (0, 2.0)])
    ph.resistor(c, (0, 2.0), (1.4, 2.0), r"2.0\ \mathrm{k}\Omega", size=0.65, side=1)
    ph.resistor(c, (1.4, 2.0), (1.4, 0.0), r"2.0\ \mathrm{k}\Omega", size=0.65, side=-1)
    ph.resistor(c, (1.4, 2.0), (2.8, 2.0), r"1.0\ \mathrm{k}\Omega", size=0.65, side=1)
    ph.resistor(c, (2.8, 2.0), (2.8, 0.0), r"2.0\ \mathrm{k}\Omega", size=0.65, side=-1)
    ph.wire(c, [(2.8, 2.0), (4.4, 2.0)])
    ph.wire(c, [(0, 0.0), (4.4, 0.0)])
    current_source(c, (3.6, 0.0), (3.6, 2.0), r"1.0\ \mathrm{mA}", side=-1)
    ph.junction(c, (1.4, 2.0), "a", pos="above")
    ph.junction(c, (2.8, 2.0), "b", pos="above")
    for x in (1.4, 2.8, 3.6):
        ph.junction(c, (x, 0.0))
    ph.junction(c, (3.6, 2.0))
    terminal(c, (4.4, 2.0), "b", pos="right")
    terminal(c, (4.4, 0.0))
    ground(c, (2.1, 0.0))
