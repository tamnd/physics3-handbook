"""F2, Chapter 5, fig:bdg-exr-bars (exr:bdg-bars). The budget of a length as four horizontal bars of the contributions,
in mm, labelled A to D: 0.30, 0.12, 0.08 and 0.05. The figure shows the bars only; the exercise asks for u_c, the
shares, the plain sum and the effect of halving or removing terms, so none of those is drawn. The asserts check the
numbers of the solution: u_c = 0.337 mm with the shares 79.4, 12.7, 5.6 and 2.2 percent, and 0.214 mm with the largest
contribution halved.
"""

import math

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

BARS = [("A", 0.30), ("B", 0.12), ("C", 0.08), ("D", 0.05)]
_uc = math.sqrt(sum(v * v for _, v in BARS))
assert round(_uc, 3) == 0.337
assert [round(100 * v * v / _uc ** 2, 1) for _, v in BARS] == [79.4, 12.7, 5.6, 2.2]
assert round(math.sqrt(_uc ** 2 - 0.75 * 0.30 ** 2), 3) == 0.214

ALT = ("Four horizontal bars on an axis of contribution in millimetres from 0 to 0.35, labelled A to D from the top. "
       "Bar A reaches 0.30, bar B 0.12, bar C 0.08 and bar D 0.05, each with its value written at its end.")


@figure("f2-05-exr-bars", size=(WIDE, 1.7), alt=ALT)
def exr_bars(c):
    f = ph.Frame(c, (0, 0.35), (0, 4.4), box=(0, 0, 3.3, 1.35))
    f.axes(r"u_i\ (\mathrm{mm})", "", "", "", xticks=(0, 0.1, 0.2, 0.3), yticks=(), grid=False, over=0.08)
    for j, (name, v) in enumerate(BARS):
        y = 3.6 - j
        c.polygon([f(0, y - 0.32), f(v, y - 0.32), f(v, y + 0.32), f(0, y + 0.32)], color="accent", width=0.5,
                  fill="accent")
        c.label(f(0, y), r"\text{%s}" % name, pos="left", gap=4)
        c.label(f(v, y), "%.2f" % v, pos="right", gap=3)
