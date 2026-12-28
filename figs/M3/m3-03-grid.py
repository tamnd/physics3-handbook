"""M3, Chapter 3, fig:act-grid. The throw of @ex:act-grid-throw on a grid of N = 10 steps of 0.1 s: a ball of 0.15 kg
thrown straight up and caught after T = 1.0 s. (a) The stationary grid path (dots and segments) on the parabola
q = (g/2) t (T - t) (grey), and the point k = 7 lifted by delta = 0.25 m (open dot, dashed segments), which raises
S_d by m delta^2/Delta t. (b) Relaxation from q = 0: the grid path after 5, 20 and 50 sweeps (grey to ink), with
S_d = -0.366, -0.584 and -0.5954 J s, and the parabola (dashed)."""

import _m3_03 as k
import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

KUP, DELTA = 7, 0.25
UP = kb.GRID.copy()
UP[KUP] += DELTA
SWEEPS = ((5, "muted"), (20, "mutedtext"), (50, "ink"))
assert abs(kb.s_grid(UP) - kb.s_grid(kb.GRID) - k.M * DELTA ** 2 / kb.DT) < 1e-12
assert all(kb.s_grid(kb.relax(a)) > kb.s_grid(kb.relax(b)) for a, b in ((5, 20), (20, 50)))
ALT = ("Two panels. (a) A graph of the height in metres, from 0 to 1.6, against the time from 0 to 1 second. Eleven "
       "dots joined by straight segments lie on a grey parabola that rises to about 1.2 metres. One dot near the "
       "right is lifted above the others as an open dot, with dashed segments to its neighbours, marked delta. "
       "(b) The same axes. Three broken lines start low and flat and rise toward a dashed parabola: after 5 "
       "sweeps a low arch, after 20 sweeps a higher one, and after 50 sweeps almost on the parabola.")


@figure("m3-03-grid", size=(FULL, 2.4), panels=2, alt=ALT)
def grid(a, b):
    f = ph.Frame(a, (0, 1), (0, 1.6), box=(0, 0, 3.0, 2.0))
    f.axes("t", "q", xunit="s", yunit="m", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1, 1.5])
    f.curve(k.z_true, 0, 1, color="muted", width=style.CTRL)
    f.curve((kb.TK, kb.GRID), color="ink", width=style.CTRL)
    a.path([f(kb.TK[KUP - 1], UP[KUP - 1]), f(kb.TK[KUP], UP[KUP]), f(kb.TK[KUP + 1], UP[KUP + 1])],
           color="accent", width=style.CTRL, dash="dashed")
    for t, q in zip(kb.TK, kb.GRID):
        f.point(t, q, color="ink", r=1.8)
    a.point(f(kb.TK[KUP], UP[KUP]), color="accent", r=2.0, hollow=True)
    ph.dimension(a, f(kb.TK[KUP], kb.GRID[KUP]), f(kb.TK[KUP], UP[KUP]))
    a.label(f(kb.TK[KUP], UP[KUP]), r"\delta", pos="above", gap=4)
    a.caption = "a grid path and a lifted point"
    g = ph.Frame(b, (0, 1), (0, 1.6), box=(0, 0, 3.0, 2.0))
    g.axes("t", "q", xunit="s", yunit="m", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 0.5, 1, 1.5])
    g.curve(k.z_true, 0, 1, color="accent", width=style.CTRL, dash="dashed")
    for n, col in SWEEPS:
        q = kb.relax(n)
        g.curve((kb.TK, q), color=col, width=style.CTRL if n < 50 else style.VECTOR)
        b.label(g(0.5, q[5]), str(n), pos="above" if n == 50 else "below", gap=2, color=col, size="footnotesize")
    b.caption = "relaxation, sweep by sweep"
