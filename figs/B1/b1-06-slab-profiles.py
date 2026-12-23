"""B1, Chapter 6, fig:cok-slab-profiles, Section 2 (a slab heated from both faces). The temperature in a slab of
thickness L whose faces are held at T_s from t = 0, at five times s = D t / L^2 = 0.005, 0.02, 0.05, 0.1 and 0.2,
from the series eq:cok-slab-series (_b1_06.slab). The axis across is the place from one face, in units of L. The
asserts check that the first curve is still at T_0 in the middle and that at s = 0.2 the centre has risen to
1 - (4/pi) exp(-0.2 pi^2) = 0.82 of the step."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_06 import slab

S = (0.005, 0.02, 0.05, 0.1, 0.2)
COL = ("series1", "series2", "series3", "series4", "series5")
assert slab(0.0, 0.005) > 0.9999
assert round(1 - slab(0.0, 0.2), 2) == round(1 - 4 / math.pi * math.exp(-0.2 * math.pi ** 2), 2) == 0.82

ALT = ("A graph of the temperature, from T_0 at the bottom to T_s at the top, against the place across a slab, from "
       "0 to 1 in units of L. Five curves, labelled D t over L squared equal to 0.005, 0.02, 0.05, 0.1 and 0.2, "
       "start at T_s at both faces. The first is a flat bottom with steep sides. Later curves rise in the middle, "
       "and the last is a shallow dip whose middle is at about 0.82 of the way from T_0 to T_s.")


@figure("b1-06-slab-profiles", size=(4.2, 2.6), aspect="auto", alt=ALT)
def slab_profiles(c):
    ph.plot_frame(c, 0, 1, 0, 1, x="x/L", y="T", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[0, 1],
                  yticklabels=["T_0", r"T_\mathrm{s}"])
    for s, col in zip(S, COL):
        pts = [(k / 200, 1 - slab(k / 200 - 0.5, s)) for k in range(201)]
        c.curve(pts, color=col)
        if s == S[0]:      # the first curve is flat in the middle: name it on its right side
            c.label((0.925, 1 - slab(0.425, s)), rf"\text{{{s:g}}}", pos="right", color=col, size="footnotesize")
        else:
            c.label((0.5, 1 - slab(0.0, s)), rf"\text{{{s:g}}}", pos="above", color=col, size="footnotesize")
    c.label((1.0, 0.12), r"Dt/L^2", pos="left", color="mutedtext")
