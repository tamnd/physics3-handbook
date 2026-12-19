"""E1, Chapter 8, fig:bsv-exr-coax. A coaxial cable in cross-section: an inner wire of radius a with its current out
of the page (dots) and a thin outer tube of radius b with the same current into the page (crosses)."""

import math

import numpy as np
from _e1_08 import wire_in

from phb.figlib import WIDE, figure, style

ALT = ("A cross-section of a coaxial cable: a small disc at the centre, of radius a, filled with dots for a current "
       "out of the page, and a thin ring of radius b with crosses on it for a current into the page. The space "
       "between them is empty.")


@figure("e1-08-exr-coax", size=(WIDE * 0.55, 2.0), alt=ALT)
def coax(c):
    t = np.linspace(0, 2 * math.pi, 145)
    c.region(np.stack([0.5 * np.cos(t), 0.5 * np.sin(t)], 1), "muted", k=0.8, edge="ink")
    for x, y in ((0, 0), (0.25, 0.12), (-0.25, 0.12), (0.12, -0.25), (-0.12, -0.25), (0, 0.32)):
        c.point((x, y), color="ink", r=1.0)
    c.circle((0, 0), 1.6, color="ink", width=1.4)
    for k in range(12):
        g = 2 * math.pi * k / 12 + 0.26
        wire_in(c, (1.6 * math.cos(g), 1.6 * math.sin(g)), r=0.09)
    c.segment((0, 0), (0.5 * math.cos(-0.5), 0.5 * math.sin(-0.5)), color="ink", width=style.CTRL)
    c.label((0.5 * math.cos(-0.5), 0.5 * math.sin(-0.5)), "a", pos="right", gap=3)
    c.segment((0, 0), (1.6 * math.cos(2.3), 1.6 * math.sin(2.3)), color="ink", width=style.CTRL)
    c.label((0.9 * math.cos(2.3), 0.9 * math.sin(2.3)), "b", pos="above right", gap=2)
    c.label((0, 0.5), "I", pos="above", gap=2)
