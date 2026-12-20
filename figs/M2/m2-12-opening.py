"""M2, Chapter 12, fig:itf-opening. (a) Two stones drop into a pond at the same time, two wavelengths apart. The
crests of the two sets of ripples at one instant are circles (lambda = 1), drawn as thin lines. The dashed accent
curves are the places where a crest of one set always meets a trough of the other: r2 - r1 = +-lambda/2 and
+-3 lambda/2, hyperbolas with the stones as foci. A grey dashed line crosses the pond 4 wavelengths from the stones.
(b) The amplitude of the water along that line, 2|cos(pi Delta/lambda)| in units of the amplitude of one set (the two
sets taken equal there). It falls to zero where the line meets a dashed curve."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12a import S1, S2, Y_LINE, amplitude, hyperbola, path_diff

ALT = ("Two panels. Left: a top view of a pond with two stones a short distance apart. Rings of crests spread "
       "from each stone and cross each other. Four dashed curves start between the stones and open outward; on "
       "them a crest of one set meets a trough of the other. A grey dashed line crosses the pond above the stones. "
       "Right: the amplitude of the water along that line, a curve that rises to twice the amplitude of one set "
       "of ripples and falls to zero four times, at the places where the line meets the dashed curves.")

X0, X1, Y0, Y1 = -4.6, 4.6, -1.0, 5.2


@figure("m2-12-opening", size=(FULL, 2.9), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def opening(a, b):
    a.view(X0, X1, Y0, Y1)
    a.rounded_rect(X0, Y0, X1, Y1, 0.0, color="muted", width=style.CTRL)
    for s in (S1, S2):
        for n in range(8):
            a.circle(s, 0.25 + n, color="ink", width=style.CTRL)
    for d in (-1.5, -0.5, 0.5, 1.5):
        a.curve(hyperbola(d, Y0, Y1), color="accent", width=style.CURVE, dash="dashed")
    a.path([(X0, Y_LINE), (X1, Y_LINE)], color="muted", width=style.VECTOR, dash="dashed")
    a.point(S1, color="accent", r=2.4)
    a.point(S2, color="accent", r=2.4)
    a.caption = "the crests at one instant"
    f = ph.Frame(b, (X0, X1), (0, 2.3), box=(0, 0, 4.6, 2.9))
    f.axes("x/\\lambda", "\\text{amplitude}", xticks=[-4, -2, 0, 2, 4], yticks=[0, 1, 2], grid=False)
    f.curve(lambda x: amplitude(x), X0, X1, n=800)
    b.path([f(X0, 1), f(X1, 1)], color="muted", width=style.CTRL, dash="dashed")
    b.text(f(X1, 1.0), "one stone", pos="right", color="mutedtext")
    b.caption = "along the dashed line"
