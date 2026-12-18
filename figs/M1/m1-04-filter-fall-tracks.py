"""M1, Chapter 4, fig:filter-fall-tracks. The tracks of lab:coffee-filters: the distance fallen against time.

A simulated run, not a measurement (the record of _m1_04_lab.py). For each stack of 1 to 5 nested filters the figure
shows the first of its five drops, one dot for each frame of a 30 frames per second video, as Tracker reads it. Each
track starts on a curve and becomes a straight line: the stack reaches its terminal speed. The straight line over the
last metre (y > 1 m) is the fit that gives the speed of the drop. The first drops give 1.12, 1.54, 1.88, 2.24 and
2.50 m/s; one stack of 5 filters reaches the floor in 0.97 s, one filter in 1.87 s.
"""

from _m1_04 import Frame, lfit
from _m1_04_lab import HEIGHT, RUNS

from phb.figlib import FULL, figure, style

FIRST = []
for n, _, _, _, tracks in RUNS:
    tr = tracks[0]
    sel = [(t, y) for t, y in tr if y > HEIGHT / 2]
    m, c0, _, _ = lfit([a for a, b in sel], [b for a, b in sel])
    FIRST.append((n, tr, m, c0, sel[0][0], tr[-1][0]))
assert [round(v, 2) for _, _, v, *_ in FIRST] == [1.12, 1.54, 1.88, 2.24, 2.50], [v for _, _, v, *_ in FIRST]
assert abs(FIRST[0][5] - 1.87) < 0.01 and abs(FIRST[4][5] - 0.97) < 0.01

ALT = ("A graph of the distance fallen in metres, from 0 to 2, against time in seconds, from 0 to 2, for stacks of 1 "
       "to 5 nested coffee filters. Each stack is a line of dots, one dot for each frame of a video at 30 frames per "
       "second. Each line of dots bends at first and then becomes straight. A dashed line at 1 metre marks the last "
       "metre of the fall, where a straight line is fitted to the dots of each stack. The heavier the stack, the "
       "steeper its line: the stack of 5 filters reaches 2 metres in about 0.97 seconds, one filter in about 1.87 "
       "seconds. A note says that the run is simulated.")


@figure("m1-04-filter-fall-tracks", size=(FULL, 2.5), alt=ALT)
def tracks(c):
    f = Frame(c, (0, 2.0), (0, 2.0), (0, 0, 10.0, 4.4))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="y\\,(\\mathrm{m})", xticks=[0, 0.5, 1.0, 1.5, 2.0],
           xticklabels=["0", "0.5", "1.0", "1.5", "2.0"], yticks=[0, 0.5, 1.0, 1.5, 2.0],
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0"])
    c.segment(f(0, 1.0), f(2.0, 1.0), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(1.98, 1.0), "fit over the last metre", pos="below left", size="small", color="mutedtext")
    for n, tr, m, c0, t0, t1 in FIRST:
        col = f"series{n}"
        c.segment(f(t0 - 0.06, m * (t0 - 0.06) + c0), f(t1 + 0.03, m * (t1 + 0.03) + c0), color=col,
                  width=style.CTRL)
        for t, y in tr:
            c.point(f(t, y), color=col, r=1.1)
        lab = "n = 1" if n == 1 else f"{n}"
        c.label(f(t1, tr[-1][1] + 0.04), lab, pos="above", size="small", color=col)
    c.text(f(1.98, 0.1), "simulated run", pos="left", size="small", color="mutedtext")
