"""A1, Chapter 5, fig:spc-exr-newton-band (exr:spc-newton-band). The band of colours that Newton saw on the wall in
1666 (newton1672), to scale in inches: 13 1/4 in long and 2 5/8 in wide, violet on the left and red on the right
(the plan's rule for strips; on Newton's wall the band stood upright). Two dashed circles, each as wide as the band,
show the round image that one colour alone would make at each end: the band is a row of such images, one for each
colour, shifted along the length.

The program checks the numbers of the exercise: the breadth less the hole, over 22 feet, is 31 minutes of arc, and the
length less the breadth, over 22 feet, is 2.31 degrees.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style

import _a1_05 as s

L, W = 13.25, 2.625                         # in, the length and the breadth of the band
HOLE, DIST = 0.25, 22 * 12                  # in, the hole and the distance from the prism to the wall
assert round(math.degrees((W - HOLE) / DIST) * 60) == 31
assert round(math.degrees((L - W) / DIST), 2) == 2.31

ALT = ("A long horizontal band of colour, to scale, running from violet on the left through blue, green and yellow "
       "to red on the right. A dimension line below gives its length, 13 and a quarter inches, and one at the right "
       "end gives its breadth, 2 and five eighths inches. Two dashed circles as wide as the band sit inside its two "
       "ends, the left one labelled violet alone and the right one red alone.")


@figure("a1-05-exr-newton-band", size=(FULL, 1.75), aspect="equal", alt=ALT)
def newton_band(c):
    r = W / 2
    n = 120
    xs = np.linspace(0.0, L, n + 1)
    for a, b in zip(xs, xs[1:]):
        nm = 410 + (690 - 410) * ((a + b) / 2 - r) / (L - W)       # the colour of the image centred here
        nm = min(690.0, max(410.0, nm))
        b2 = min(L, b + 0.35 * (b - a))
        c.path([(a, 0), (b2, 0), (b2, W), (a, W)], color=None, closed=True, fill=s.spectrum_colour(nm), layer=1)
    c.path([(0, 0), (L, 0), (L, W), (0, W)], color="ink", width=style.AXIS, closed=True)
    for x in (r, L - r):
        c.circle((x, r), r, color="ink", width=style.CTRL, dash="dashed")
    c.text((r, W), "violet alone", pos="above", gap=3)
    c.text((L - r, W), "red alone", pos="above", gap=3)
    y = -0.7
    c.arrow((0, y), (L, y), both=True, width=style.CTRL)
    for x in (0, L):
        c.segment((x, -0.1), (x, y - 0.2), color="muted", width=style.CONSTR)
    c.label((L / 2, y), r"13\frac{1}{4}\ \mathrm{in}", pos="below", gap=2)
    x = L + 0.7
    c.arrow((x, 0), (x, W), both=True, width=style.CTRL)
    for yy in (0, W):
        c.segment((L + 0.1, yy), (x + 0.2, yy), color="muted", width=style.CONSTR)
    c.label((x, r), r"2\frac{5}{8}\ \mathrm{in}", pos="right", gap=3)
