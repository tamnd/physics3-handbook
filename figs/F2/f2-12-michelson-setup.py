"""F2, Chapter 12, fig:sys-michelson-setup. Michelson's rotating mirror of 1879 as a schematic, not to scale.

The light from the slit S falls on the rotating mirror R, which sends it through the lens L to the fixed mirror M.
The lens forms an image of the slit on M, and the light returns along the same path. While it travels to M and
back, R turns, so the returning light is turned through twice that angle, phi, and the image of the slit lands a
distance d from the slit. The radius r is the distance from R to the slit. The distance between the mirrors is
1986.23 feet [@michelson1880, p. 128], 605.4 m. The program checks that the mirror reflects the ray from S along
the axis toward M, and the conversion to metres.
"""

import numpy as np

from phb.figlib import FULL, figure, style

FT = 0.3048
assert f"{1986.23 * FT:.1f}" == "605.4"

ALT = ("A schematic. A slit on the left sends a ray down and to the right to a small rotating mirror with a curved "
       "arrow beside it. The mirror reflects the ray to the right, through a lens, to a fixed mirror at the right "
       "end, with a break in the line marked 605 m. A dashed ray returns from the rotating mirror to a point just "
       "beside the slit. The distance from the slit to that point is marked d, the distance from the mirror to the "
       "slit is marked r, and the angle between the two rays at the mirror is marked phi.")

S = np.array([0.0, 0.62])
R = np.array([1.5, 0.0])
L = np.array([2.6, 0.0])
M = np.array([4.5, 0.0])
U_IN = (R - S) / np.linalg.norm(R - S)
U_OUT = np.array([1.0, 0.0])
NRM = (U_OUT - U_IN) / np.linalg.norm(U_OUT - U_IN)         # the normal of the mirror R
TAN = np.array([-NRM[1], NRM[0]])
# reflection of the incoming ray in the mirror gives the axis toward M
assert np.allclose(U_IN - 2 * np.dot(U_IN, NRM) * NRM, U_OUT)
PERP = np.array([U_IN[1], -U_IN[0]])                         # across the ray S R, away from the lens side
if PERP[1] < 0:
    PERP = -PERP
D = 0.24                                                     # the deflection d, drawn much larger than it is
S2 = S + D * PERP


@figure("f2-12-michelson-setup", size=(FULL, 1.9), aspect="equal", alt=ALT)
def setup(c):
    ray = dict(color="accent", width=style.CURVE)
    # the slit as two short jaws
    for s in (-1, 1):
        c.segment(S + s * 0.03 * PERP, S + s * 0.11 * PERP, color="ink", width=2.2)
    c.label(S - 0.07 * PERP, r"\text{slit}", pos="below left")
    c.segment(S, R, **ray)
    c.segment(R, M, **ray)
    c.segment(R, S2, color="accent", width=style.CTRL, dash="dashed")
    c.point(S2, r=1.6, color="accent")
    # the rotating mirror and its sense of rotation
    c.segment(R - 0.18 * TAN, R + 0.18 * TAN, color="ink", width=2.2)
    c.arc(R, 0.3, 235, 300, color="muted", width=style.CTRL)
    a = np.radians(300)
    tip = R + 0.3 * np.array([np.cos(a), np.sin(a)])
    c.arrow(tip - 0.05 * np.array([-np.sin(a), np.cos(a)]), tip + 0.01 * np.array([-np.sin(a), np.cos(a)]),
            color="muted", width=style.CTRL)
    c.label(R + np.array([0.0, -0.32]), r"\text{rotating mirror}", pos="below")
    # the lens as a thin biconvex outline
    t = np.linspace(-1, 1, 25)
    h, w = 0.28, 0.05
    right = [(L[0] + w * (1 - u * u), L[1] + h * u) for u in t]
    left = [(L[0] - w * (1 - u * u), L[1] + h * u) for u in t[::-1]]
    c.polygon(right + left, color="ink", width=style.VECTOR, fill="white")
    c.label(L + np.array([0.0, -h]), r"\text{lens}", pos="below")
    # a break in the long path, and the fixed mirror
    for dx in (-0.04, 0.04):
        c.segment((3.55 + dx - 0.04, -0.1), (3.55 + dx + 0.04, 0.1), color="ink", width=style.CTRL)
    c.label((3.55, 0.1), r"605\ \mathrm{m}", pos="above")
    c.segment(M + np.array([0, -0.28]), M + np.array([0, 0.28]), color="ink", width=2.2)
    c.label(M + np.array([0.0, -0.28]), r"\text{fixed mirror}", pos="below")
    # the radius, the deflection and the angle
    c.label((S + R) / 2 - 0.06 * PERP, "r", pos="below left")
    back = -0.16 * U_IN
    c.arrow(S + back, S2 + back, color="ink", width=style.CTRL, both=True)
    c.segment(S2, S2 + 1.2 * back, color="muted", width=style.CONSTR, dash="dotted")
    c.label((S + S2) / 2 + back, "d", pos="left")
    c.angle(R, S2, S, label=r"\varphi", r=40.0)
