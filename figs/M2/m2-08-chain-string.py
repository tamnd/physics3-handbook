"""M2, Chapter 8, fig:stw-chain-string. Modes 1-3 of a chain of N = 5 beads at x = j/6 (dots joined by straight
pieces) and of a string of the same length (curves sin(n pi x)). Frequencies in units of the string's f_1:
string n f_1; chain (12/pi) sin(n pi/12) f_1 = 0.989, 1.910, 2.701."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import ends, rest

N = 5


def chain_f(n):
    return 2 * (N + 1) / np.pi * np.sin(n * np.pi / (2 * (N + 1)))


ALT = ("Three rows for the first three modes. In each row a smooth sine curve is the mode of a string, and five "
       "beads sit exactly on the curve, joined by straight pieces of string. Beside each row are the two "
       "frequencies: for the string f_1, 2 f_1 and 3 f_1; for the chain 0.989 f_1, 1.91 f_1 and 2.70 f_1.")


@figure("m2-08-chain-string", size=(FULL, 2.6), alt=ALT)
def chain_string(c):
    xs = np.linspace(0, 1, 301)
    xb = np.arange(N + 2) / (N + 1)
    got = []
    for n in range(1, 4):
        y0 = -(n - 1) * 1.3
        fr = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, y0 - 0.5, 6.5, y0 + 0.5))
        rest(c, fr)
        ends(c, fr, -1.1, 1.1)
        fr.curve((xs, np.sin(n * np.pi * xs)), color="muted", width=style.CURVE)
        yb = np.sin(n * np.pi * xb)
        fr.curve((xb, yb), color="ink", width=style.VECTOR)
        for x, y in zip(xb[1:-1], yb[1:-1]):
            fr.point(x, y, color="accent", r=2.6)
        got.append(chain_f(n))
        c.label(fr(1, 0.35), "\\text{string: }" + ("f_1" if n == 1 else f"{n}f_1"), pos="right", gap=8,
                color="mutedtext")
        c.label(fr(1, -0.35), f"\\text{{chain: }}{got[-1]:#.3g}f_1", pos="right", gap=8, color="accent")
    assert [round(g, 3) for g in got] == [0.989, 1.910, 2.701]
