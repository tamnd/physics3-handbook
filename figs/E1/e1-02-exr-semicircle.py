"""E1, Chapter 2, fig:efl-exr-semicircle (exr:efl-semicircle). A thin rod bent into a half circle of radius R,
with the charge Q spread evenly along it, and its centre O."""

import math

import numpy as np

from phb.figlib import HALF, figure

ALT = ("A thin rod bent into the upper half of a circle of radius R, with its centre O marked on the line between "
       "the two ends of the rod. The rod carries the charge Q.")


@figure("e1-02-exr-semicircle", size=(HALF, 1.6), alt=ALT)
def semi(c):
    c.view(-1.5, 1.5, -0.45, 1.3)
    t = np.linspace(0, math.pi, 100)
    c.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="accent", width=2.4)
    c.segment((-1.0, 0), (1.0, 0), color="muted", width=0.4, dash="dashed")
    c.point((0, 0), label="O", pos="below")
    c.segment((0, 0), (math.cos(1.0), math.sin(1.0)), color="ink", width=0.5)
    c.label((0.5 * math.cos(1.0), 0.5 * math.sin(1.0)), "R", pos="above left", gap=2)
    c.label((math.cos(2.3), math.sin(2.3)), "Q", pos="above left", gap=4)
