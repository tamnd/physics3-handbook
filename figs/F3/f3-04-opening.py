"""F3, Chapter 4, fig:mul-opening. A disc beats a ring down a slope, because its mass sits closer to the axis.

(a) A slope of 10 degrees drawn to scale over 2.00 m along it, with a disc and a ring of the same radius that started
together from rest at the top (dashed circle). A rolling body with I = beta M R^2 has a = g sin(alpha)/(1 + beta),
with g sin(alpha) = 1.703 m/s^2; the disc (beta = 1/2, accent) rolls 2.00 m in 1.88 s, and in that time the ring (beta
= 1) rolls 1.50 m, three quarters of the way (asserted). (b) The mass in a thin ring of radius r and width dr, divided
by M dr/R, against r/R: 2r/R for the disc (solid line, from 0 to 2, area 1 under it, asserted), and for the ring all
of the mass at r = R, drawn as an accent arrow at r/R = 1.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

G = 9.81
ALPHA = 10.0
D = 2.00                                    # the disc rolls this far (m)
RB = 0.09                                   # the radius of both bodies in the drawing (m)
GS = G * math.sin(math.radians(ALPHA))
T_DISC = math.sqrt(2 * D * (1 + 0.5) / GS)
D_RING = 0.5 * GS / (1 + 1.0) * T_DISC ** 2
assert round(GS, 3) == 1.703 and round(T_DISC, 2) == 1.88 and round(D_RING, 2) == 1.50
assert abs(D_RING / D - 0.75) < 1e-12
XS = np.linspace(0, 1, 2001)
assert abs(np.trapezoid(2 * XS, XS) - 1) < 1e-12   # the disc profile holds all of the mass M

ALT = ("(a) A long, shallow slope of 10 degrees that falls to the right. A dashed circle at the top marks where a disc "
       "and a ring of the same radius started together. The disc, shaded, has reached the bottom, 2.00 metres down the "
       "slope; the ring, a thick outline, is 1.50 metres down, a quarter of the way behind. A note says t = 1.88 "
       "seconds. (b) A graph of the mass in a thin ring of radius r, in units of M over R, against r over R from 0 "
       "to 1. For the disc it is a straight line through the origin that rises to 2 at the rim. For the ring an "
       "arrow stands at r over R = 1: all of its mass is at the rim.")


@figure("f3-04-opening", size=(FULL, 2.3), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def opening(a, b):
    length = D + 3.2 * RB
    s = ph.incline(a, foot=(length * math.cos(math.radians(ALPHA)), 0), base=length * math.cos(math.radians(ALPHA)),
                   angle=ALPHA, label=None, rising="left")
    a.angle(s.foot, s.at(1.0), s.foot + (-1, 0), label="10^\\circ", r=64)
    s0 = length - 1.6 * RB                  # the contact point at the start, measured from the foot

    def centre(d):
        return s.at(s0 - d, RB)

    a.circle(centre(0), RB, color="muted", width=style.CTRL, dash="dashed")
    ring = centre(D_RING)
    a.circle(ring, RB, color="ink", width=2.2)
    a.point(ring, r=1.0)
    disc = centre(D)
    a.circle(disc, RB, color="accent", width=style.VECTOR, fill=tint("accent", 0.6))
    a.point(disc, r=1.0, color="accent")
    a.text(ring + (0, RB), "ring 1.50 m", pos="above", gap=3)
    a.text(disc + (0, RB), "disc 2.00 m", pos="above", gap=3, color="accent")
    a.text(s.foot + (0.05, 0.55), "$t = 1.88$ s", pos="left")
    a.caption = "the race"

    f = ph.Frame(b, (0, 1.12), (0, 2.2), box=(0, 0, 3.0, 2.6))
    f.axes("r/R", "", xticks=[0, 0.5, 1], xticklabels=["0", "0.5", "1"], yticks=[0, 1, 2], over=(0.3, 0.2))
    f.curve(lambda x: 2 * x, 0, 1, color="ink")
    b.text(f(0.52, 1.04), "disc", pos="above left", gap=3)
    b.path([f(1, 0), f(1, 2.2)], color="accent", width=2.0, arrow="->")
    b.text(f(0.97, 2.25), "ring: all at $r = R$", pos="left", color="accent")
    b.text(f(0, 2.2) + (0, 0.45), "mass per $\\mathrm{d}r$, in units of $M/R$", pos="above right")
    b.caption = "where the mass sits"
