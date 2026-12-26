"""M3, Chapter 2, fig:lag-ruler. A uniform ruler of length l on a nail through one end, at the angle theta from the
downward vertical, with its centre of mass at l/2 from the nail and its weight m g there (the colour of a weight in
M1, ph.FORCES, so the figure draws nothing in the accent)."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TH = math.radians(30)
ALT = ("A nail under a ceiling, with a dashed vertical line down from it. A ruler hangs from the nail at the angle "
       "theta from the vertical. The length l is marked along it. A centre-of-mass sign halfway along carries an "
       "arrow m g straight down.")


@figure("m3-02-ruler", size=(0.45 * FULL, 2.4), alt=ALT)
def ruler(c):
    c.view(-0.45, 1.05, -1.25, 0.25)
    ph.ceiling(c, -0.3, 0.3, 0.15)
    c.segment((0, 0.15), (0, 0.0), color="ink", width=ph.PART)
    o = np.array([0.0, 0.0])
    e = o + np.array([math.sin(TH), -math.cos(TH)])
    c.segment(o, (0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    k.ruler(c, o, e)
    k.pin(c, o)
    c.angle(o, (0, -1), e, r"\theta", r=24)
    ph.dimension(c, o, e, "l", offset=0.13)    # on the outer side, clear of the vertical and mg
    m = (o + e) / 2
    ph.cm_mark(c, m, r=0.045)
    ph.force(c, m, (0, -0.45), "mg", pos="left", kind="weight")
