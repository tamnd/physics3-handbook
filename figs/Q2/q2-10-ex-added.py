"""Q2, Chapter 10, fig:idp-ex-added. The energy of the last of N particles in a box, for the exercise idp-added.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KINDS = {"A": 2, "B": 4}  # directions of the spin


def last(n, room):
    return 1 if room == 0 else math.ceil(n / room) ** 2


assert [sum(last(n, r) for n in range(1, 9)) for r in (2, 4, 0)] == [60, 20, 8]
ALT = ("The energy of the last particle against the number of particles from 1 to 12. The red dots A go 1, 1, 4, 4, 9, 9, 16, 16, "
       "25, 25, 36, 36. The black dots B are at 1 for the first four, at 4 for the next four and at 9 for the last "
       "four. The open circles C stay at 1 from the fifth particle on, below B.")


@figure("q2-10-ex-added", size=(0.9 * FULL, 2.8), alt=ALT)
def added(c):
    g = ph.Frame(c, (0, 13), (0, 36), box=(0, 0, 7.0, 3.9))
    g.axes("N", "E/E_1", "", "", xticks=range(0, 13, 2), yticks=(0, 1, 4, 9, 16, 25, 36), yticklabels=["", "1", "4", "9", "16", "25", "36"],
           over=(0.15, 0.4))
    for room, color, r in ((0, "ink", 2.4), (4, "ink", 3.0), (2, "accent", 1.7)):
        pts = [(n, last(n, room)) for n in range(1, 13)]
        c.path([g(n, e) for n, e in pts], color=color if room else "muted", width=style.CTRL)
        for n, e in pts:
            if room or n > 4:
                g.point(n, e, color=color, r=r, hollow=room == 0)
    c.label(g(12, 36), r"\mathrm{A}", pos="right", gap=6, color="accent")
    c.label(g(12, 9), r"\mathrm{B}", pos="right", gap=6)
    c.label(g(12, 1), r"\mathrm{C}", pos="right", gap=6)
