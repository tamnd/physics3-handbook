"""M1, Chapter 11, fig:gravity-anomaly. (a) The gravity anomaly dg(x) = G dM d/(x^2 + d^2)^(3/2) along a line on the
ground above a buried ball, for the ball of ex:buried-ball: radius 100 m, extra density 1000 kg/m^3, centre 200 m
deep. The peak is 6.99e-6 m/s^2 above the ball; half of it is at x = 0.766 d = 153 m. (b) The ball under the ground,
to the same scale along x."""

import math

from _m1_11 import G, Frame, ball

from phb.figlib import FULL, figure, style

A, DRHO, D = 100.0, 1000.0, 200.0
DM = 4 / 3 * math.pi * A ** 3 * DRHO


def dg(x):
    return G * DM * D / (x * x + D * D) ** 1.5


HALFX = D * math.sqrt(2 ** (2 / 3) - 1)
assert f"{DM:.3g}" == "4.19e+09" and f"{dg(0):.3g}" == "6.99e-06"
assert abs(dg(HALFX) - dg(0) / 2) < 1e-15 and round(HALFX) == 153

ALT = ("(a) A graph of the extra gravity along a line on the ground, from 600 metres on one side to 600 metres on "
       "the other. It is a bump with its peak of 7.0 millionths of a metre per second squared above the ball, and "
       "half of the peak at 153 metres on each side. (b) A section of the ground: a ball of radius 100 metres with "
       "its centre 200 metres below the surface, right under the peak.")


@figure("m1-11-gravity-anomaly", size=(FULL, 2.2), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def anomaly(a, b):
    F = Frame(a, (-600, 600), (0, 8), (0, 0, 3.0, 1.9))
    F.axes(xlabel=r"x / \mathrm{m}", ylabel=r"\Delta g / (10^{-6}\,\mathrm{m/s^2})",
           xticks=[-600, -300, 0, 300, 600], yticks=[0, 2, 4, 6, 8], over=0.25)
    a.curve(F.fn(lambda x: dg(x) * 1e6, -600, 600), color="accent")
    a.point(F(0, dg(0) * 1e6), color="accent")
    a.label(F(0, dg(0) * 1e6), r"7.0", pos="above right", size="small", gap=4)
    a.arrow(F(-HALFX, dg(0) * 0.5e6), F(HALFX, dg(0) * 0.5e6), color="ink", width=style.VECTOR, both=True)
    a.label(F(HALFX, dg(0) * 0.5e6), r"\pm 153\ \mathrm{m}", pos="right", size="small")
    s = 1 / 150.0                           # drawing units per metre
    b.region([(-600 * s, 0), (600 * s, 0), (600 * s, -380 * s), (-600 * s, -380 * s)], color="muted", k=0.88)
    b.segment((-600 * s, 0), (600 * s, 0), color="ink", width=style.VECTOR)
    b.text((-600 * s, 0), "ground", pos="above right", size="small", color="mutedtext")
    ball(b, (0, -D * s), A * s, color="accent", k=0.6)
    b.helper((0, 0), (0, -D * s))
    b.label((0, -(D - A) * s / 2), r"d = 200\ \mathrm{m}", pos="left", size="small", gap=4)
    rim = (A * s * math.cos(math.radians(-30)), -D * s + A * s * math.sin(math.radians(-30)))
    b.helper((0, -D * s), rim)
    b.label(rim, r"r_0 = 100\ \mathrm{m}", pos="below right", size="small", gap=4)
