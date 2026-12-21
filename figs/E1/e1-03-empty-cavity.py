"""E1, Chapter 3, fig:gau-empty-cavity. Why an empty hole in a conductor has no field. (a) The cut through a metal
body with an empty round hole, and a Gaussian surface S in the metal round the hole. The field on S is zero, so the
wall of the hole carries no net charge. Gauss's law still permits plus charge on one part of the wall and an equal
minus charge on another part: NPLUS plus signs and NPLUS minus signs (assert, the net charge is zero). (b) The same
hole with a field line across it from the plus charge to the minus charge, closed by a path back through the metal.
Along the field line the potential falls; along the path in the metal it stays the same, since E = 0 there. A
round trip must come back to the same potential, so the line cannot exist and the wall carries no charge."""

import math

import numpy as np
from _e1_03 import blob

from phb.figlib import FULL, figure, style, tint

RH, RS, RP = 1.0, 1.35, 1.5               # the radius of the hole, of the Gaussian surface S and of the path in (b)
BODY = blob((0.0, 0.0), 2.05, bumps=((0.06, 2, 0.4), (0.04, 3, 1.3)), n=720)
assert np.min(np.hypot(*BODY.T)) > RP + 0.3   # S and the path lie in the metal, well inside the outer surface
NPLUS = 3
WALL_ANGLES = {+1: np.radians([145, 180, 215]), -1: np.radians([-35, 0, 35])}
assert sum(s * len(a) for s, a in WALL_ANGLES.items()) == 0 and len(WALL_ANGLES[1]) == NPLUS
T = np.linspace(0, 2 * math.pi, 241)

ALT = ("(a) The cut through a metal body with an empty round hole in it. A dashed circle S runs through the metal "
       "round the hole, and the metal is marked E = 0. "
       "Three plus signs sit on the left part of the wall of the hole and three minus signs on the right "
       "part, so the wall has no net charge. (b) The same hole with one field line straight across it, from the plus "
       "signs to the minus signs, marked: the potential falls. A dotted path goes back from the right side of the "
       "hole to the left side through the metal below the hole, marked: the same potential.")


def body(c):
    c.path(BODY, color="ink", width=style.VECTOR, closed=True, fill=tint("muted", 0.6))
    c.path(np.stack([RH * np.cos(T), RH * np.sin(T)], axis=1), color="ink", width=style.VECTOR, closed=True,
           fill="white")
    for s, angles in WALL_ANGLES.items():
        for t in angles:
            p = (0.86 * RH * math.cos(t), 0.86 * RH * math.sin(t))
            if s > 0:
                c.label(p, "+", pos="center", color="accent", gap=0)
            else:
                c.label(p, "-", pos="center", gap=0)


@figure("e1-03-empty-cavity", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def cavity(a, b):
    body(a)
    a.path(np.stack([RS * np.cos(T), RS * np.sin(T)], axis=1), color="accent", dash="dashed", width=style.VECTOR,
           closed=True)
    a.label((RS * math.cos(0.75), RS * math.sin(0.75)), "S", pos="above right", color="accent", halo=True)
    a.label((1.77, 0.0), r"\mathbf{E} = 0", pos="center")   # in the metal, right of S
    a.caption = "no net charge on the wall"

    body(b)
    b.path([(-0.72 * RH, 0.0), (0.72 * RH, 0.0)], color="ink", width=style.VECTOR)
    b.arrow((-0.1, 0.0), (0.1, 0.0), color="ink", width=style.VECTOR)
    th = np.linspace(0.0, -math.pi, 121)
    loop = [(RH, 0.0)] + [(RP * math.cos(u), RP * math.sin(u)) for u in th] + [(-RH, 0.0)]
    b.path(loop, color="accent", dash="dotted", width=style.VECTOR)
    b.arrow((0.1, -RP), (-0.1, -RP), color="accent", width=style.VECTOR)
    b.text((0.0, -0.2), "potential falls", pos="center", color="ink")
    b.text((0.0, -1.17), "same potential", pos="center", color="accent")   # in the metal, above the path
    b.caption = "a line across the hole is impossible"
