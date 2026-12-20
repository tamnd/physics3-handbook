"""M2, Chapter 10, fig:dsp-predict. A group of waves on deep water at one time, with one crest marked. The reader
predicts whether the crest moves with the group, faster or slower. Drawn from y = exp(-(x/w)^2) cos(k x), with
w = 2.2 and 0.9 units between crests; the shape only, no scale."""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

ALT = ("A group of waves on the surface of deep water, high in the middle and flat at both ends. A dot marks one "
       "crest near the middle. An arrow above the group points to the right.")

W, LAM = 2.2, 0.9


def y(x):
    return 0.55 * np.exp(-(x / W) ** 2) * np.cos(2 * np.pi * x / LAM)


@figure("m2-10-predict", size=(WIDE, 1.45), alt=ALT)
def predict(c):
    xs = np.linspace(-5.5, 5.5, 900)
    pts = [(x, y(x)) for x in xs]
    c.region([(-5.5, -0.9), *pts, (5.5, -0.9)], color="accent", k=0.88)
    c.path(pts, color="accent", width=style.CURVE)
    xc = LAM
    c.point((xc, y(xc)), r=2.4, color="ink")
    c.label((xc, y(xc)), "crest", pos="above right", math=False, gap=3)
    c.arrow((-1.6, 1.05), (1.6, 1.05), color="ink")
    c.text((0, 1.05), "group", pos="above", gap=3)
