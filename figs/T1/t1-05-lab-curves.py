"""T1, Chapter 5, fig:htr-lab-curves. The simulated readings of lab:htr-cup-cooling, every fifth minute.

(a) The temperatures with the fit T = 21 + (T0 - 21) exp(-t/tau) to the mug with the lid, tau = 75.7 min. (b) The
logarithm of the excess over the room, with the same fit as a straight line. The readings are in _t1_05_lab.
"""

import math

from _t1_05_lab import LID, OPEN, T0, TA, TAU

from phb.figlib import FULL, figure
from phb.figlib import physics as ph
ALT = ("Simulated readings of the two mugs over 90 minutes, in two graphs. (a) The temperatures. The mug with "
       "the lid falls from 74 to 37 degrees Celsius along a fitted curve. The open mug falls faster, from 73 to "
       "30 degrees. (b) The logarithm of the excess over the room. The points of the mug with the lid lie on a "
       "straight line from 4.0 to 2.8. The points of the open mug fall more steeply at first and bend, down to "
       "2.2.")


@figure("t1-05-lab-curves", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def curves(a, b):
    f = ph.Frame(a, (0, 90), (20, 80), box=(0, 0, 2.05, 1.75))
    f.axes("t", "T", "min", r"^\circ\mathrm{C}", xticks=range(0, 91, 30), yticks=range(20, 81, 20), over=0.15)
    f.curve(lambda t: TA + (T0 - TA) * math.exp(-t / TAU), 0, 90, color="series1", width=0.8)
    g = ph.Frame(b, (0, 90), (2, 4.2), box=(0, 0, 2.05, 1.75))
    g.axes("t", r"\ln\,(T - T_\mathrm{a})/\mathrm{K}", "min", "", xticks=range(0, 91, 30), yticks=[2, 2.5, 3, 3.5, 4],
           over=0.15)
    g.curve(lambda t: math.log(T0 - TA) - t / TAU, 0, 90, color="series1", width=0.8)
    for t in range(0, 91, 5):
        for ys, col in ((LID, "series1"), (OPEN, "series2")):
            f.point(t, ys[t], color=col, r=1.6)
            g.point(t, math.log(ys[t] - TA), color=col, r=1.6)
    a.text(f(38, LID[38]), "with the lid", pos="above right", gap=4, color="series1", size="small")
    a.text(f(30, OPEN[30]), "open", pos="below left", gap=4, color="series2", size="small")
    b.text(g(38, math.log(LID[38] - TA)), "with the lid", pos="above right", gap=4, color="series1", size="small")
    b.text(g(40, math.log(OPEN[40] - TA)), "open", pos="below left", gap=4, color="series2", size="small")
    a.caption = "the temperature"
    b.caption = "the logarithm of the excess"
