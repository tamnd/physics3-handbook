"""E2, Chapter 8, fig:dig-nand-all. NOT, AND and OR from NAND gates of two inputs: NOT is a NAND with its inputs
joined (one gate), AND a NAND and a NOT (two gates), OR a NOT on each input of a NAND (three gates), by De Morgan's
law, eq:dig-de-morgan. Each circuit is checked here on its truth table.
"""

from _e2_08 import gate

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def nand(x, y):
    return 1 - (x & y)


for A in (0, 1):
    assert nand(A, A) == 1 - A
    for B in (0, 1):
        assert nand(nand(A, B), nand(A, B)) == A & B and nand(nand(A, A), nand(B, B)) == A | B

ALT = ("Three small circuits of NAND gates. In the first, the two inputs of one NAND are joined to the input A, and "
       "the output is not A. In the second, a NAND takes A and B, its output not A B goes to a second NAND with its "
       "inputs joined, and the output is A B. In the third, A goes to a NAND with its inputs joined, giving not A, "
       "and B to another, giving not B; a third NAND takes not A and not B, and the output is A plus B.")


def as_not(c, at, s):
    """A NAND with its inputs joined; gives back its input point (on the left) and its output."""
    p = gate(c, "NAND", at, s=s)
    xj = p["A"][0] - 0.0
    ph.wire(c, [p["A"], (xj - 0.08, p["A"][1]), (xj - 0.08, p["B"][1]), p["B"]])
    ph.junction(c, (xj - 0.08, at[1]))
    return (xj - 0.08, at[1]), p["Y"]


@figure("e2-08-nand-all", size=(FULL, 1.5), panels=3, ratios=(0.7, 1.1, 1.2), share=True, alt=ALT)
def nand_all(a, b, d):
    s = 0.42
    i, y = as_not(a, (0.4, 0.6), s)
    ph.wire(a, [i, (0.1, 0.6)])
    a.label((0.1, 0.6), "A", pos="left", size="footnotesize")
    a.label(y, r"\overline{A}", pos="right", size="footnotesize")
    a.caption = "NOT, one gate"
    p = gate(b, "NAND", (0.3, 0.6), s=s)
    b.label(p["A"], "A", pos="left", size="footnotesize")
    b.label(p["B"], "B", pos="left", size="footnotesize")
    i, y = as_not(b, (1.15, 0.6), s)
    ph.wire(b, [p["Y"], i])
    b.label(((p["Y"][0] + i[0]) / 2, 0.83), r"\overline{AB}", pos="above", size="footnotesize", color="muted")
    b.label(y, r"AB", pos="right", size="footnotesize")
    b.caption = "AND, two gates"
    ia, ya = as_not(d, (0.3, 0.98), s)
    ib, yb = as_not(d, (0.3, 0.22), s)
    d.label(ia, "A", pos="left", size="footnotesize")
    d.label(ib, "B", pos="left", size="footnotesize")
    p = gate(d, "NAND", (1.3, 0.6), s=s)
    ph.wire(d, [ya, (1.0, ya[1]), (1.0, p["A"][1]), p["A"]])
    ph.wire(d, [yb, (1.0, yb[1]), (1.0, p["B"][1]), p["B"]])
    d.label(ya, r"\overline{A}", pos="above", size="footnotesize", color="muted")
    d.label(yb, r"\overline{B}", pos="below", size="footnotesize", color="muted")
    d.label(p["Y"], r"A + B", pos="right", size="footnotesize")
    d.caption = "OR, three gates"
