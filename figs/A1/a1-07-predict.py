"""A1, Chapter 7, fig:str-predict. Three ways to light a sun, as cartoons for the "Predict" of the chapter: a ball of
coal that burns (with flames on its rim), a ball of gas that shrinks (a dashed outer circle, arrows inwards to the
smaller ball), and four small nuclei inside a ball that join into one. No numbers: the reader guesses the times.
"""

import math

import numpy as np

from phb.figlib import figure, style

R = 0.85                       # the radius of each sun
XS = (1.3, 4.5, 7.7)           # the centres
Y = 1.6

ALT = ("Three cartoon suns side by side. The left one is a ball of coal with small flames on its rim, labelled "
       "burning coal. The middle one is a ball of gas inside a larger dashed circle, with arrows pointing inwards, "
       "labelled shrinking gas. The right one holds four small dots with arrows that meet at one larger dot, "
       "labelled joining nuclei.")


def flame(c, p, u, h=0.32, w=0.13):
    """A small flame at p on the rim, pointing along the unit vector u."""
    n = np.array([-u[1], u[0]])
    pts = [p + w * n, p + 0.45 * h * u + 0.6 * w * n, p + h * u, p + 0.45 * h * u - 0.6 * w * n, p - w * n]
    c.path(pts, color="accent", width=style.VECTOR, closed=True, fill="accent!35", smooth=True)


@figure("a1-07-predict", size=(4.25, 1.75), alt=ALT)
def predict(c):
    # the burning ball of coal
    p = np.array([XS[0], Y])
    c.circle(p, R, color="ink", width=style.VECTOR, fill="ink!55")
    for a in range(20, 360, 40):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        flame(c, p + R * u, u)
    c.text((XS[0], 0.15), "burning coal", pos="center")
    # the shrinking ball of gas
    p = np.array([XS[1], Y])
    c.circle(p, R * 1.3, color="muted", width=style.CTRL, dash="dashed")
    c.circle(p, R * 0.85, color="accent", width=style.VECTOR, fill="accent!25")
    for a in range(0, 360, 45):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.arrow(p + 1.3 * R * u, p + 0.9 * R * u, color="ink", width=style.VECTOR)
    c.text((XS[1], 0.15), "shrinking gas", pos="center")
    # four nuclei that join into one
    p = np.array([XS[2], Y])
    c.circle(p, R, color="accent", width=style.VECTOR, fill="accent!25")
    for a in (45, 135, 225, 315):
        u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
        c.point(p + 0.62 * R * u, color="ink", r=2.6)
        c.arrow(p + 0.52 * R * u, p + 0.2 * R * u, color="ink", width=style.CTRL)
    c.point(p, color="accent", r=4.0)
    c.text((XS[2], 0.15), "joining nuclei", pos="center")
