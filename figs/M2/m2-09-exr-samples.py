"""M2, Chapter 9, fig:fou-exr-samples. The samples of exr:fou-samples: 21 samples at 20 per second over 1 s of the
signal cos(2 pi 23 t) (dots), and the slowest sine through them, cos(2 pi 3 t) (dashed)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Twenty-one dots, one every 0.05 seconds from 0 to 1 second, at heights between minus 1 and 1. A dashed smooth "
       "wave that makes three full cycles in the second passes through all the dots.")


@figure("m2-09-exr-samples", size=(FULL, 2.0), alt=ALT)
def exr_samples(c):
    fr = ph.Frame(c, (0, 1.0), (-1.2, 1.2), box=(0, 0, 8.0, 2.4))
    fr.axes("t", "x", "s", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[-1, 0, 1], grid=True)
    fr.curve(lambda t: np.cos(2 * math.pi * 3 * t), 0, 1, color="ink", width=style.CONSTR, dash="dashed", n=400)
    t = np.arange(21) / 20
    assert np.max(np.abs(np.cos(2 * math.pi * 23 * t) - np.cos(2 * math.pi * 3 * t))) < 1e-12
    for tt in t:
        fr.point(tt, math.cos(2 * math.pi * 23 * tt), color="accent", r=1.8)
