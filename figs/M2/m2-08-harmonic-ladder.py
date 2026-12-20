"""M2, Chapter 8, fig:stw-harmonic-ladder. f_n/f_1 for a string (the line f_n/f_1 = n) and for a chain of N = 9 beads
of the same length and mass, f_n/f_1 = (2(N + 1)/pi) sin(n pi/(2(N + 1))), with f_1 the fundamental of the string."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

N = 9


def chain(n):
    return 2 * (N + 1) / np.pi * np.sin(n * np.pi / (2 * (N + 1)))


ALT = ("A graph of the frequency of each mode divided by the fundamental, against the mode number from 1 to 9. The "
       "string gives a straight line through 1, 2, 3 and so on. The points of a chain of nine beads lie on the line "
       "for the first few modes and then bend below it; at mode 9 the chain is at about 6.3 instead of 9.")


@figure("m2-08-harmonic-ladder", size=(WIDE, 2.4), alt=ALT)
def harmonic_ladder(c):
    fr = ph.Frame(c, (0, 9.8), (0, 10), box=(0, 0, 5, 3.2))
    fr.axes("n", "f_n/f_1", xticks=range(1, 10), yticks=[0, 2, 4, 6, 8, 10])
    fr.curve(lambda n: n, 0, 9.5, color="ink", width=style.VECTOR, label="\\text{string}", at=0.9, pos="above left")
    for n in range(1, 10):
        fr.point(n, chain(n), color="accent", r=2.2)
    assert abs(1 - chain(9) / 9 - 0.30) < 0.005        # 30 percent below the string at n = 9
    c.label(fr(6.2, 4.3), "\\text{chain of 9 beads}", pos="right", color="accent")
