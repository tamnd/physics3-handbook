"""S15, Chapter 13, fig:flu-lab-plot (lab:flu-bottle, sec:flu-bottle-lab). The simulated ranges of the three jets
(LAB_RUNS of _s15_13d.py, tbl:flu-lab-readings) against the range from theory 2 sqrt(h H), both in cm: the nine
runs as small dots, the three means as short bars, and the line where the measured range equals the theory. All
three means lie below the line, 3, 4 and 7 per cent, as the model makes them (LAB_C = 0.98 and the 0.5 cm of
surface tension, LAB_ST); the top hole lies furthest below.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_13d import LAB_MEAN, LAB_RTH, LAB_RUNS  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert [f"{m * 100:.1f}" for m in LAB_MEAN] == ["28.8", "27.8", "20.8"]
assert [f"{r * 100:.1f}" for r in LAB_RTH] == ["29.7", "28.9", "22.4"]

NAMES = ("bottom hole", "middle hole", "top hole")

ALT = ("A graph of the measured range R in centimetres, from 18 to 32, against two times the square root of h H, "
       "also in centimetres from 18 to 32. A straight line, where the two ranges are equal, is marked "
       "measured equals theory. Three groups of small dots, the simulated runs, sit below the line: "
       "the top hole near 22.4 on the axis, and the middle and bottom holes near 28.9 and 29.7. A short bar marks "
       "the mean of each group: 20.8 for the top hole, 27.8 for the middle hole and 28.8 for the bottom hole. "
       "The top hole lies furthest below the line.")


@figure("s15-13-lab-plot", size=(3.9, 2.1), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (18, 32), (18, 32), box=(0, 0, 2.9, 1.6))
    f.axes(r"2\sqrt{hH}", "R", "cm", "cm", xticks=[18, 22, 26, 30], yticks=[18, 22, 26, 30],
           over=(0.15, 0.12))
    f.curve(lambda x: x, 18, 32, color="muted")
    c.text(f(23.4, 22.8), "measured = theory", pos="below right")
    for th, runs, mean in zip(LAB_RTH, LAB_RUNS, LAB_MEAN):
        for r in runs:
            f.point(th * 100, r * 100, color="series1", r=1.1)
        c.segment(f(th * 100 - 0.35, mean * 100), f(th * 100 + 0.35, mean * 100), color="ink", width=1.4)
    c.text(f(22.4 + 0.4, 20.8 - 0.4), NAMES[2], pos="below right")
    c.text(f(28.9 + 0.3, 27.5 - 0.4), NAMES[1], pos="below right")
    c.text(f(29.7 + 0.5, 28.9), NAMES[0], pos="right")
