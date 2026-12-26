"""F5, Chapter 1, fig:gop-cost. The time of one call of Land against the number of passes of its loop.

BenchmarkLand of examples/F5/fall/fall_test.go, run with go test -run '^$' -bench Land -count 3 under go1.26.5 on
linux/amd64, an AMD EPYC server with 8 cores shared with other jobs, on 24 December 2026. The drop of 20 m with the
steps 0.1, 0.01, 0.001 and 0.0001 s needs 21, 203, 2021 and 20197 passes (_f5_01.land, counted below). The line is
the cost per pass of the fastest run of the shortest step, 94069 ns / 20197 = 4.66 ns.
"""

import math

from _f5_01 import G, H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# ns per call, three runs of each case, in the order printed
RUNS = {0.1: (126.5, 71.60, 101.1), 0.01: (1135, 1406, 1018), 0.001: (10697, 10779, 9996),
        0.0001: (94069, 117176, 100881)}


def passes(h, g, dt):
    """The number of passes of the loop of Land."""
    t, y, v, n = 0.0, h, 0.0, 0
    while True:
        n += 1
        nxt = y + v * dt
        if nxt <= 0:
            return n
        t, y, v = t + dt, nxt, v - g * dt


NP = {dt: passes(H, G, dt) for dt in RUNS}
COST = min(RUNS[0.0001]) / NP[0.0001]
assert list(NP.values()) == [21, 203, 2021, 20197] and f"{COST:.2f}" == "4.66"
assert f"{max(RUNS[0.1]) / min(RUNS[0.1]):.1f}" == "1.8"

ALT = ("A graph with logarithmic scales of the time of one call, from 10 ns to 1 ms, against the number of passes of "
       "the loop, from 10 to 100000. Three dots stand at each of 21, 203, 2021 and 20197 passes, close together, "
       "most spread at 21 passes. A straight line rising to the right, labelled 4.66 ns per pass, runs through the "
       "lowest dot at 20197 passes and close to the others.")


@figure("f5-01-cost", size=(FULL, 2.4), aspect="auto", alt=ALT)
def cost(c):
    f = ph.Frame(c, (1, 5), (1, 6), box=(0, 0, 3.6, 1.9))
    f.axes("\\text{passes}", "\\text{time of a call}", "", "ns", xticks=[1, 2, 3, 4, 5],
           xticklabels=["10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"], yticks=[1, 2, 3, 4, 5, 6],
           yticklabels=["10", "10^{2}", "10^{3}", "10^{4}", "10^{5}", "10^{6}"], grid=False)
    f.curve(lambda x: x + math.log10(COST), 1.05, 4.95, color="accent", width=style.CONSTR)
    for dt, runs in RUNS.items():
        for ns in runs:
            f.point(math.log10(NP[dt]), math.log10(ns), r=1.7)
    c.text(f(2.2, 2.2 + math.log10(COST)), "4.66 ns per pass", pos="below right", color="accent")
