"""S15, Chapter 13, fig:flu-lab-plot (lab:flu-bottle, sec:flu-bottle-lab). The simulated ranges of the three jets
(LAB_RUNS of _s15_13d.py, tbl:flu-lab-readings) against the range from theory 2 sqrt(h H), both in cm: the nine
runs as small dots, the three means as short bars, and the line where the measured range equals the theory. All
three means lie 3 to 4 per cent below the line, as the model makes them (LAB_C = 0.97).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from _s15_13d import LAB_MEAN, LAB_RTH, LAB_RUNS  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert [f"{m * 100:.1f}" for m in LAB_MEAN] == ["32.9", "31.3", "23.4"]
assert [f"{r * 100:.1f}" for r in LAB_RTH] == ["33.8", "32.5", "24.1"]

NAMES = ("bottom hole", "middle hole", "top hole")

ALT = ("A graph of the measured range R in centimetres, from 20 to 36, against two times the square root of h H, "
       "also in centimetres from 20 to 36. A straight line, where the two ranges are equal, is marked "
       "measured equals theory. Three groups of small dots, the simulated runs, sit a little below the line: "
       "the top hole near 24 on the axis, and the middle and bottom holes near 32.5 and 34. A short bar marks "
       "the mean of each group: 23.4 for the top hole, 31.3 for the middle hole and 32.9 for the bottom hole.")


@figure("s15-13-lab-plot", size=(3.9, 2.1), alt=ALT)
def lab_plot(c):
    f = ph.Frame(c, (20, 36), (20, 36), box=(0, 0, 2.9, 1.6))
    f.axes(r"2\sqrt{hH}", "R", "cm", "cm", xticks=[20, 24, 28, 32, 36], yticks=[20, 24, 28, 32, 36],
           over=(0.15, 0.12))
    f.curve(lambda x: x, 20, 36, color="muted")
    c.text(f(27.2, 25.9), "measured = theory", pos="below right")
    for th, runs, mean in zip(LAB_RTH, LAB_RUNS, LAB_MEAN):
        for r in runs:
            f.point(th * 100, r * 100, color="series1", r=1.1)
        c.segment(f(th * 100 - 0.7, mean * 100), f(th * 100 + 0.7, mean * 100), color="ink", width=1.4)
    c.text(f(24.1 + 0.4, 23.4 - 0.3), NAMES[2], pos="below right")
    c.text(f(32.5 + 0.5, 31.3 - 0.7), NAMES[1], pos="below right")
    c.text(f(33.8 + 0.8, 32.9), NAMES[0], pos="right")
