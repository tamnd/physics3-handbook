"""E1, Chapter 1, fig:chg-exr-three. Three charges on a line: +q at -a, Q at the origin, +q at +a (exercises)."""

from _e1_01 import charge

from phb.figlib import figure, style

ALT = "Three charges on a line: plus q at minus a, Q at the origin, and plus q at plus a."


@figure("e1-01-exr-three", size=(3.7, 0.9), alt=ALT)
def three(c):
    c.segment((-3.2, 0), (3.2, 0), color="light", width=style.CONSTR)
    for x, s, lab in ((-2.5, 1, "+q"), (0, 0, "Q"), (2.5, 1, "+q")):
        charge(c, (x, 0), 0.28, s)
        c.label((x, 0.28), lab, pos="above")
    for x, lab in ((-2.5, "-a"), (0, "0"), (2.5, "a")):
        c.tick((x, -0.42), (0, 1))
        c.label((x, -0.42), lab, pos="below", size="footnotesize")
    c.label((3.3, 0), "x", pos="right")
