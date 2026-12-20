"""E1, Chapter 10, fig:far-exr-flux-graph. The flux through one turn of a coil of 50 turns against the time (Problem
far-flux-graph).

The flux is a broken line through (0, 0), (2, 4), (5, 4) and (8, -2) in s and mWb. Its slopes are 2, 0 and
-2 mWb/s, so the emf of the 50 turns is -0.10 V, 0 and +0.10 V in the three parts.
"""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

T = [0, 2, 5, 8]               # s
PHI = [0, 4, 4, -2]            # mWb
N = 50
SLOPES = [(PHI[i + 1] - PHI[i]) / (T[i + 1] - T[i]) for i in range(3)]       # mWb/s
EMF = [-N * s * 1e-3 for s in SLOPES]                                            # V
assert SLOPES == [2.0, 0.0, -2.0]
assert [round(e, 2) for e in EMF] == [-0.10, 0.0, 0.10]

ALT = ("A graph of the flux in milliwebers against the time in seconds, from 0 to 8 seconds. The flux rises along a "
       "straight line from 0 at 0 seconds to 4 at 2 seconds, stays at 4 until 5 seconds, and falls along a straight "
       "line to minus 2 at 8 seconds.")


@figure("e1-10-exr-flux-graph", size=(WIDE, 2.5), alt=ALT)
def flux_graph(c):
    f = ph.Frame(c, (0, 8), (-3, 5), box=(0, 0, 4.4, 2.6))
    f.axes("t", r"\Phi_B", "s", "mWb", xticks=range(9), yticks=range(-3, 6), grid=True)
    c.segment(f(0, 0), f(8, 0), color="muted", width=0.5)
    f.curve((T, PHI), color="accent")
    for t, p in zip(T, PHI, strict=True):
        f.point(t, p, color="accent", r=1.8)
