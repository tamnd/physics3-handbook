"""Q2, Chapter 4, fig:qho-table. The integrals of psi_m x psi_n and psi_m x^2 psi_n for m, n = 0 to 5, in units of
x_0 and x_0^2, by eq:qho-neighbours.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import between, state  # noqa: E402

N, W, H = 6, 0.66, 0.5


def once(m, n):
    return math.sqrt(max(m, n) / 2) if abs(m - n) == 1 else 0.0


def twice(m, n):
    return sum(once(m, k) * once(k, n) for k in range(N + 2))


assert [f"{once(n, n + 1):.2f}" for n in range(5)] == ["0.71", "1.00", "1.22", "1.41", "1.58"]
assert [f"{twice(n, n + 2):.2f}" for n in range(4)] == ["0.71", "1.22", "1.73", "2.24"]
assert abs(between(lambda x: state(4, x) * x * x * state(2, x), -9, 9) - twice(4, 2)) < 1e-9
ALT = ("Two tables with six rows and six columns, numbered 0 to 5. Table a: only the places next to the diagonal are "
       "filled, on both sides with the same numbers: 0.71, 1.00, 1.22, 1.41 and 1.58. Table b: the diagonal is "
       "filled with 0.5, 1.5, 2.5, 3.5, 4.5 and 5.5, and the places two steps beside it with 0.71, 1.22, 1.73 and "
       "2.24. All other places are empty.")


@figure("q2-04-table", size=(FULL, 2.4), panels=2, alt=ALT)
def table(a, b):
    for c, f, name in ((a, once, "x"), (b, twice, "x^2")):
        for m in range(N):
            y = -(m + 0.5) * H
            c.label((-0.12, y), f"{m}", pos="left", size="footnotesize")
            c.label(((m + 0.5) * W, 0.05), f"{m}", pos="above", size="footnotesize")
            for n in range(N):
                v = f(m, n)
                if v:
                    x = n * W
                    c.region([(x, y - H / 2), (x + W, y - H / 2), (x + W, y + H / 2), (x, y + H / 2)],
                             color="accent", k=0.15)
                    c.label((x + W / 2, y), f"{v:.1f}" if m == n else f"{v:.2f}", pos="center", size="footnotesize")
        for i in range(N + 1):
            c.segment((0, -i * H), (N * W, -i * H), color="muted", width=style.CTRL)
            c.segment((i * W, 0), (i * W, -N * H), color="muted", width=style.CTRL)
        c.label((N * W + 0.1, 0.05), "n", pos="above", size="footnotesize")
        c.label((-0.12, -N * H - 0.1), "m", pos="left", size="footnotesize")
        c.caption = f"${name}$"
