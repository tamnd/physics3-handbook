"""M2, Chapter 5, fig:chn-aliasing. cos(pi x/(2a)) (wavelength 4a, ka = pi/2, solid) and cos(3 pi x/(2a))
(wavelength 4a/3, ka = 3 pi/2, dashed) take the same values 1, 0, -1, 0, ... at the blocks x = ja."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

ALT = ("Two cosine curves over nine blocks at x equals 0 to 8 a. The solid one has the wavelength 4 a, the dashed "
       "one three times shorter, 4 a over 3. Both pass through the same dots: 1, 0, minus 1, 0, 1 and so on, one "
       "at each block.")

XMAX = 8


@figure("m2-05-aliasing", size=(FULL, 1.9), alt=ALT)
def aliasing(c):
    c.view(-0.4, XMAX + 1.6, -1.45, 1.35)
    c.path([(-0.2, 0), (XMAX + 0.3, 0)], color="muted", width=style.CONSTR, dash="dotted")
    xs = np.linspace(0, XMAX, 1201)
    c.curve(list(zip(xs, np.cos(math.pi * xs / 2))), color="series1", width=style.VECTOR)
    c.curve(list(zip(xs, np.cos(3 * math.pi * xs / 2))), color="series2", width=style.VECTOR, dash="dashed")
    for j in range(XMAX + 1):
        c.point((j, math.cos(math.pi * j / 2)), r=2.6)
        c.label((j, -1.1), str(j), pos="below")
    c.label((XMAX + 0.45, -1.1), "x/a", pos="below right")
    c.label((XMAX + 0.4, 0.55), r"\lambda = 4a", pos="right", color="series1")
    c.label((XMAX + 0.4, -0.35), r"\lambda = 4a/3", pos="right", color="series2")
