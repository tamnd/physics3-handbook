"""F4, Chapter 13, fig:var-trials. The family y_a = x/2 + a x (2 - x) and the time of a bead on it.

(a) Four members, a = 0, 0.25, 0.5 and 1.0, drawn to scale in metres with the depth downward, from the start (0, 0)
to the end (2.0, 1.0). (b) The sliding time T(a) from family_time (x = u^2 and the midpoint rule, N = 600) for
a from 0 to 1.2, with the four members marked: 1.010, 0.862, 0.830 and 0.881 s. The least time is 0.830 s at
a = 0.52, where a short level line marks the zero slope. The dashed line is the time on the cycloid, 0.806 s.
"""

import numpy as np
from _f4_13 import T_CYC, X, family_time

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

AS = (0.0, 0.25, 0.5, 1.0)
TS = [family_time(a) for a in AS]
GRID = np.linspace(0.0, 1.2, 121)
TG = np.array([family_time(a) for a in GRID])
A_BEST = float(GRID[int(np.argmin(TG))])
FINE = np.linspace(A_BEST - 0.01, A_BEST + 0.01, 21)
A_BEST = float(FINE[int(np.argmin([family_time(a) for a in FINE]))])
T_BEST = family_time(A_BEST)
assert [round(t, 3) for t in TS] == [1.010, 0.862, 0.830, 0.881]
assert round(A_BEST, 2) == 0.52 and round(T_BEST, 3) == 0.830 and round(T_CYC, 3) == 0.806

ALT = ("(a) Four tracks from the start down to the end, 2 metres along and 1 metre lower: the straight ramp, a = 0, "
       "and three that bow downward more and more, a = 0.25, 0.5 and 1. The last dips half a metre below the end. "
       "(b) A graph of the time of a bead against a, from 0 to 1.2. It falls from 1.010 seconds at a = 0 to a "
       "lowest value of 0.830 seconds at a = 0.52, where the curve is level, and rises to 0.881 seconds at a = 1. "
       "A dashed level line at 0.806 seconds, the time on the cycloid, lies below the whole curve.")


def track(a, x):
    return x / 2 + a * x * (X - x)


@figure("f4-13-trials", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def trials(a, b):
    xs = np.linspace(0, X, 200)
    for k in AS:
        a.path(np.stack([xs, -track(k, xs)], axis=1), color="accent" if k == 0.5 else "ink", width=style.CURVE)
    a.point((0, 0), r=2.0)
    a.point((X, -1.0), r=2.0)
    a.label((1.0, -0.5), "a = 0", pos=63, gap=3)
    a.label((1.0, -0.62), "0.25", pos="center", size="small")
    a.label((1.5, -track(0.5, 1.5)), "0.5", pos="below", gap=2.5, color="accent")
    a.label((1.25, -track(1.0, 1.25)), "1", pos="below", gap=2.5)
    a.caption = "four tracks"

    f = ph.Frame(b, (0, 1.2), (0.78, 1.03), box=(0, 0, 2.6, 2.0))
    f.axes("a", "T", "", "s", xticks=(0, 0.5, 1.0), yticks=(0.8, 0.9, 1.0))
    b.path(f.pts([0, 1.2], [T_CYC, T_CYC]), color="ink", width=style.CTRL, dash="dashed")
    b.text(f(0.02, T_CYC), "cycloid", pos="above right", size="small")
    f.curve((GRID, TG), color="ink")
    b.path(f.pts([A_BEST - 0.15, A_BEST + 0.15], [T_BEST, T_BEST]), color="muted", width=style.CTRL)
    for k, t in zip(AS, TS):
        f.point(k, t, r=2.0, color="accent" if k == 0.5 else "ink")
    b.label(f(AS[0], TS[0]), f"{TS[0]:.3f}", pos="right", gap=3, size="small")
    b.label(f(AS[1], TS[1]), f"{TS[1]:.3f}", pos="above right", gap=2, size="small")
    b.label(f(A_BEST, T_BEST), f"{T_BEST:.3f}", pos="above", gap=4, size="small", color="accent")
    b.label(f(AS[3], TS[3]), f"{TS[3]:.3f}", pos="above left", gap=2, size="small")
    b.caption = "time of a bead"
