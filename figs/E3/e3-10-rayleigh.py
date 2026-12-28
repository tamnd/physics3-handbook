"""E3, Chapter 10, fig:dif-rayleigh. Two equal stars seen through a round opening: the Rayleigh criterion.

The angle along the line through both stars is x = theta / theta_R, from -2.5 to 2.5. Each star makes the Airy
pattern A(x) = [2 J1(u) / u]^2 with u = 3.8317 (x -+ s/2) (eq:dif-airy; J1 of _e3_10b), centred at +-s/2, so that
its first dark ring lies theta_R from its centre. The stars are not coherent, so the irradiances add. Thin curves:
the two patterns; thick curve (accent): their sum, in units of the peak of one pattern. Separations: (a) s = 1.5,
(b) s = 1.0 and (c) s = 0.6 theta_R.

Asserted: at s = 1 the sum halfway between the stars is 2 A(3.8317 / 2) = 0.7350, and the peaks of the sum, found
on a grid of 0.0005, are 1.0000 (each star sits on the dark ring of the other), so the dip is 0.735 of the peaks
(marked in (b) with a dotted level line). At s = 0.6 the midpoint is the only maximum within 1.0 of the middle
(1.424); farther out lie only the faint rings. At s = 1.5 the peaks of the sum are 1.012 at +-0.743 and the midpoint
falls to 0.143.
"""

import numpy as np

from _e3_10b import J1_ZEROS, W, airy
from phb.figlib import figure, style
from phb.figlib import physics as ph

Z1 = J1_ZEROS[0]
XS = np.linspace(-2.5, 2.5, 1001)
FINE = np.linspace(-2.5, 2.5, 10001)
SEPS = (1.5, 1.0, 0.6)


def pair(x, s):
    return airy(Z1 * (x - s / 2)), airy(Z1 * (x + s / 2))


def total(x, s):
    a, b = pair(x, s)
    return a + b


DIP = float(total(0.0, 1.0))
PEAK1 = float(total(FINE, 1.0).max())
assert round(DIP, 4) == 0.7350 and abs(PEAK1 - 1.0) < 1e-4 and round(DIP / PEAK1, 3) == 0.735
NEAR = FINE[np.abs(FINE) <= 1.0]         # the central part, inside the first dark rings of both stars
T06 = total(NEAR, 0.6)
inner = (T06[1:-1] > T06[:-2]) & (T06[1:-1] >= T06[2:])
assert inner.sum() == 1 and abs(NEAR[1:-1][inner][0]) < 1e-9 and round(float(T06.max()), 3) == 1.424
T15 = total(FINE, 1.5)
assert round(float(T15.max()), 3) == 1.012 and round(float(total(0.0, 1.5)), 3) == 0.143

ALT = ("Three graphs of irradiance against the angle in units of theta R, from minus 2.5 to 2.5. In each, two thin "
       "Airy curves, one for each star, and a thick curve for their sum. (a) At the separation 1.5 theta R the sum "
       "has two clear peaks with a deep dip between them. (b) At theta R the sum dips to 0.735 of its peaks "
       "halfway between the stars. (c) At 0.6 theta R the sum has one peak, about 1.4 times as high as one star.")


def panel(c, s, first):
    f = ph.Frame(c, (-2.5, 2.5), (0.0, 1.55), box=(0, 0, 2.2, 1.9))
    f.axes(r"\theta/\theta_\mathrm{R}", r"I" if first else "", xticks=[-2, -1, 0, 1, 2],
           yticks=[0, 0.5, 1, 1.5], grid=False, over=0.1)
    a, b = pair(XS, s)
    f.curve((XS, a), color="ink", width=style.CTRL)
    f.curve((XS, b), color="ink", width=style.CTRL)
    f.curve((XS, a + b), color="accent", width=style.CURVE)
    return f


@figure("e3-10-rayleigh", size=(W(1.0), 2.0), panels=3, share=True, alt=ALT)
def rayleigh(a, b, c):
    panel(a, SEPS[0], True)
    a.caption = r"$s = 1.5\theta_\mathrm{R}$"
    f = panel(b, SEPS[1], False)
    b.segment(f(0.0, DIP), f(1.35, DIP), color="ink", width=style.CONSTR, dash="dotted")
    f.point(0.0, DIP, color="accent", r=1.6)
    b.label(f(1.35, DIP), "0.735", pos="right", gap=2)
    b.caption = r"$s = \theta_\mathrm{R}$"
    panel(c, SEPS[2], False)
    c.caption = r"$s = 0.6\theta_\mathrm{R}$"
