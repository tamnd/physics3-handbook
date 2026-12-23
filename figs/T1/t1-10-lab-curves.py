"""T1, Chapter 10, fig:fre-lab-curves. Simulated readings of lab:fre-aa-cell, a run through 10.1 ohms to 0.80 V.

(a) The voltage under load every two hours. (b) The voltage against the charge, with the voltage at rest above it. The
area under the lower curve is 11.24 kJ, the strip between the two 0.94 kJ. The model stands in _t1_10_cell.py.
"""

from _t1_10 import PALE, SOFT
from _t1_10_cell import Q0, ROWS, rest

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HOURS = [row for k, row in enumerate(ROWS) if k % 120 == 0] + [ROWS[-1]]
assert [round(r[1], 2) for r in HOURS[:7:2]] == [1.56, 1.38, 1.27, 1.15]

ALT = ("Two graphs of the voltage, from 0 to 1.6 volts. (a) Against the time, from 0 to 24 hours. The points start "
       "at 1.56, fall fast to 1.44 in the first two hours, then steadily through 1.15 at 12 hours to 0.80 at 22.4 "
       "hours. (b) Against the charge, from 0 to 3 ampere-hours. The same curve ends at 2.6 ampere-hours. The area "
       "under it is shaded and marked 11.2 kilojoules. A dashed curve lies a little above it, and the strip between "
       "them widens to the right.")


@figure("t1-10-lab-curves", size=(FULL, 2.75), panels=2, share=True, alt=ALT)
def curves(a, b):
    f = ph.Frame(a, (0, 24), (0, 1.7), box=(0, 0, 1.85, 2.0))
    f.axes("t", "V", "h", "V", xticks=[0, 6, 12, 18, 24], yticks=[0, 0.4, 0.8, 1.2, 1.6], grid=True, over=0.1)
    a.path([f(r[0], r[1]) for r in ROWS[::15]], color="accent", width=style.CTRL)
    for r in HOURS:
        f.point(r[0], r[1], r=1.7, color="accent")
    a.caption = "against the time"
    g = ph.Frame(b, (0, 3), (0, 1.7), box=(0, 0, 1.85, 2.0))
    g.axes("q", "V", r"\mathrm{A\,h}", "V", xticks=[0, 1, 2, 3], yticks=[0, 0.4, 0.8, 1.2, 1.6], grid=True, over=0.1)
    load = [g(r[2], r[1]) for r in ROWS[::15]] + [g(ROWS[-1][2], ROWS[-1][1])]
    idle = [g(r[2], rest(r[2] / Q0)) for r in ROWS[::15]] + [g(ROWS[-1][2], rest(ROWS[-1][2] / Q0))]
    b.polygon([g(0, 0), *load, g(ROWS[-1][2], 0)], fill=PALE, color=None)
    b.polygon([*load, *reversed(idle)], fill=SOFT, color=None)
    b.path(idle, color="ink", width=style.VECTOR, dash="dashed")
    b.path(load, color="accent", width=style.CURVE)
    b.label(g(1.25, 0.55), r"11.2\,\mathrm{kJ}", pos="center")
    b.text(g(1.55, 1.3), "at rest", pos="above right", gap=2, size="footnotesize")
    b.caption = "against the charge"
