"""Q2, Chapter 11, fig:ptb-lab-rests. The rests of six Balmer lines after each step of the calculation, from the wavelengths of the table in the lab.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import RH, FINE, near  # noqa: E402

# name, lower and upper state (n, l, j), measured wavelength in vacuum in nm
TABLE = [("A", (2, 1, 1.5), (3, 2, 2.5), 656.46647), ("B", (2, 1, 0.5), (3, 2, 1.5), 656.45226), ("C", (2, 1, 1.5), (4, 2, 2.5), 486.27195),
         ("D", (2, 1, 0.5), (5, 2, 1.5), 434.16472), ("E", (2, 0, 0.5), (3, 1, 1.5), 656.45377), ("F", (2, 0, 0.5), (4, 1, 1.5), 486.26449)]


def deep(s, step):
    n, l, j = s
    x = {2: 1 / (l + 0.5), 3: 1 / (j + 0.5)}.get(step)
    return RH / n ** 2 + (FINE / n ** 3 * (x - 3 / (4 * n)) if x else 0)


REST = {k: [29.979246 * (1e7 / w - deep(low, s) + deep(up, s)) for s in (1, 2, 3)] for k, low, up, w in TABLE}
for _k, _r in {"A": (2.19, -3.23, -0.01), "B": (12.07, 6.66, 0.01), "C": (2.33, -3.48, -0.01), "D": (13.20, 7.17, 0.01), "E": (11.02, -21.85, -1.04),
               "F": (11.78, -22.47, -1.04)}.items():
    assert all(near(p, q, 0.012) for p, q in zip(REST[_k], _r)), (_k, REST[_k])
ALT = ("Picture a: the rests in gigahertz of six lines after the steps 1, 2 and 3. They start between 2 and 13. After step 2 four of them, in black, lie between minus "
       "3 and 7, and two red ones near minus 22. After step 3 all are close to zero. Picture b: the third step on a finer scale, from minus 2.5 to 1.5. The black "
       "dots A to D lie on zero, the red dots E and F at minus 1.04.")


@figure("q2-11-lab-rests", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def rests(a, b):
    g = ph.Frame(a, (0.7, 3.3), (-25, 15), box=(0, 0, 4.0, 3.3))
    g.axes("", r"\Delta f", "", "GHz", xticks=(1, 2, 3), yticks=(-20, -10, 0, 10), over=(0.1, 0.2), xat=-25)
    f = ph.Frame(b, (0.4, 6.6), (-2.5, 1.5), box=(0, 0, 4.0, 3.3))
    f.axes("", r"\Delta f", "", "GHz", xticks=range(1, 7), xticklabels=[r"\mathrm{" + k + "}" for k in "ABCDEF"], yticks=(-2, -1, 0, 1), over=(0.1, 0.2), xat=-2.5)
    a.segment(g(0.7, 0), g(3.3, 0), color="ink", width=style.CTRL)
    b.segment(f(0.4, 0), f(6.6, 0), color="ink", width=style.CTRL)
    for i, (k, r) in enumerate(REST.items(), 1):
        color = "accent" if k in "EF" else "ink"
        a.path([g(s, y) for s, y in enumerate(r, 1)], color=color, width=style.CTRL)
        for s, y in enumerate(r, 1):
            a.point(g(s, y), color=color, r=2.0)
        b.point(f(i, r[2]), color=color, r=2.4)
    for y, words, pos, color in ((7, "B, D", "above right", "ink"), (-3.4, "A, C", "below", "ink"), (-22.2, "E, F", "right", "accent")):
        a.text(g(2, y), words, pos=pos, color=color, gap=5)
    a.text(g(2, -25), "step", pos="below", gap=15)
    a.caption, b.caption = "the three steps", "the third step"
