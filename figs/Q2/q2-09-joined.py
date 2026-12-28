"""Q2, Chapter 9, fig:spn-joined. Two magnets split and join a beam: one way blocked, both open, both open with a detector.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import STATES, bar, inner, magnet, near  # noqa: E402

UP, DOWN, WAYS = STATES["+z"], STATES["-z"], (STATES["+x"], STATES["-x"])


def both(end):
    return abs(sum(inner(end, w) * inner(w, UP) for w in WAYS)) ** 2


def each(end, ways):
    return sum(abs(inner(end, w) * inner(w, UP)) ** 2 for w in ways)


SHOW = [(each(UP, WAYS[:1]), each(DOWN, WAYS[:1])), (both(UP), both(DOWN)), (each(UP, WAYS), each(DOWN, WAYS))]
assert all(near(a, b, 9) for p, q in zip(SHOW, ((0.25, 0.25), (1, 0), (0.5, 0.5))) for a, b in zip(p, q))
ALT = ("The same apparatus three times. A beam enters a box marked x and leaves it as an upper and a lower beam. A second box "
       "marked x joins them, and one beam goes on to a box marked z. Two bars at the right show the atoms in plus z and "
       "minus z. Picture a: a black block stops the lower beam, and the bars are 25 and 25. Picture b: both beams are "
       "open, and the bars are 100 and 0. Picture c: a small detector stands beside the lower beam, and the bars are 50 and 50.")


@figure("q2-09-joined", size=(FULL, 4.2), panels=3, cols=1, alt=ALT)
def joined(*panels):
    names = ("one beam blocked", "both beams open", "both open, with a detector")
    for k, (c, name, show) in enumerate(zip(panels, names, SHOW)):
        c.arrow((-1.4, 0), (-0.5, 0), color="ink", width=style.VECTOR)
        for x, lab in ((0, "x"), (4.2, "x"), (6.6, "z")):
            magnet(c, (x, 0), lab, 0.9, 1.5)
        for s in (1, -1):
            col = "ink"
            c.segment((0.45, 0.12 * s), (1.2, 0.5 * s), color=col, width=style.VECTOR)
            if k == 0 and s < 0:
                c.segment((1.2, -0.5), (2.0, -0.5), color=col, width=style.VECTOR)
                c.region([(2.0, -0.78), (2.22, -0.78), (2.22, -0.22), (2.0, -0.22)], color="ink", k=0.0, edge="ink")
                continue
            c.segment((1.2, 0.5 * s), (3.0, 0.5 * s), color=col, width=style.VECTOR)
            c.segment((3.0, 0.5 * s), (3.75, 0.12 * s), color=col, width=style.VECTOR)
        c.label((1.35, 0.5), "+x", pos="above", size="footnotesize", gap=3)
        c.label((1.35, -0.5), "-x", pos="below", size="footnotesize", gap=3)
        if k == 2:
            c.circle((2.3, -0.86), 0.2, color="accent", width=style.CURVE)
            c.text((2.5, -0.92), "detector", pos="right", size="footnotesize", gap=3)
        c.arrow((4.65, 0), (6.1, 0), color="ink", width=style.VECTOR)
        for i, (p, lab) in enumerate(zip(show, ("+z", "-z"))):
            x = 8.1 + 1.15 * i
            c.segment((x - 0.4, -0.6), (x + 0.4, -0.6), color="ink", width=style.AXIS)
            bar(c, x, -0.6, 1.25 * p, 0.55)
            c.label((x, -0.6 + 1.25 * p), f"{100 * p:.0f}", pos="above", size="footnotesize", gap=3)
            c.label((x, -0.6), lab, pos="below", size="footnotesize", gap=3)
        c.view(-1.5, 9.9, -1.2, 1.1)
        c.caption = name
