"""A1, Chapter 5, fig:spc-lab-mercury. A SIMULATED row of the photo of a fluorescent tube through the DVD
spectroscope of lab:spc-dvd-spectroscope, not a measurement: the brightness against the pixel x, and above it the
row as a strip of colour, pale where the photo is dark.

The model is that of _a1_05: the five mercury lines of the NIST ASD (data/Q1/nist-hg-lines) at their model pixels,
each LAB_FWHM = 4 px wide, on the phosphor of three colours of fig:cri-lab-lamp of Q1. The labels give the simulated
readings HG_READ of the sample record. The program checks the pixels that the alt text and the caption name.
"""

import numpy as np

import _a1_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X0, X1 = 1400, 2800
XS = np.arange(X0, X1 + 0.1, 1.0)
Y = k.tube(XS)
TOP = float(Y.max())
assert k.HG_READ == (1512, 1643, 2091, 2220, 2228)
assert [round(k.lab_pixel(w)) for w in k.LAB_HG] == [1513, 1643, 2093, 2218, 2227]
assert [round(k.lab_pixel(w)) for w, _, _ in k.LAB_PHOS] == [1702, 1853, 2082, 2259, 2361]
assert round(k.lab_lambda(X0)) == 378 and round(k.lab_lambda(X1)) == 714

ALT = ("A simulated row of a photo, not a measurement: brightness against the pixel x from 1400 to 2800. Five narrow "
       "peaks are marked with their wavelengths in nanometres and their pixels: 404.7 at 1512, 435.8 at 1643, 546.1 "
       "at 2091, the highest, and the close pair 577.0 and 579.1 at 2220 and 2228. Lower unmarked peaks of the "
       "phosphor stand near 1853, 2082 (beside the green line) and 2259, and a tall one near 2361, with a low broad band "
       "near 1700. Above "
       "the plot a strip shows the same row in colour, from violet on the left to red on the right, bright at the "
       "peaks and pale between them.")


@figure("a1-05-lab-mercury", size=(FULL, 2.6), aspect="auto", alt=ALT)
def mercury(c):
    g = ph.Frame(c, (X0, X1), (0, 1.0), box=(0, 0, 10.0, 2.6))
    g.axes("x", "", "px", "", xticks=[1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800], yticks=[], grid=False)
    c.text(g(X0, 1.0) + (0, 0.25), "brightness", pos="right", gap=4)
    g.curve((XS, Y / TOP * 0.82), color="ink", width=style.CTRL)
    # the strip of the photo
    y0, y1 = 3.0, 3.45
    for x in range(X0, X1, 4):
        v = float(k.tube(np.array([x + 2.0]))[0]) / TOP
        col = k.lab_dim(k.lab_colour(k.lab_lambda(x + 2.0)), v ** 0.6)
        c.polygon([g(x, 0) + (0, y0), g(x + 4, 0) + (0, y0), g(x + 4, 0) + (0, y1), g(x, 0) + (0, y1)], fill=col,
                  color=None)
    c.polygon([g(X0, 0) + (0, y0), g(X1, 0) + (0, y0), g(X1, 0) + (0, y1), g(X0, 0) + (0, y1)], color="ink",
              width=style.AXIS)
    c.text(g(X0, 0) + (0, (y0 + y1) / 2), "photo", pos="left", gap=3)
    tags = (("404.7", "above"), ("435.8", "above"), ("546.1", "above"))
    for (t, pos), x in zip(tags, k.HG_READ):
        top = float(k.tube(np.array([float(x)]))[0]) / TOP * 0.82
        if pos == "left":
            c.label(g(x, top), t, pos="above left", size="footnotesize", color="accent", gap=1)
            c.label(g(x, top), str(x), pos="left", size="footnotesize", color="accent", gap=4)
        else:
            c.label(g(x, top), t, pos="above", size="footnotesize", color="accent", gap=10)
            c.label(g(x, top), str(x), pos="above", size="footnotesize", color="accent")
    xd = (k.HG_READ[3] + k.HG_READ[4]) / 2
    top = float(k.tube(np.array([float(k.HG_READ[4])]))[0]) / TOP * 0.82
    c.label(g(xd, top), r"577.0,\ 579.1", pos="above", size="footnotesize", color="accent", gap=10)
    c.label(g(xd, top), r"2220,\ 2228", pos="above", size="footnotesize", color="accent")
    c.text(g(2361, 0.8 * 0.82), "phosphor", pos="right", color="muted")
