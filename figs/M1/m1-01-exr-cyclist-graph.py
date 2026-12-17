"""M1, Chapter 1, fig:exr-cyclist-graph. The x-t graph of a cyclist for Problem exr:cyclist-graph.

Straight parts: 0 to 1200 m in 4 min (+5.0 m/s), a wait of 2 min, back to 900 m in 1 min (-5.0 m/s), then at rest.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure

PTS = [(0, 0), (4, 1200), (6, 1200), (7, 900), (8, 900)]
assert (PTS[1][1] - PTS[0][1]) / (60 * (PTS[1][0] - PTS[0][0])) == 5.0
assert (PTS[3][1] - PTS[2][1]) / (60 * (PTS[3][0] - PTS[2][0])) == -5.0

ALT = ("A position graph against time in minutes. A straight rise from 0 to 1200 metres in 4 minutes, a flat part "
       "to 6 minutes, a straight fall to 900 metres at 7 minutes, and a flat part to 8 minutes.")


@figure("m1-01-exr-cyclist-graph", size=(WIDE, 2.3), alt=ALT)
def cyclist(c):
    f = Frame(c, (0, 8.4), (0, 1350), (0, 0, 8.4, 4.0))
    f.axes(xlabel="t\\,(\\mathrm{min})", ylabel="x\\,(\\mathrm{m})", xticks=range(1, 9),
           yticks=[300, 600, 900, 1200])
    c.curve([f(t, x) for t, x in PTS], color="accent")
