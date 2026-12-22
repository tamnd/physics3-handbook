"""S14, Chapter 8, fig:trd-scales-trace (lab:trd-two-scales, SIMULATED). The readings of scale A (filled dots, series1)
and scale B (rings, series2) in the third run, while the reader walks and pulls a friend along, against the time from
0 to 12 s, every 0.5 s (LAB of _s14_08b, run 3: 25 readings of each scale, largest 35.0 N).
"""

from _s14_08b import LAB

from phb.figlib import figure
from phb.figlib import physics as ph

TS, _, A, B = LAB[2]
assert len(TS) == 25 and max(A.max(), B.max()) == 35.0

ALT = ("A graph of the force in newtons, from 0 to 40, against the time in seconds, from 0 to 12. Filled dots mark "
       "the readings of scale A and rings mark the readings of scale B, every half second. The pull rises from zero "
       "in the first two seconds, rises and falls between about 14 and 35 newtons, and falls to zero at 12 seconds. "
       "At each time the ring and the dot lie at nearly the same height.")


@figure("s14-08-scales-trace", size=(4.6, 2.4), aspect="auto", alt=ALT)
def scales_trace(c):
    f = ph.Frame(c, (0, 12.5), (0, 40), box=(0.0, 0.0, 3.6, 2.0))
    f.axes("t", "F", "s", "N", xticks=range(0, 13, 2), yticks=[0, 10, 20, 30, 40], over=(0.06, 0.08))
    for t, a, b in zip(TS, A, B):
        c.point(f(t, a), color="series1", r=1.9)
        c.point(f(t, b), color="series2", hollow=True, r=2.9)
    x, y = 2.55, 0.42                                       # the key, in the units of the drawing
    c.point((x, y), color="series1", r=1.9)
    c.text((x + 0.06, y), "scale A", pos="right", gap=2)
    c.point((x, y - 0.22), color="series2", hollow=True, r=2.9)
    c.text((x + 0.06, y - 0.22), "scale B", pos="right", gap=2)
