"""R1, Chapter 1, fig:gal-exr-counts, for exr:gal-lab-unknown. Simulated readings, not a measurement: the counts of
10 000 edges in steps of 8 ns, after the zero is taken away, for an unknown cable of velocity factor 0.66 in place of
the long one: 4 000 runs of 25 counts and 6 000 of 26. The answers: mean 25.6 counts, 204.8 ns, 41.5 m.
"""

from _r1_01 import C, COUNT

from phb.figlib import figure
from phb.figlib import physics as ph

N25, N26 = 4000, 6000
MEAN = (25 * N25 + 26 * N26) / (N25 + N26)
assert MEAN == 25.6 and round(MEAN * COUNT * 1e9, 1) == 204.8
assert round(0.66 * C * MEAN * COUNT + 1, 1) == 41.5

ALT = ("A bar chart of the number of runs against the count of the board, from 24 to 27. There are no runs at 24 "
       "or 27, 4000 runs at 25 counts and 6000 at 26 counts.")


@figure("r1-01-exr-counts", size=(0.8 * 5.3, 2.3), alt=ALT)
def exr_counts(c):
    f = ph.Frame(c, (23.5, 27.5), (0, 7000), box=(0, 0, 3.0, 1.8))
    f.axes("", "", xticks=[24, 25, 26, 27], yticks=[0, 2000, 4000, 6000], grid=False)
    for k, n in ((25, N25), (26, N26)):
        c.region([f(k - 0.3, 0), f(k + 0.3, 0), f(k + 0.3, n), f(k - 0.3, n)], color="accent", edge="accent")
        c.label(f(k, n), f"{n}", pos="above", color="accent")
    c.text(f(27.5, 0) + (0.3, 0), "count", pos="right", gap=2)
    c.text(f(23.5, 7000) + (-0.1, 0.3), "runs", pos="right", gap=2)
