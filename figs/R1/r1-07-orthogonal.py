"""R1, Chapter 7, fig:fvc-orthogonal. Two pairs of orthogonal four-vectors on the diagram of S, in metres.

e_0 = (0, 1) and e_1 = (1, 0) along the axes of S (ink); e'_0 to (0.75, 1.25) and e'_1 to (1.25, 0.75) along the axes
of a frame at 0.6c (accent), mirror images of each other in the dashed ray of light. The upper hyperbola
c^2t^2 - x^2 = 1 holds the tips of norm 1, the side hyperbola x^2 - c^2t^2 = 1 the tips of norm -1. A short dotted
line touches the upper hyperbola at the tip of e'_0, parallel to e'_1 (Minkowski's radius normal to the tangent).
The label of e'_0 sits above and left of its tip, clear of the hyperbola and of the dotted line.
"""

from _r1_05 import axes_st, hyperbola_side, hyperbola_up, light, unboost
from _r1_07 import B_FRAME, dot

from phb.figlib import figure, style

E0P = unboost(B_FRAME, 0.0, 1.0)
E1P = unboost(B_FRAME, 1.0, 0.0)
assert max(abs(E0P[0] - 0.75), abs(E0P[1] - 1.25), abs(E1P[0] - 1.25), abs(E1P[1] - 0.75)) < 1e-12
assert abs(dot(E0P, E1P)) < 1e-12 and abs(dot(E0P, E0P) - 1) < 1e-12 and abs(dot(E1P, E1P) + 1) < 1e-12
# the tangent at the tip of e'_0: ct - 0.6 x = 0.8, the direction of e'_1
assert abs(E0P[1] - B_FRAME * E0P[0] - 0.8) < 1e-12

ALT = ("A spacetime diagram with x across and c t up, in metres. A dashed ray of light leaves the origin at 45 "
       "degrees. Two arrows run from the origin along the axes, to c t equal to 1 and to x equal to 1. Two arrows "
       "in colour run to the points 0.75, 1.25 and 1.25, 0.75, one on each side of the ray and mirror images of "
       "each other in it. An upper hyperbola passes through the tips of the two upward arrows, and a side "
       "hyperbola through the tips of the two arrows to the right. A short dotted line touches the upper "
       "hyperbola at the tip of the upper coloured arrow, parallel to the other coloured arrow.")


@figure("r1-07-orthogonal", size=(3.7, 3.0), alt=ALT)
def orthogonal(c):
    c.view(-0.7, 3.0, -0.7, 2.55)
    light(c, (-0.5, -0.5), (2.05, 2.05))
    axes_st(c, -0.5, 2.1, -0.5, 2.0, xname="", yname="", over=0.2)
    c.text((2.3, 0.0), "$x$ (m)", pos="right", gap=3)
    c.text((0.0, 2.2), "$ct$ (m)", pos="right", gap=4)
    hc = dict(color="ink", width=style.CTRL)
    hyperbola_up(c, -0.5, 1.75, **hc)
    hyperbola_side(c, -0.5, 1.75, sign=1.0, **hc)
    t0 = (E0P[0] - 0.6 * E1P[0], E0P[1] - 0.6 * E1P[1])
    t1 = (E0P[0] + 0.6 * E1P[0], E0P[1] + 0.6 * E1P[1])
    c.path([t0, t1], color="accent", width=style.CTRL, dash="dotted")
    for q in ((0.0, 1.0), (1.0, 0.0)):
        c.path([(0.0, 0.0), q], color="ink", width=style.VECTOR, arrow="->")
    for q in (E0P, E1P):
        c.path([(0.0, 0.0), q], color="accent", width=style.VECTOR, arrow="->")
    c.text((0.0, 0.5), "$e_0$", pos="left", gap=3)
    c.text((0.5, 0.0), "$e_1$", pos="below", gap=3)
    c.text(E0P, "$e'_0$", pos="above left", color="accent", gap=3)
    c.text(E1P, "$e'_1$", pos="below right", color="accent", gap=3)
    c.point((0.0, 0.0), color="ink", r=2.2)
