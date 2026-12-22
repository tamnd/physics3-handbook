"""F3, Chapter 10, fig:mtx-opening. A network of eight resistors and a battery, with five loop currents.

(a) A square of resistors R1 to R4 with spokes R5 to R8 from its corners to the centre, and a battery of 9.0 V on a
wire round the outside from the lower right corner to the upper left one. Each of the five loops has its clockwise
loop current (accent). (b) The size of the current in each resistor, from the 5 by 5 system of _f3_10: the loop
currents are 3.589, 2.460, 4.406, 4.593 and 6.410 mA, and R8 carries only 0.188 mA (asserted). The moving figure
circuit-solver lets the reader change the resistances and see the currents change.
"""

import numpy as np
from _f3_10 import OPEN_BRANCH, OPEN_I, OPEN_R, loop_mark

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

S = 4.0          # the side of the square
W = 1.3          # the outside wire is this far from the square
TL, TR, BR, BL, O = (0, S), (S, S), (S, 0), (0, 0), (S / 2, S / 2)
CENTRES = ((S / 2, S - S / 3), (S - S / 3, S / 2), (S / 2, S / 3), (S / 3, S / 2), (-W / 2, -W / 2))
SIZES = {k: abs(v) for k, v in OPEN_BRANCH.items()}
assert abs(SIZES["R8"] - 0.188) < 1e-3 and all(v > 1.0 for k, v in SIZES.items() if k != "R8")
assert abs(OPEN_I[4] - 6.4095) < 5e-4

ALT = ("Two panels. (a) A circuit diagram. Four resistors R1 to R4 make the sides of a square, and four resistors "
       "R5 to R8 join its corners to a junction at the centre, like the spokes of a wheel. Each resistor has its "
       "value in kilohms beside it. A wire goes round the outside of the left and bottom sides, from the lower "
       "right corner to the upper left corner, with a battery of 9.0 volts in it. Five curved arrows in the accent "
       "colour mark the clockwise loop currents I1 to I5: one in each of the four triangles of the square and one "
       "in the strip outside it. (b) A bar chart of the size of the current in each resistor, in milliamperes. "
       "The bars of R1 to R7 are between 1 and 3.6 milliamperes. The bar of R8 is tiny, 0.19 milliamperes.")


def part(c, p, q, name, side=1, off=0.15):
    """A resistor from p to q with its name on the side `side` and its value in kOhm on the other side."""
    ph.resistor(c, p, q, f"R_{name[1]}", size=0.6, side=side)
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]]) * -side
    c.label((p + q) / 2 + off * n, f"{OPEN_R[name]:.1f}", pos=float(np.degrees(np.arctan2(n[1], n[0]))),
            size="small")


@figure("f3-10-opening", size=(FULL, 2.7), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def opening(a, b):
    for name, p, q in (("R1", TL, TR), ("R2", TR, BR), ("R3", BR, BL), ("R4", BL, TL)):
        part(a, p, q, name, off=0.28)
    for name, q in (("R5", TL), ("R6", TR), ("R7", BR), ("R8", BL)):
        part(a, O, q, name)
    ph.wire(a, [BR, (S, -W), (-W, -W), (-W, 1.3)])
    ph.battery(a, (-W, 1.3), (-W, 2.7), r"9.0\,\mathrm{V}", side=1)
    ph.wire(a, [(-W, 2.7), (-W, S), TL])
    for p in (TL, TR, BR, BL, O):
        ph.junction(a, p)
    for k, ctr in enumerate(CENTRES, 1):
        loop_mark(a, ctr, f"I_{k}", r=0.3)
    a.caption = "the network"

    f = ph.Frame(b, (0.3, 8.7), (0, 4), box=(0, 0, 3.4, 2.6))
    f.axes("", "|I|", "", "mA", xticks=range(1, 9), xticklabels=[f"R_{k}" for k in range(1, 9)],
           yticks=[0, 1, 2, 3, 4])
    for k in range(1, 9):
        v = SIZES[f"R{k}"]
        b.region([f(k - 0.3, 0), f(k + 0.3, 0), f(k + 0.3, v), f(k - 0.3, v)], color="accent", k=0.55,
                 edge="accent")
    b.label(f(8, SIZES["R8"]), "0.19", pos="above")
    b.caption = "the currents"
