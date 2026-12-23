"""E3, Chapter 5, fig:pol-real-malus. Malus's law for linear light of irradiance I0 on a sheet whose axis is at theta to
the light: an ideal sheet gives I/I0 = cos^2 theta; a real sheet with T1 = 0.76 and T2 = 0.001 gives
I/I0 = T1 cos^2 theta + T2 sin^2 theta (eq:pol-malus-real), drawn from 0 to 180 degrees with ticks every 30 degrees.
The inset shows 80 to 100 degrees with I/I0 from 0 to 0.01, a scale 100 times larger than the main plot (0 to 1):
there the real curve bottoms at T2 = 0.001 at 90 degrees (asserted) and the ideal one reaches 0. The curves are
cut where they leave the inset.
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05 import W
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

T1, T2 = 0.76, 0.001


def ideal(t):
    return math.cos(math.radians(t)) ** 2


def real(t):
    return T1 * math.cos(math.radians(t)) ** 2 + T2 * math.sin(math.radians(t)) ** 2


_ts = np.linspace(0, 180, 3601)
assert abs(min(real(t) for t in _ts) - T2) < 1e-12 and abs(_ts[int(np.argmin([real(t) for t in _ts]))] - 90) < 1e-9
assert abs(real(0) - T1) < 1e-12 and abs(ideal(90)) < 1e-12
INSET_Y = 0.01
assert abs(1.0 / INSET_Y - 100) < 1e-9

ALT = ("A graph of the irradiance behind a polarizer, as a fraction of I0, against the angle theta from 0 to 180 "
       "degrees. The ideal curve, cos squared theta, starts at 1, falls to 0 at 90 degrees and rises back to 1. The "
       "curve of a real sheet has the same shape but starts at 0.76. An inset shows 80 to 100 degrees on a scale 100 "
       "times larger, from 0 to 0.01: there the ideal curve reaches 0, but the real curve stops at T2 = 0.001.")


def _cut(f, frame, t0, t1, ymax):
    ts = np.linspace(t0, t1, 801)
    ys = np.array([f(t) for t in ts])
    keep = ys <= ymax
    return frame.pts(ts[keep], ys[keep])


@figure("e3-05-real-malus", size=(W(0.8), 2.5), alt=ALT)
def real_malus(c):
    f = ph.Frame(c, (0, 180), (0, 1), box=(0, 0, 4.0, 2.4))
    f.axes(r"\theta", r"I/I_0", xticks=range(0, 181, 30), yticks=(0, 0.25, 0.5, 0.75, 1),
           xticklabels=[f"{t}^\\circ" for t in range(0, 181, 30)], over=0.25)
    pi = f.curve(ideal, 0, 180, color="ink", width=style.VECTOR, dash="dashed")
    pr = f.curve(real, 0, 180)
    # the labels, with leaders from below the real curve on the left and above the ideal one on the right
    leader(c, f(144, ideal(144)), f(133, 0.93), "ideal", pos="above")
    leader(c, f(30, real(30)), f(21, 0.27), "real sheet", pos="below")
    # the inset, on a white ground over the grid of the main plot
    x0, y0, x1, y1 = 1.45, 1.22, 2.55, 2.3
    # a wider white ground keeps the grid off the tick labels of the inset; both curves stay below y = 0.9 here
    for x in (1.17, 2.68):
        th = 45 * x
        assert 2.4 * max(ideal(th), real(th)) < 0.95
    c.path([(1.17, 1.02), (2.68, 1.02), (2.68, 2.36), (1.17, 2.36)], color="white", width=0.1, closed=True,
           fill="white", layer=FILL)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True, fill="white",
           layer=FILL)
    g = ph.Frame(c, (80, 100), (0, INSET_Y), box=(x0, y0, x1, y1))
    for t in (80, 90, 100):
        c.tick(g(t, 0), (0, 1))
        c.label(g(t, 0), f"{t}^\\circ", pos="below", size="footnotesize", gap=2.6, tick=True)
    for v, s in ((0, "0"), (0.01, "0.01")):
        c.tick(g(80, v), (1, 0))
        c.label(g(80, v), s, pos="left", size="footnotesize", gap=2.6, tick=True)
    c.path(_cut(ideal, g, 80, 100, INSET_Y), color="ink", width=style.VECTOR, dash="dashed")
    c.path(_cut(real, g, 80, 100, INSET_Y), color="accent", width=style.CURVE)
    c.segment(g(80, T2), g(100, T2), color="muted", width=style.CONSTR, dash="dotted")
    c.label(g(98.3, T2), "T_2", pos="above", gap=2.5)
    assert len(pi) and len(pr)
