"""M2, Chapter 8, fig:stw-lab-loops. The cord of part one of lab:stw-string-tube in its modes n = 1 to 6, drawn from
the model y_n = sin(n pi x/L) at its two extreme positions (ink and grey), with the nodes (open circles) and the
frequencies of the simulated readings (_m2_08_lab) beside each. The ends are the loop on the speaker (left) and the
pencil on the books (right). Not a photograph."""

import numpy as np
from _m2_08 import ends, node, rest
from _m2_08_lab import F_N, N

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Six rows, one for each of the first six modes of the cord of the lab, from one loop at the top to six loops "
       "at the bottom. Each mode is drawn at its two extreme positions, and open circles mark the nodes, including "
       "the two ends. Beside each row are the number of loops and the frequency of the simulated readings: 79, "
       "151, 232, 308, 384 and 464 hertz.")


@figure("m2-08-lab-loops", size=(0.9 * FULL, 3.3), alt=ALT)
def lab_loops(c):
    xs = np.linspace(0, 1, 401)
    for n, fr_hz in zip(N, F_N, strict=True):
        y0 = -(n - 1) * 0.62
        fr = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, y0 - 0.22, 3.4, y0 + 0.22))
        rest(c, fr)
        ends(c, fr, -1.1, 1.1)
        y = np.sin(n * np.pi * xs)
        fr.curve((xs, -y), color="muted", width=style.VECTOR)
        fr.curve((xs, y), color="ink", width=style.CURVE)
        for j in range(n + 1):
            node(c, fr(j / n, 0))
        c.label(fr(0, 0), f"n = {n}", pos="left", gap=8)
        c.label(fr(1, 0), f"{fr_hz:.0f}\\ \\mathrm{{Hz}}", pos="right", gap=8)
