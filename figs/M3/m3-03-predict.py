"""M3, Chapter 3, fig:act-predict. Three paths of the throw of @ex:act-throw between two hands 4.0 m apart, each taking
1.0 s with x = v_x t: the straight line (a = 0), a low arc z_a with a = 0.5 that rises 0.61 m, and a high arc with
a = 2 that rises 2.45 m. The true path, a = 1, is left out: the reader guesses."""

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, k.T, 201)
XS = k.VX * TS
TRUE = np.array([k.z_true(t) for t in TS])
assert abs(0.5 * TRUE.max() - 0.613) < 1e-3 and abs(2 * TRUE.max() - 2.45) < 0.01
ALT = ("Two dots mark two hands 4 metres apart at the same height. Three paths join them: a straight line, a low arc "
       "that rises about 0.6 metres, and a high arc that rises about 2.5 metres.")


@figure("m3-03-predict", size=(0.7 * FULL, 2.2), alt=ALT)
def predict(c):
    c.view(-0.5, 4.5, -0.95, 2.85)
    for a in (0.0, 0.5, 2.0):
        c.path(np.stack([XS, a * TRUE], axis=1), color="ink", width=style.VECTOR)
    for x in (0.0, k.D):
        c.point((x, 0.0), color="ink", r=2.2)
    c.text((k.D / 2, 0.0), "straight line", pos="below", gap=3)
    c.text((k.D / 2, 0.5 * TRUE.max()), "low arc", pos="above", gap=3)
    c.text((k.D / 2, 2 * TRUE.max()), "high arc", pos="above", gap=3)
    ph.dimension(c, (0.0, -0.75), (k.D, -0.75), r"4.0\,\mathrm{m}", offset=0.0)
