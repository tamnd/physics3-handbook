"""M2, Chapter 11, fig:wsp-energy-spheres. A small source S of power P and two spheres round it, of radii r_1 and
r_2 = 2 r_1, cut by a plane through S. A cone from S cuts a patch from each sphere; the patch on the outer sphere has
2^2 = 4 times the area of the patch on the inner one (drawn as arcs of the cut, twice as long, since the patch is
twice as wide in both directions). The same energy per second crosses both patches, so the intensity on the outer one
is a quarter."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

from _m2_11e import unit

ALT = ("A small source S at the centre of two circles, the cuts of two spheres of radius r 1 and r 2, the second "
       "twice the first. Two lines from S make a narrow cone; it cuts a short arc from the inner circle and an arc "
       "twice as long from the outer circle, both drawn thick. Arrows along the cone point outward, and the labels "
       "say that the power P crosses each whole sphere, with the intensity P over 4 pi r squared.")

R1, R2 = 1.1, 2.2
A0, A1 = 18.0, 38.0


@figure("m2-11-energy-spheres", size=(WIDE, 2.9), alt=ALT)
def spheres(c):
    S = np.array([0.0, 0.0])
    c.circle(S, R1, color="ink", width=style.VECTOR)
    c.circle(S, R2, color="ink", width=style.VECTOR)
    # the cone, shaded between the two spheres
    arc_in = [R1 * unit(a) for a in np.linspace(A0, A1, 30)]
    arc_out = [R2 * unit(a) for a in np.linspace(A1, A0, 30)]
    c.path([S, R2 * unit(A0)], color="muted", width=style.CONSTR)
    c.path([S, R2 * unit(A1)], color="muted", width=style.CONSTR)
    c.path(arc_in + arc_out, color=None, closed=True, fill=tint("accent", 0.85), layer=0)
    c.curve(arc_in, color="accent", width=2.0)
    c.curve([R2 * unit(a) for a in np.linspace(A0, A1, 30)], color="accent", width=2.0)
    assert abs((R2 / R1) ** 2 - 4) < 1e-12
    mid = (A0 + A1) / 2
    for r in (0.35, 1.45, 2.5):
        c.arrow(r * unit(mid), (r + 0.4) * unit(mid), color="accent", width=style.VECTOR)
    c.point(S, "S", pos="below left", color="accent", r=2.2)
    c.arrow(S, R1 * unit(200), color="ink", width=style.CTRL, label="r_1", pos="above", at=0.55)
    c.arrow(S, R2 * unit(250), color="ink", width=style.CTRL, label="r_2", pos="right", at=0.75)
    c.label(0.72 * R1 * unit(A1 + 9), "A_1", pos="above", color="accent")
    c.label(R2 * unit(A1 + 3), "A_2 = 4A_1", pos="above right", gap=4, color="accent")
    c.label((2.6, -1.4), "I_1 = \\frac{P}{4\\pi r_1^2}", pos="right")
    c.label((2.6, -2.15), "I_2 = \\frac{P}{4\\pi r_2^2} = \\frac{I_1}{4}", pos="right")
