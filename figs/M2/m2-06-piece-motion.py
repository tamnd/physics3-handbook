"""M2, Chapter 6, fig:weq-piece-motion. In a harmonic wave each piece moves up and down; the shape moves on.

(a) y = A cos(omega t - k x) at t = 0 (ink) and at t = T/8 (grey), with dots on twelve pieces and arrows for their
velocities dy/dt = -A omega sin(omega t - k x) at t = 0: the speed is largest where the string crosses the middle and
zero at the crests. Each dot moves straight up or down; none moves along x. (b) The histories of the pieces at x = 0,
lambda/4 and lambda/2: one cosine, delayed by k x / omega, a quarter period for each quarter wavelength.
"""

import math

import numpy as np

from _m2_06 import S1, S2, S3

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A cosine wave over one and a half wavelengths, dark, with the same wave a little later in grey, moved "
       "to the right. Twelve dots sit on the dark wave. Vertical arrows at the dots show their velocities: long "
       "arrows where the wave crosses the middle line, short arrows near the crests and the troughs. Arrows "
       "point up just ahead of a crest and down just behind it. (b) Three cosines against time for three points "
       "a quarter wavelength apart. Each is the one before it moved a quarter period later.")

TWO_PI = 2 * math.pi


@figure("m2-06-piece-motion", size=(FULL, 2.1), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def piece_motion(a, b):
    f = ph.Frame(a, (0, 1.5), (-1.4, 1.4), box=(0, 0, 3.8, 1.9))
    f.axes("x", "y", xticks=(), yticks=(), grid=False, over=0.25, xat=0)
    f.curve(lambda x: math.cos(TWO_PI * (0.125 - x)), 0, 1.5, color="muted", width=1.2)
    f.curve(lambda x: math.cos(TWO_PI * x), 0, 1.5, color="ink", width=1.5)
    for x in np.arange(1 / 16, 1.5, 1 / 8):
        y = math.cos(TWO_PI * x)
        vy = math.sin(TWO_PI * x)          # -sin(-kx) at t = 0, in units of A omega
        if abs(vy) > 0.05:
            a.arrow(f(x, y), f(x, y + 0.55 * vy), color="ink", width=style.VECTOR)
        a.point(f(x, y), r=2.0, color="ink")
    a.caption = "the velocities of the pieces"

    g = ph.Frame(b, (0, 1.5), (-1.15, 1.05), box=(0, 0, 2.9, 1.9))
    g.axes("t", "y", xticks=(0, 0.25, 0.5, 1.0), xticklabels=("0", "T/4", "T/2", "T"), yticks=(), grid=False,
           over=0.25)
    for d, col, name in ((0.0, S1, "x = 0"), (0.25, S2, "\\lambda/4"), (0.5, S3, "\\lambda/2")):
        g.curve(lambda t, d=d: 0.9 * math.cos(TWO_PI * (t - d)), 0, 1.5, color=col)
        b.label(g(1.5, 0.9 * math.cos(TWO_PI * (1.5 - d))), name, pos="right", color=col, gap=3)
    b.caption = "three pieces"
