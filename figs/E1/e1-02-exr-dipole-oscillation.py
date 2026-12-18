"""E1, Chapter 2, fig:efl-exr-dipole-oscillation. A dumbbell of two small balls of mass m and charge +q and -q on a
light rod of length d, free to turn about its middle, at a small angle theta to a uniform field E. Turned a little
from the line of E and let go, it swings back and forth about that line."""

import math

import numpy as np

from _e1_02 import charge

from phb.figlib import HALF, figure

ALT = ("A uniform field E points to the right, shown by faint horizontal lines. A dumbbell with a ball +q on the right "
       "and a ball -q on the left turns about a pivot at its middle. It makes a small angle theta with the field. A "
       "curved double arrow near the +q ball shows that it swings back and forth.")

TH = math.radians(22)


@figure("e1-02-exr-dipole-oscillation", size=(HALF, 1.7), alt=ALT)
def osc(c):
    c.view(-1.75, 1.75, -1.25, 1.35)
    for yv in np.linspace(-1.1, 1.1, 5):
        c.path([(-1.7, yv), (1.7, yv)], color="light", width=0.6)
        c.arrow((1.35, yv), (1.55, yv), color="muted", width=0.6)
    c.label((1.5, 1.1), r"\mathbf{E}", pos="above left", gap=2, color="mutedtext")
    u = np.array([math.cos(TH), math.sin(TH)])
    h = 1.0
    c.segment(-h * u, h * u, color="ink", width=1.0)
    c.helper((0, 0), (1.2, 0))
    c.angle((0, 0), (1.2, 0), u, label=r"\theta", r=22)
    c.point((0, 0), r=1.8)
    charge(c, h * u, 1, r=0.13, label="+q", pos="above left")
    charge(c, -h * u, -1, r=0.13, label="-q", pos="below right")
    c.arc((0, 0), 1.25, 8, 36, color="accent", width=0.8, arrow="<->")
