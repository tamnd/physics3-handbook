"""M2, Chapter 8, fig:stw-predict. The same string plucked at the middle (d = L/2) and close to the bridge
(d = L/10), drawn at the moment of release with the pick."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import pluck, ends, rest

ALT = ("Two drawings of the same string held at both ends. Left: it is pulled aside at the middle into a "
       "symmetric triangle. Right: it is pulled aside close to one end, at one tenth of the length, into a "
       "triangle with a steep short side and a long gentle side. A small arrow marks the pick in each.")


@figure("m2-08-predict", size=(FULL, 1.5), panels=2, alt=ALT)
def predict(a, b):
    xs = np.linspace(0, 1, 201)
    for c, d, cap in ((a, 0.5, "plucked at the middle"), (b, 0.1, "plucked at one tenth of the length")):
        fr = ph.Frame(c, (0, 1), (-0.3, 1.0), box=(0, 0, 4, 1.4))
        rest(c, fr)
        ends(c, fr, -0.3, 1.0)
        fr.curve((xs, pluck(xs, d)), color="ink", width=style.CURVE)
        c.arrow(fr(d, 1.0) + (0, 0.35), fr(d, 1.0) + (0, 0.05), color="accent", width=style.VECTOR)
        c.caption = cap
