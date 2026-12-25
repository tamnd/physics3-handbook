"""M3, Chapter 1, fig:cns-exr-toggle. A toggle press (exr:cns-toggle): two bars of length l, the top one on a fixed
pin, joined at the knee; the lower one pushes a piston down a vertical guide onto the work. A horizontal force P on
the knee pushes it toward the line of the bars, and the piston presses on the work with R. Drawn at BETA = 25
degrees, larger than in the exercise, to be seen."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L, BETA = 1.0, math.radians(25)
TOP = np.array([0.0, 2.0])
KNEE = TOP + L * np.array([math.sin(BETA), -math.cos(BETA)])
PIST = TOP + np.array([0.0, -2 * L * math.cos(BETA)])

ALT = ("A fixed pin under a ceiling. A bar of length l goes down and to the right from it to a knee, and a second "
       "bar of length l goes down and to the left from the knee to a piston in a vertical guide. A dashed "
       "vertical line from the pin and the upper bar make the angle beta. An arrow P at the knee points left. The "
       "piston rests on a block, the work, on a base, and an arrow R at the bottom of the piston points down.")


@figure("m3-01-exr-toggle", size=(0.45 * FULL, 2.6), alt=ALT)
def toggle(c):
    c.view(-0.8, 1.25, -0.55, 2.3)
    ph.ceiling(c, -0.4, 0.4, 2.15)
    c.segment((0, 2.15), TOP, color="ink", width=ph.PART)
    c.segment(TOP, (0, 0.95), color="muted", width=style.CTRL, dash="dashed")
    c.segment(TOP, KNEE, color="ink", width=2.2)
    c.segment(KNEE, PIST, color="ink", width=2.2)
    for p in (TOP, KNEE, PIST):
        c.point(p, color="ink", r=2.0, hollow=True)
    c.angle(TOP, (0, 0), KNEE, r"\beta", r=22)
    c.label((TOP + KNEE) / 2, "l", pos="right", gap=4)
    c.label((KNEE + PIST) / 2, "l", pos="right", gap=4)
    # the guide and the piston
    c.segment((-0.16, PIST[1] + 0.45), (-0.16, PIST[1] - 0.2), color="ink", width=ph.PART)
    c.segment((0.16, PIST[1] + 0.45), (0.16, PIST[1] - 0.2), color="ink", width=ph.PART)
    ph.block(c, (0.0, PIST[1] - 0.08), 0.28, 0.24)
    ph.block(c, (0.0, PIST[1] - 0.38), 0.6, 0.18, label=None)
    c.text((0.3, PIST[1] - 0.38), "work", pos="right", gap=3)
    ph.ground(c, -0.6, 0.6, PIST[1] - 0.47)
    ph.force(c, KNEE + np.array([0.6, 0.0]), (-0.55, 0.0), "P", pos="above")
    c.arrow((-0.45, PIST[1] + 0.1), (-0.45, PIST[1] - 0.25), color="accent", width=style.VECTOR, label="R",
            pos="left")
