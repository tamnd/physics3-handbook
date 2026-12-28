"""E2, Chapter 2, fig:sig-cable-ladder. A long pair of wires as a chain of short lumped pieces: in each piece of
length Delta x an inductance L' Delta x along the wires and a capacitance C' Delta x between them, then a load at the
far end. For the cable of television in the text, C' = 67 pF/m and L' = 375 nH/m, so v = 1/sqrt(L'C') = 2.0e8 m/s
and Z_0 = sqrt(L'/C') = 75 ohm.
"""

import math

from _e2_01 import ground
from _e2_02 import ac_source

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

LP, CP = 375e-9, 67e-12                      # H/m, F/m
assert abs(1 / math.sqrt(LP * CP) - 2.0e8) < 0.01e8 and abs(math.sqrt(LP / CP) - 75) < 0.5

ALT = ("A circuit drawn as a ladder. On the left a source joins a top wire and a bottom wire. Along the top wire are "
       "four coils in a row, each marked L prime delta x on the first, and after each coil a capacitor goes down to "
       "the bottom wire, marked C prime delta x on the first. A bracket under the second piece marks its length delta "
       "x. Three dots after the fourth piece show that the chain goes on, and at the far right a load resistor joins "
       "the two wires.")

N, W = 4, 0.95                               # pieces, the width of a piece


@figure("e2-02-cable-ladder", size=(WIDE, 1.5), alt=ALT)
def cable_ladder(c):
    top, bot = 1.0, 0.0
    ac_source(c, (-0.6, bot), (-0.6, top), r"\hat{V}_\mathrm{s}", side=1)
    ph.wire(c, [(-0.6, top), (0, top)])
    ph.wire(c, [(-0.6, bot), (0, bot)])
    x = 0.0
    for k in range(N):
        ph.wire(c, [(x, top), (x + 0.1, top)])
        ph.inductor(c, (x + 0.1, top), (x + 0.7, top), r"L'\Delta x" if k == 0 else None, size=0.45, loops=4)
        ph.wire(c, [(x + 0.7, top), (x + W, top)])
        ph.capacitor(c, (x + 0.8, top), (x + 0.8, bot), r"C'\Delta x" if k == 0 else None, side=-1)
        ph.junction(c, (x + 0.8, top))
        ph.junction(c, (x + 0.8, bot))
        x += W
    ph.wire(c, [(0, bot), (x, bot)])
    c.label((x + 0.3, 0.5), r"\cdots", pos="center")
    x2 = x + 0.6
    ph.wire(c, [(x2, top), (x2 + 0.4, top)])
    ph.wire(c, [(x2, bot), (x2 + 0.4, bot)])
    ph.resistor(c, (x2 + 0.4, top), (x2 + 0.4, bot), r"R_\mathrm{L}", size=0.5, side=-1)
    ground(c, (-0.3, bot))
    # the length of one piece
    c.path([(W, -0.32), (2 * W, -0.32)], color="ink", width=0.5, arrow="<->")
    c.label((1.5 * W, -0.32), r"\Delta x", pos="below", size="footnotesize")
