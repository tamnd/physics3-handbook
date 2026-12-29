"""E2, Chapter 8, fig:dig-xor-nand. XOR from four NAND gates, ex:dig-xor-nand: N_1 = NAND(A, B), then NAND(A, N_1)
and NAND(B, N_1), and Y = NAND of those two. Checked on its truth table.
"""

from _e2_08 import gate

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph


def nand(x, y):
    return 1 - (x & y)


for A in (0, 1):
    for B in (0, 1):
        n1 = nand(A, B)
        assert nand(nand(A, n1), nand(B, n1)) == A ^ B

ALT = ("A circuit of four NAND gates. The inputs A and B come in from the left. Both go to the first gate, whose "
       "output N 1 is not A B. A runs along the top to a second gate, which also takes N 1; B runs along the bottom to "
       "a third gate, which also takes N 1. The outputs of the second and the third gates go to the fourth gate, "
       "whose output on the right is Y equals A exclusive or B.")


@figure("e2-08-xor-nand", size=(WIDE, 1.9), alt=ALT)
def xor_nand(c):
    s = 0.44
    ya, yb = 1.5, 0.3
    g1 = gate(c, "NAND", (0.75, 0.9), s=s)
    g2 = gate(c, "NAND", (1.75, ya - 0.11), s=s)
    g3 = gate(c, "NAND", (1.75, yb + 0.11), s=s)
    g4 = gate(c, "NAND", (2.75, 0.9), s=s)
    xa, xb = 0.15, 0.15
    # A: along the top to gate 2, and down to gate 1
    ph.wire(c, [(xa, ya), g2["A"]])
    ph.wire(c, [(0.4, ya), (0.4, g1["A"][1]), g1["A"]])
    ph.junction(c, (0.4, ya))
    ph.wire(c, [(xb, yb), g3["B"]])
    ph.wire(c, [(0.3, yb), (0.3, g1["B"][1]), g1["B"]])
    ph.junction(c, (0.3, yb))
    c.label((xa, ya), "A", pos="left", size="footnotesize")
    c.label((xb, yb), "B", pos="left", size="footnotesize")
    # N_1 to the lower input of gate 2 and the upper input of gate 3
    xn = 1.35
    ph.wire(c, [g1["Y"], (xn, 0.9)])
    ph.junction(c, (xn, 0.9))
    ph.wire(c, [(xn, 0.9), (xn, g2["B"][1]), g2["B"]])
    ph.wire(c, [(xn, 0.9), (xn, g3["A"][1]), g3["A"]])
    c.label((1.22, 0.9), r"N_1", pos="above", size="footnotesize", color="muted")
    ph.wire(c, [g2["Y"], (2.4, g2["Y"][1]), (2.4, g4["A"][1]), g4["A"]])
    ph.wire(c, [g3["Y"], (2.4, g3["Y"][1]), (2.4, g4["B"][1]), g4["B"]])
    c.label(g2["Y"], r"\overline{A\overline{B}}", pos="above", size="footnotesize", color="muted")
    c.label(g3["Y"], r"\overline{\overline{A}B}", pos="below", size="footnotesize", color="muted")
    c.label(g4["Y"], r"Y = A \oplus B", pos="right", size="footnotesize")
    for g, n in ((g1, 1), (g2, 2), (g3, 3), (g4, 4)):
        c.label((g["back"][0] + 0.2, g["back"][1]), str(n), pos="center", size="footnotesize", color="muted")
