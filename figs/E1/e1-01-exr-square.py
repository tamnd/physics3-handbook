"""E1, Chapter 1, fig:chg-exr-square. Charges +q, -q, +q, -q in turn at the corners of a square with side 0.10 m, so
that each charge has neighbours of the opposite sign. No forces are drawn: the problem asks for them.
"""

from _e1_01 import charge

from phb.figlib import figure, style

A = 3.0
CORNERS = [((0, 0), +1, "below left"), ((A, 0), -1, "below right"), ((A, A), +1, "above right"),
           ((0, A), -1, "above left")]
assert all(CORNERS[i][1] == -CORNERS[(i + 1) % 4][1] for i in range(4))

ALT = ("A square with side 0.10 m. Its corners carry plus q, minus q, plus q and minus q in turn, so that each charge "
       "has neighbours of the opposite sign.")


@figure("e1-01-exr-square", size=(2.4, 2.4), alt=ALT)
def exr_square(c):
    c.polygon([p for p, _, _ in CORNERS], color="muted", width=style.CONSTR)
    c.label((A / 2, 0), "a = 0.10\\ \\mathrm{m}", pos="below", size="footnotesize", gap=4)
    for p, s, pos in CORNERS:
        charge(c, p, 0.26, s)
        c.label(p, "+q" if s > 0 else "-q", pos=pos, gap=13)
