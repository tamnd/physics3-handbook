"""M1, Chapter 2, fig:quadratic-drag-paths (the static state of the moving figure `quadratic-drag-paths`).

Paths under quadratic drag, a = g - (g/vt^2) |v| v, at 20 m/s and 45 degrees, for vt = 32.4 m/s (the golf ball of
Section 2.4), 16 m/s and 8.38 m/s (the table tennis ball), and in vacuum. A dot marks the top of each path. As the drag
grows, the top comes at a larger fraction of the range, 53, 57 and 62 percent, though nearer the thrower in metres.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import VT_GOLF, VT_TT, drag_path, vacuum_path  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402

V0, TH = 20.0, 45.0
VTS = (VT_GOLF, 16.0, VT_TT)
PATHS = [drag_path(V0, TH, vt, dt=1e-3, every=5)[0] for vt in VTS]
TOPS = [p[p[:, 1].argmax()] for p in PATHS]
FRAC = [t[0] / p[-1, 0] for t, p in zip(TOPS, PATHS)]
assert abs(PATHS[0][-1, 0] - 31.8) < 0.05 and abs(PATHS[2][-1, 0] - 9.59) < 0.01
assert FRAC[0] < FRAC[1] < FRAC[2] and abs(FRAC[0] - 0.527) < 0.005 and abs(FRAC[1] - 0.566) < 0.005
assert abs(FRAC[2] - 0.617) < 0.005

ALT = ("A dashed parabola from the origin lands near 41 m. Three solid paths start in the same direction. The path "
       "for a golf ball lands near 32 m, a middle one near 20 m, and the path for a table tennis ball lands near "
       "10 m. A dot marks the top of each; the stronger the drag, the larger the fraction of the range before the "
       "top and the steeper the fall.")


@figure("m1-02-quadratic-drag-paths", size=(FULL - 0.5, 2.2), alt=ALT)
def quadratic_paths(c):
    c.axes(0, 44, 0, 11.5, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=range(0, 45, 10),
           yticks=(0, 5, 10), over=1.5)
    pts, _ = vacuum_path(V0, TH)
    c.curve(pts, color="muted", width=0.9, dash="dashed")
    c.segment((33.5, 10.6), (35.5, 10.6), color="muted", width=0.9, dash="dashed")
    c.label((35.8, 10.6), r"\text{vacuum}", pos="right", color="muted")
    names = (r"v_t = 32.4\ \mathrm{m/s}", r"v_t = 16\ \mathrm{m/s}", r"v_t = 8.4\ \mathrm{m/s}")
    for k, (p, top) in enumerate(zip(PATHS, TOPS)):
        col = f"series{k + 1}"
        c.curve(p, color=col, width=1.2)
        c.point(top, None, color=col)
        ky = 9.4 - 1.2 * k
        c.segment((33.5, ky), (35.5, ky), color=col, width=1.2)
        c.label((35.8, ky), names[k], pos="right", color=col)
