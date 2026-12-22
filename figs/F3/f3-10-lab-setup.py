"""F3, Chapter 10, fig:mtx-lab-setup. The set-up of @lab:mtx-network: the network of the opening on a breadboard, a
voltmeter across one resistor, and the same meter on its resistance range.

(a) The network of fig:mtx-opening, with the resistances in kOhm and the battery of 9 V, and a voltmeter (accent)
across R1, the top side. The voltmeter takes almost no current, so it does not change
the network. (b) One resistor out of the board, between the two probes of the meter on its resistance range.
"""

import numpy as np
from _f3_10 import OPEN_R

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

S = 4.0
W = 1.3
TL, TR, BR, BL, O = (0, S), (S, S), (S, 0), (0, 0), (S / 2, S / 2)
assert OPEN_R["R8"] == 6.8 and OPEN_R["R5"] == 4.7

ALT = ("Two panels. (a) The circuit of the opening: four resistors R1 to R4 make the sides of a square, four "
       "resistors R5 to R8 join its corners to a junction at the centre, and a battery of 9 volts sits on a wire "
       "round the outside of the left and bottom sides. Each resistor has its value in kilohms beside it. A "
       "voltmeter V in the accent colour sits above the square, joined by two leads to the two ends of R1, the top "
       "side. (b) One resistor, taken out of the board, with its two ends joined by leads to "
       "a meter marked with the symbol of the ohm.")


def part(c, p, q, name, side=1, off=0.15):
    """A resistor from p to q with its name on the side `side` and its value in kOhm on the other side."""
    ph.resistor(c, p, q, f"R_{name[1]}", size=0.6, side=side)
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]]) * -side
    c.label((p + q) / 2 + off * n, f"{OPEN_R[name]:.1f}", pos=float(np.degrees(np.arctan2(n[1], n[0]))),
            size="small")


@figure("f3-10-lab-setup", size=(FULL, 2.3), panels=2, ratios=(1.25, 0.75), share=False, alt=ALT)
def setup(a, b):
    for name, p, q in (("R1", TL, TR), ("R2", TR, BR), ("R3", BR, BL), ("R4", BL, TL)):
        part(a, p, q, name, off=0.28)
    for name, q in (("R5", TL), ("R6", TR), ("R7", BR), ("R8", BL)):
        part(a, O, q, name)
    ph.wire(a, [BR, (S, -W), (-W, -W), (-W, 1.3)])
    ph.battery(a, (-W, 1.3), (-W, 2.7), r"9\,\mathrm{V}", side=1)
    ph.wire(a, [(-W, 2.7), (-W, S), TL])
    for p in (TL, TR, BR, BL, O):
        ph.junction(a, p)
    # the voltmeter across R1, above the top side
    h = S + 0.95
    ph.wire(a, [TL, (0, h), (S / 2 - 0.22, h)], color="accent")
    ph.wire(a, [TR, (S, h), (S / 2 + 0.22, h)], color="accent")
    ph.meter(a, (S / 2 - 0.22, h), (S / 2 + 0.22, h), "V", color="accent")
    a.caption = "a voltmeter across $R_1$"

    ph.resistor(b, (0, 1.6), (2.0, 1.6), "R_1", size=0.8)
    ph.wire(b, [(0, 1.6), (0, 0.4), (0.78, 0.4)], color="accent")
    ph.wire(b, [(2.0, 1.6), (2.0, 0.4), (1.22, 0.4)], color="accent")
    ph.meter(b, (0.78, 0.4), (1.22, 0.4), "", color="accent")
    b.label((1.0, 0.4), r"\Omega", pos="center", color="accent", gap=0)
    b.view(-0.6, 2.6, -0.4, 2.2)
    b.caption = "its resistance"
