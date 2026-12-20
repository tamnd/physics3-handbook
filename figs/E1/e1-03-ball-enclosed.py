"""E1, Chapter 3, fig:gau-ball-enclosed. (a) A Gaussian sphere of radius r inside a uniform ball of radius R
(cross-section): it encloses only the charge of the inner ball. (b) Against r/R: the enclosed charge q_enc/Q =
(r/R)^3 grows faster than the area of the sphere, (r/R)^2 in units of 4 pi R^2, and their ratio, E in units of
kQ/R^2, is r/R (assert)."""

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style, tint

R0 = 0.62
XS = np.linspace(0, 1, 101)
assert np.allclose(XS**3 / np.where(XS > 0, XS**2, 1), np.where(XS > 0, XS, 0))

ALT = ("(a) A disc in light colour, the cross-section of a uniform ball of radius R, with a dashed circle of radius r "
       "inside it; the region inside the dashed circle is darker. (b) A graph against r over R from 0 to 1: the "
       "enclosed charge rises as the cube, the area as the square, and the field, their ratio, as a straight line.")


@figure("e1-03-ball-enclosed", size=(FULL, 2.3), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def enclosed(a, b):
    a.circle((0, 0), 1.0, color="accent", width=style.VECTOR, fill=tint("accent", 0.85))
    a.circle((0, 0), R0, color="accent", width=style.VECTOR, dash="dashed", fill=tint("accent", 0.6))
    a.path([(0, 0), (-1.0, 0)], color="ink", width=style.CTRL)
    a.label((-0.75, 0), "R", pos="below")
    a.path([(0, 0), (R0 * 0.6, R0 * 0.8)], color="accent", width=style.CTRL)
    a.label((R0 * 0.3, R0 * 0.4), "r", pos="right", color="accent")
    a.label((0.05, -0.32), r"q_\text{enc}", pos="center")
    a.caption = "a sphere inside the ball"

    f = Frame(b, (0, 1.0), (0, 1.0), (0, 0, 3.4, 2.4))
    f.axes(r"r/R", "", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 0.25, 0.5, 0.75, 1))
    f.curve(XS, XS**3, color="ink", width=style.VECTOR)
    f.curve(XS, XS**2, color="ink", width=style.VECTOR, dash="dashed")
    f.curve(XS, XS, color="accent")
    for y, dash, lab in ((0.92, "dashed", r"A/(4\pi R^2)"), (0.8, "solid", r"q_\text{enc}/Q")):  # a legend
        b.path([f(0.04, y), f(0.16, y)], color="ink", width=style.VECTOR, dash=dash)
        b.label(f(0.16, y), lab, pos="right", halo=True)
    b.label(f(0.4, 0.4), r"E/(kQ/R^2)", pos="above left", color="accent")
    b.caption = "charge, area and field"
