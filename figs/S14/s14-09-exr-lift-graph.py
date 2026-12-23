"""S14, Chapter 9, fig:wgt-exr-lift-graph (exr:wgt-lift-graph, made up). The reading of a scale under a passenger of
65.0 kg in a lift that starts from rest and goes down (GRAPH of _s14_09c): 637.7 N at rest until 2.0 s, 572.7 N until
3.8 s (1.00 m/s^2 down), 637.7 N until 11.7 s (steady), 686.4 N until 14.1 s (0.75 m/s^2 up, slowing), 637.7 N at rest
until 16.0 s. The ticks sit at the ends of the stages and at the three readings, so that the reader can read them.
"""

from _s14_09c import GRAPH_1, GRAPH_3, GRAPH_REST, GRAPH_T, graph_reading

from phb.figlib import figure
from phb.figlib import physics as ph

TS = [0.0, *GRAPH_T]
XT = [0.0, 2.0, 3.8, 11.7, 14.1, 16.0]
assert tuple(TS) == tuple(XT) and (GRAPH_REST, GRAPH_1, GRAPH_3) == (637.7, 572.7, 686.4)

ALT = ("A graph of the reading of the scale in newtons, from 540 to 720, against the time in seconds, from 0 to 17. "
       "It is made of flat steps: 637.7 from 0 to 2.0 seconds, 572.7 from 2.0 to 3.8 seconds, 637.7 from 3.8 to 11.7 "
       "seconds, 686.4 from 11.7 to 14.1 seconds, and 637.7 again from 14.1 to 16.0 seconds.")


@figure("s14-09-exr-lift-graph", size=(4.8, 1.9), aspect="auto", alt=ALT)
def lift_graph(c):
    f = ph.Frame(c, (0, 17), (540, 720), box=(0.0, 0.0, 4.0, 1.5))
    f.axes("t", "F_N", "s", "N", xticks=XT, xticklabels=[f"{t:.1f}" if t else "0" for t in XT],
           yticks=[GRAPH_1, GRAPH_REST, GRAPH_3], yticklabels=[f"{v:.1f}" for v in (GRAPH_1, GRAPH_REST, GRAPH_3)],
           over=(0.05, 0.08))
    xs, ys = [], []
    for t0, t1 in zip(TS[:-1], TS[1:]):
        v = graph_reading((t0 + t1) / 2)
        xs += [t0, t1]
        ys += [v, v]
    f.curve((xs, ys), color="accent")
