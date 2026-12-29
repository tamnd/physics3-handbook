"""Q2, Chapter 8, fig:hyd-balance. Mean kinetic and potential energy of the first levels, and the two parts of the kinetic energy.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import ER, NAME, STATES, near, reduced  # noqa: E402

AROUND = {}
for n, l in STATES:
    u, h = reduced(n, l), 0.01
    AROUND[n, l] = l * (l + 1) * sum((u(h * i) / (h * i)) ** 2 for i in range(1, 6001)) * h * n * n
    assert abs(AROUND[n, l] - 2 * l * (l + 1) / (n * (2 * l + 1))) < 0.002, (n, l, AROUND[n, l])
assert near(AROUND[2, 1], 0.667, 3) and near(AROUND[3, 1], 0.444, 3) and near(AROUND[3, 2], 0.8, 3)
ALT = ("a: three groups of bars for the levels 1, 2 and 3. In the first group the kinetic energy goes up to 13.6, the potential energy down to minus 27.2 and the sum "
       "down to minus 13.6 electronvolts. In the second group all bars are a quarter as long, in the third a ninth. b: six bars of the same height for "
       "1s to 3d, divided into the motion around the proton below and the motion in and out above. For the s states the lower part is missing. "
       "It is two thirds for 2p, 44 percent for 3p and 80 percent for 3d.")
TINTS = {"series1": "series1!45", "series2": "series2!45", "series3": "series3!45", "ink": "ink!30"}


def box(p, x0, x1, y0, y1, color):
    p.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=0.6, closed=True, fill=TINTS[color], layer=1)


@figure("q2-08-balance", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def balance(a, b):
    a.view(-0.75, 4.6, -0.6, 4.0)
    g = ph.Frame(a, (0.5, 3.6), (-30, 16), box=(0, 0, 4.3, 3.6))
    g.axes("", r"E/\mathrm{eV}", "", "", xticks=[], yticks=[-20, -10, 0, 10], over=(0.1, 0.25), grid=False, xat=0)
    for n in (1, 2, 3):
        for i, (v, color) in enumerate(((1, "series2"), (-2, "series1"), (-1, "ink"))):
            x = n - 0.33 + 0.22 * i
            (x0, y0), (x1, y1) = g(x, 0), g(x + 0.2, v * ER / n ** 2)
            box(a, x0, x1, y0, y1, color)
        a.label(g(n + (0.12 if n == 1 else 0), 0 if n == 1 else ER / n ** 2), f"n = {n}", pos="above", size="footnotesize", gap=3)
    for i, (words, color) in enumerate((("kinetic", "series2"), ("potential", "series1"), ("sum", "ink"))):
        x, y = g(1.75, -14 - 5.5 * i)
        box(a, x, x + 0.22, y - 0.11, y + 0.11, color)
        a.text((x + 0.22, y), words, pos="right", size="footnotesize", gap=4)
    a.caption = "mean energies"
    b.view(-0.6, 4.75, -0.6, 4.0)
    h = ph.Frame(b, (0, 6), (0, 1.1), box=(0, 0, 3.3, 3.6))
    h.axes("", "", "", "", xticks=[], yticks=[0, 0.5, 1], over=(0.0, 0.1), grid=False)
    for i, (n, l) in enumerate(STATES):
        part = 2 * l * (l + 1) / (n * (2 * l + 1))
        (x0, y0), (x1, y1) = h(i + 0.18, 0), h(i + 0.86, 1)
        if part:
            box(b, x0, x1, y0, h(0, part)[1], "series3")
        box(b, x0, x1, h(0, part)[1], y1, "series2")
        b.text(((x0 + x1) / 2, y0), NAME[n, l], pos="below", size="footnotesize", gap=3)
    b.text(h(6, 0.4), "around", pos="right", size="footnotesize", gap=2)
    b.text(h(6, 0.9), "in and out", pos="right", size="footnotesize", gap=2)
    b.caption = "parts of the kinetic energy"
