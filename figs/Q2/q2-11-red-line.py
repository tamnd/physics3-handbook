"""Q2, Chapter 11, fig:ptb-red-line. The seven parts of the red line of hydrogen: the steps between the levels, and the light at 300 K.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import HEAT, LINES, PARTS, light, near  # noqa: E402

COL = {0: 0.0, 1: 2.2, 2: 4.2}
LOW, HIGH = {0.5: 0.0, 1.5: 0.75}, {0.5: 3.6, 1.5: 4.15, 2.5: 4.5}
NAME = {0.5: "1/2", 1.5: "3/2", 2.5: "5/2"}
SPOTS = {}  # the feet and the tops of the arrows, side by side on each level
assert len(PARTS) == 7 and near(min(w for w, _ in LINES), 656.4523, 1e-4) and near(max(w for w, _ in LINES), 656.4727, 1e-4)
ALT = ("Picture a: levels in three columns s, p and d. At the bottom two levels of n equal to 2, at the top three of n equal to 3, each with its j. Seven "
       "arrows lead down, three from d to p, two from p to s and two from s to p. Two of them are thick and red. "
       "Picture b: seven upright lines between 656.452 and 656.473 nanometres. The highest one stands at 656.466, the next one at 656.452. A "
       "curve over them has two humps at these places.")


@figure("q2-11-red-line", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def red(a, b):
    a.view(-1.1, 5.9, -0.6, 5.4)
    for l, x in COL.items():
        a.label((x + 0.6, 5.05), r"\mathrm{" + "spd"[l] + "}", pos="center")
        for ys, js in ((LOW, (0.5, 1.5) if l == 1 else (0.5,) if l == 0 else ()), (HIGH, {0: (0.5,), 1: (0.5, 1.5), 2: (1.5, 2.5)}[l])):
            for j in js:
                a.segment((x, ys[j]), (x + 1.2, ys[j]), color="ink", width=style.CURVE)
                a.label((x + 1.2, ys[j]), NAME[j], pos="right", size="footnotesize", gap=2)
    a.label((-0.15, LOW[0.5]), "n=2", pos="left")
    a.label((-0.15, HIGH[0.5]), "n=3", pos="left")
    tops = {((2, 2.5), (1, 1.5)): (0.9, 0.95), ((2, 1.5), (1, 0.5)): (0.3, 0.95), ((2, 1.5), (1, 1.5)): (0.6, 0.75),
            ((1, 1.5), (0, 0.5)): (0.45, 0.95), ((1, 0.5), (0, 0.5)): (0.2, 0.7), ((0, 0.5), (1, 1.5)): (0.9, 0.3), ((0, 0.5), (1, 0.5)): (0.65, 0.1)}
    for low, up, s in PARTS:
        u, v = tops[up, low]
        strong = s > 15
        a.arrow((COL[up[0]] + u, HIGH[up[1]]), (COL[low[0]] + v, LOW[low[1]] + 0.04), color="accent" if strong else "muted",
                width=style.CURVE if strong else style.CTRL)
    g = ph.Frame(b, (656.44, 656.485), (0, 1.2), box=(0, 0, 4.0, 3.9))
    g.axes(r"\lambda", "", "nm", "", xticks=(656.45, 656.46, 656.47, 656.48), xticklabels=["656.45", "656.46", "656.47", ""], yticks=(), over=(0.15, 0.1), grid=False)
    b.text(g(656.44, 1.2), "light", pos="right", gap=6)
    b.curve(g.fn(lambda x: light(x, HEAT), n=300), color="muted")
    done = {}
    for w, s in sorted(LINES, key=lambda q: -q[1]):
        near_by = [q for q in done if abs(q - w) < 1e-6]
        y0 = done.pop(near_by[0]) if near_by else 0
        done[w] = y0 + s / LINES[0][1]
        b.segment(g(w, y0), g(w, y0 + s / LINES[0][1]), color="accent" if s > 15 else "ink", width=2.0)
    a.caption, b.caption = "the seven steps", "the light"
