"""B1, Chapter 9, fig:mus-pulse, Section 2 (a wave on a string). A hump y = A exp(-(x - x0)^2 / w^2) moving to the
right at v on a string with the tension F_T. A short piece at the front foot of the hump, where the string curves
up (y'' > 0, beyond the bend at x0 + w / sqrt 2), is pulled along the string at each end by F_T; the two pulls do not
cancel, and their sum points up, so the piece rises as the hump arrives. The hump is drawn far steeper than on a
real string, and the two pulls are drawn from the ends of the piece."""

import math

from phb.figlib import figure

ALT = ("A string runs from left to right with a smooth hump in the middle, and an arrow above the hump points to the "
       "right, labelled v. A short piece of the string at the right foot of the hump is drawn thicker. From its two "
       "ends two arrows point away along the string, each labelled F_T: the left one up and to the left along the "
       "slope of the hump, the right one almost flat to the right. A third arrow from the middle of the piece points "
       "up and is labelled net.")

A, W, X0 = 0.9, 0.85, 2.6


def y(x):
    return A * math.exp(-((x - X0) / W) ** 2)


def dy(x):
    return -2 * (x - X0) / W ** 2 * y(x)


def d2y(x):
    return (4 * (x - X0) ** 2 / W ** 4 - 2 / W ** 2) * y(x)


XA, XB = X0 + 1.05 * W, X0 + 1.55 * W
assert XA > X0 + W / math.sqrt(2) and d2y(XA) > 0 and d2y(XB) > 0
LA = 0.6         # the drawn length of a pull


def unit(x, s):
    m = dy(x)
    n = math.hypot(1.0, m)
    return (s / n, s * m / n)


@figure("b1-09-pulse", size=(4.4, 2.2), alt=ALT)
def pulse(c):
    c.curve([(6.0 * k / 240, y(6.0 * k / 240)) for k in range(241)], color="ink", width=1.1)
    c.curve([(XA + (XB - XA) * k / 20, y(XA + (XB - XA) * k / 20)) for k in range(21)], color="accent", width=2.6)
    ua, ub = unit(XA, -LA), unit(XB, LA)
    pa, pb = (XA, y(XA)), (XB, y(XB))
    c.arrow(pa, (pa[0] + ua[0], pa[1] + ua[1]), color="accent", width=1.1)
    c.arrow(pb, (pb[0] + ub[0], pb[1] + ub[1]), color="accent", width=1.1)
    c.label((pa[0] + ua[0], pa[1] + ua[1]), r"F_\mathrm{T}", pos="below left")
    c.label((pb[0] + ub[0], pb[1] + ub[1]), r"F_\mathrm{T}", pos="above")
    net = (ua[0] + ub[0], ua[1] + ub[1])
    assert net[1] > 0      # the sum of the pulls points up; for a short piece of a gentle hump it is across the string
    mid = ((XA + XB) / 2, y((XA + XB) / 2))
    c.arrow(mid, (mid[0], mid[1] + 0.55), color="ink", width=1.1)
    c.text((mid[0], mid[1] + 0.55), "net", pos="above")
    c.arrow((X0 - 0.5, A + 0.3), (X0 + 0.5, A + 0.3), color="ink", width=1.0)
    c.label((X0 + 0.5, A + 0.3), "v", pos="right")
    c.view(-0.1, 6.1, -0.25, A + 0.6)
