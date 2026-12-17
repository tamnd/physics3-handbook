"""M1, Chapter 5, fig:prob-force-graph. The force of a racket on a ball against time, for the exercise on the
impulse from a force-time graph."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import Frame

ALT = ("A graph of force against time. The force rises in a straight line from 0 to 400 N in the first 2 ms, "
       "stays at 400 N until 6 ms, and falls in a straight line to 0 at 8 ms.")

PTS = [(0.0, 0.0), (2.0, 400.0), (6.0, 400.0), (8.0, 0.0)]   # (t in ms, F in N)


@figure("m1-05-prob-force-graph", size=(WIDE, 2.0), alt=ALT)
def graph(c):
    f = Frame(c, (0, 10), (0, 500), (0, 0, 8.0, 3.2))
    f.axes(xlabel="t\\,(\\mathrm{ms})", ylabel="F\\,(\\mathrm{N})", xticks=(0, 2, 4, 6, 8, 10),
           yticks=(0, 100, 200, 300, 400, 500))
    c.region(f.pts([p[0] for p in PTS], [p[1] for p in PTS]), color="accent", k=0.85)
    c.path(f.pts([p[0] for p in PTS], [p[1] for p in PTS]), color="accent", width=1.4)
