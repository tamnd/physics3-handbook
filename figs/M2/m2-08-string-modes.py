"""M2, Chapter 8, fig:stw-string-modes. The modes n = 1..4 of a string fixed at x = 0 and x = L, y_n = sin(n pi x/L),
each at its two extreme positions (ink and grey), with nodes (open circles) and antinodes (filled circles), and the
frequency n f_1 beside each."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import antinode, node, rest, ends

ALT = ("Four rows, one for each of the first four modes of a string held at both ends. Each mode is drawn at its two "
       "extreme positions, which form loops. The first mode has one loop, the second two, the third three and the "
       "fourth four. Open circles mark the nodes, including the two ends, and filled circles mark the middle of "
       "each loop. Beside the rows are the frequencies f_1, 2 f_1, 3 f_1 and 4 f_1.")


@figure("m2-08-string-modes", size=(FULL, 3.0), alt=ALT)
def string_modes(c):
    xs = np.linspace(0, 1, 401)
    for n in range(1, 5):
        y0 = -(n - 1) * 1.3
        fr = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, y0 - 0.5, 8, y0 + 0.5))
        rest(c, fr)
        ends(c, fr, -1.1, 1.1)
        y = np.sin(n * np.pi * xs)
        fr.curve((xs, -y), color="muted", width=style.VECTOR)
        fr.curve((xs, y), color="ink", width=style.CURVE)
        for j in range(n + 1):
            node(c, fr(j / n, 0))
        for j in range(n):
            xa = (j + 0.5) / n
            assert abs(abs(np.sin(n * np.pi * xa)) - 1) < 1e-12
            antinode(c, fr(xa, np.sin(n * np.pi * xa)))
        c.label(fr(0, 0), f"n = {n}", pos="left", gap=8)
        c.label(fr(1, 0), "f_1" if n == 1 else f"{n}f_1", pos="right", gap=8)
