"""M2, Chapter 8, fig:stw-exr-pluck-shape (exr:stw-two-corners). The shape at the release: straight from 0 to h at
L/3, flat to 2L/3, straight down to 0 at L."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _m2_08 import ends, rest

ALT = ("A string held at both ends, pushed aside by a flat bar. It rises in a straight line from the left end to the "
       "height h at one third of the length, runs flat to two thirds, and falls in a straight line to the right "
       "end.")


@figure("m2-08-exr-pluck-shape", size=(WIDE, 1.7), alt=ALT)
def exr_pluck_shape(c):
    fr = ph.Frame(c, (0, 1), (-0.25, 1.2), box=(0, 0, 5, 1.8))
    rest(c, fr)
    ends(c, fr, -0.25, 1.2)
    pts = [(0, 0), (1 / 3, 1), (2 / 3, 1), (1, 0)]
    fr.curve(([p[0] for p in pts], [p[1] for p in pts]), color="ink", width=style.CURVE)
    for x in (1 / 3, 2 / 3):
        c.path([fr(x, 0), fr(x, 1)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.label(fr(1 / 3, 0), "L/3", pos="below")
    c.label(fr(2 / 3, 0), "2L/3", pos="below")
    c.label(fr(1, 0), "L", pos="below right")
    ph.dimension(c, fr(0.5, 0), fr(0.5, 1), label="h")
