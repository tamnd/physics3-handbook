"""F4, Chapter 11, fig:grn-modes. The tent of a bag at 30 cm built from the modes of the cord, by eq:grn-modes.

From _f4_11: L = 1.20 m, FT = 6.0 N, a bag of 50 g at x' = 0.30 m, so F/FT = 0.0818 and the tent is 18.4 mm deep.
(a) The cord as it hangs, u = -(F/FT) times the sum of N modes of mode_g, in mm: one mode (dotted), two modes
(thin), ten modes (accent) and the tent (dashed). (b) The dip under the bag against N = 1 to 20 (dots): 9.94 mm for
one, 14.9 for two, 17.5 for ten (asserted, also 18.2 for 50), below the 18.4 mm of the tent (thin line). Modes 4, 8,
12, 16 and 20 have a node at the bag and add nothing there.
"""

import numpy as np

from _f4_11 import BAG, FT, G0, L, cord_g, mode_g

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XP = 0.30
K = BAG * G0 / FT
XS = np.linspace(0, L, 601)
NS = list(range(1, 21))
dip = lambda n: 1e3 * K * float(mode_g(XP, XP, n))
TENT = 1e3 * K * float(cord_g(XP, XP))
DIPS = [dip(n) for n in NS]
SUMS = [(1, "ink", "dotted", style.VECTOR), (2, "ink", "solid", style.CTRL), (10, "accent", "solid", style.CURVE)]
assert round(TENT, 1) == 18.4 and [round(DIPS[0], 2), round(DIPS[1], 1), round(DIPS[9], 1)] == [9.94, 14.9, 17.5]
assert round(dip(50), 1) == 18.2 and all(abs(DIPS[n - 1] - DIPS[n - 2]) < 1e-12 for n in (4, 8, 12, 16, 20))

ALT = ("(a) A cord 1.2 metres long hanging under a bag at 30 centimetres, drawn downward in millimetres: the tent, "
       "two straight pieces meeting 18.4 millimetres down, dashed, and the sums of one, two and ten smooth sine "
       "modes. One mode is a single smooth arch, two lean towards the bag, and ten follow the tent closely with a "
       "rounded corner and small wiggles. (b) The dip under the bag against the number of modes, from 1 to 20: it "
       "climbs from 9.94 millimetres for one mode to 14.9 for two and 17.5 for ten, towards the 18.4 of the tent.")


@figure("f4-11-modes", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def modes(a, b):
    f = ph.Frame(a, (0, L), (-22, 2), box=(0, 0, 2.4, 1.6))
    f.axes("x", "u", "m", "mm", xticks=[0, 0.3, 0.6, 0.9, 1.2], yticks=[-20, -10, 0], xat=0, grid=False)
    f.curve(([0, XP, L], [0, -TENT, 0]), color="ink", dash="dashed", width=style.CTRL)
    for n, color, dash, width in SUMS:
        f.curve((XS, -1e3 * K * mode_g(XS, XP, n)), color=color, dash=dash, width=width)
    one, two = 1e3 * K * float(mode_g(0.75, XP, 1)), 1e3 * K * float(mode_g(0.5, XP, 2))
    a.label(f(0.75, -one), "N = 1", pos="below", size="small", gap=2)
    a.label(f(0.5, -two), "2", pos="below right", size="small", gap=2)
    a.label(f(XP, -DIPS[9]), "10", pos="below left", size="small", gap=3)
    a.caption = "sums of modes"

    g = ph.Frame(b, (0, 20), (0, 21), box=(0, 0, 2.4, 1.6))
    g.axes("N", "d", "", "mm", xticks=[0, 5, 10, 15, 20], yticks=[0, 10, 18.4], yticklabels=["0", "10", "18.4"],
           grid=False)
    b.path([g(0, TENT), g(20, TENT)], color="muted", width=style.CONSTR)
    for n, d in zip(NS, DIPS):
        g.point(n, d, color="accent", r=1.5)
    for n, pos in ((1, "right"), (2, "below right"), (10, "below")):
        b.label(g(n, DIPS[n - 1]), f"{DIPS[n - 1]:.3g}" if n > 1 else "9.94", pos=pos, size="small", gap=3)
    b.caption = "the dip under the bag"
