"""M3, Chapter 1, fig:cns-predict. The Predict box: a bead at rest at the top of a smooth upright hoop, with a tiny
push along the wire and its weight mg. Question marks at the side and at the bottom ask for the push of the wire."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("An upright wire hoop on a short post. A bead sits at the top, with a small arrow along the wire to the "
       "right marked tiny push, and an arrow down marked m g. Question marks stand at the right side of the hoop "
       "and at the bottom.")


@figure("m3-01-predict", size=(0.7 * FULL, 2.4), alt=ALT)
def predict(c):
    c.view(-1.85, 1.85, -1.5, 1.4)
    k.hoop(c, 1.0, ground=-1.35)
    top = k.on_hoop(math.pi)
    c.arrow(top + np.array([0.12, 0.13]), top + np.array([0.5, 0.08]), color="ink", width=style.VECTOR)
    c.text(top + np.array([0.5, 0.08]), "tiny push", pos="right", gap=2)
    ph.force(c, top, (0, -0.5), "mg", pos="left")
    k.bead(c, top)
    c.point((0, 0), r=1.4, color="muted")
    for th, pos in ((math.pi / 2, "right"), (0.0, "above")):
        c.label(k.on_hoop(th), "?", pos=pos, size="large", color="accent", gap=4)
