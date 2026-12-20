"""M2, Chapter 4, fig:cpl-exr-config (exr:cpl-config-read). Three paths of two equal coupled blocks in the plane of
x1 and x2, in cm, each over a long time. (a) Mode 1 alone, q1 = x1 + x2 with the amplitude 4 cm: a segment of the
diagonal x2 = x1 from (-2, -2) to (2, 2). (b) Mode 2 alone, q2 = x1 - x2 with the amplitude 3 cm: a segment of
x2 = -x1 from (-1.5, 1.5) to (1.5, -1.5). (c) Both modes, q1 = 3 cm cos(omega1 t) and q2 = 1 cm cos(omega2 t + 1),
with omega2/omega1 = sqrt(1.4) for the coupling ratio 0.20: the path fills the rectangle |x1 + x2| <= 3 cm,
|x1 - x2| <= 1 cm, with its corners at (2, 1), (1, 2), (-2, -1) and (-1, -2)."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three square plots of x 2 against x 1, in centimetres from minus 2.5 to 2.5, each with a grid at every "
       "centimetre and the two diagonals dashed. Plot a: a straight segment on the rising diagonal from minus 2, "
       "minus 2 to 2, 2. Plot b: a straight segment on the falling diagonal from minus 1.5, 1.5 to 1.5, minus 1.5. "
       "Plot c: a dense path that fills a long narrow rectangle along the rising diagonal, with its corners at 2, 1 "
       "and 1, 2 and at minus 2, minus 1 and minus 1, minus 2.")


def panel(c, x0, title, path, lw=0.9):
    f = ph.Frame(c, (-2.5, 2.5), (-2.5, 2.5), box=(x0, 0.5, x0 + 2.2, 2.7))
    f.axes("x_1", "x_2", "cm", "cm", xticks=[-2, -1, 0, 1, 2], yticks=[-2, -1, 0, 1, 2], xat=-2.5, yat=-2.5,
           xticklabels=["-2", "", "0", "", "2"], yticklabels=["-2", "", "0", "", "2"])
    c.path([f(-2.5, -2.5), f(2.5, 2.5)], color="muted", width=0.5, dash="dashed")
    c.path([f(-2.5, 2.5), f(2.5, -2.5)], color="muted", width=0.5, dash="dashed")
    c.path(f.pts(*path), color="ink", width=lw)
    c.text((x0 - 0.35, 3.25), title, pos="right")


@figure("m2-04-exr-config", size=(FULL, 1.85), alt=ALT)
def exr_config(c):
    c.view(0, 10.6, 0, 3.7)
    panel(c, 0.45, "(a)", ([-2, 2], [-2, 2]), lw=1.2)
    panel(c, 3.95, "(b)", ([-1.5, 1.5], [1.5, -1.5]), lw=1.2)
    t = np.linspace(0, 60, 3000)
    q1, q2 = 3.0 * np.cos(t), 1.0 * np.cos(math.sqrt(1.4) * t + 1.0)
    panel(c, 7.45, "(c)", ((q1 + q2) / 2, (q1 - q2) / 2), lw=0.4)
