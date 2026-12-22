"""F1, Chapter 1, fig:fer-lab-day. The simulated readings of lab:fer-water-day: the water that a home of four people
used since 07:00, against the time of day, with the range and the value of the tree of fig:fer-lab-tree.

The readings are simulated, not measured: they are those of the table of the lab, in cubic metres.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame, gm, spread

# (hours after 07:00, reading in cubic metres), simulated
READINGS = [(0, 1307.642), (2, 1307.852), (5, 1307.882), (7, 1307.934), (11, 1307.975), (14, 1308.161),
            (16, 1308.259), (24, 1308.276)]
USED = [round((m - READINGS[0][1]) * 1000) for _, m in READINGS]
LEAVES = [(4, 8), (6, 12), (0.20, 0.35)]
V = 4 * gm(4, 8) * gm(6, 12) / gm(0.20, 0.35)
F = math.exp(math.sqrt(sum(spread(a, b) ** 2 for a, b in LEAVES)))
LO, HI = V / F, V * F
assert USED == [0, 210, 240, 292, 333, 519, 617, 634]
assert round(V) == 726 and round(LO) == 413 and round(HI) == 1276

ALT = ("A graph of the litres used since 07:00, from 0 to 1400 up, against the time of day from 07:00 to 07:00 the next "
       "day across. The words simulated readings are at the top left. Eight dots joined by a line climb to 210 litres "
       "at 09:00, rise slowly to 333 litres at 18:00, climb to 617 litres at 23:00 and end at 634 litres at 07:00. A "
       "dashed line at 726 litres is marked tree. At the right end, a shaded bar runs from 413 to 1276 litres.")


@figure("f1-01-lab-day", size=(FULL, 2.6), alt=ALT)
def lab_day(c):
    f = Frame(c, (0, 27), (0, 1400), (0, 0, 4.4, 2.1))
    hours = [0, 4, 8, 12, 16, 20, 24]
    f.axes(xlabel="time of day", ylabel="litres used since 07:00", xticks=hours, xticklabels=[""] * len(hours),
           yticks=[0, 400, 800, 1200])
    for h in hours:                     # clock times as words, so that the colon is not a relation of math
        x, y = f(h, 0)
        c.text((x, y - 0.05), f"{(7 + h) % 24:02d}:00", pos="below")
    c.region([f(24.8, LO), f(26.2, LO), f(26.2, HI), f(24.8, HI)], color="accent", k=0.8)
    f.hline(V, color="accent", width=0.9, dash="dashed", x1=26.2)
    c.text(f(0.3, V), "tree, 726 L", pos="above right", color="accent")
    c.text(f(26.2, HI), "1276 L", pos="above left", color="accent")
    c.text(f(26.2, LO), "413 L", pos="below left", color="accent")
    c.text(f(0.3, 1330), "simulated readings", pos="right")
    xs = [h for h, _ in READINGS]
    c.path(f.pts(xs, USED), color="ink", width=0.6)
    for x, y in zip(xs, USED):
        f.mark(x, y, color="ink", r=1.6)
    c.text(f(23.9, USED[-1] - 25), "meter, 634 L", pos="below left")
