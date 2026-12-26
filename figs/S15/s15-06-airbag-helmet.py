"""S15, Chapter 6, fig:imp-airbag-helmet, two sections, not to scale and with no numbers. (a) A head presses into an
airbag that has filled in front of the steering wheel: the bag wraps around the front of the head, and gas leaves
through two vents near the wheel (grey arrows). (b) A helmet in section on a head: a thin hard shell outside a
thick foam liner, and a strap under the chin. The helmet meets the road at its upper left, and the foam under that
point is crushed (darker).
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

HEAD_A, RA = np.array([0.0, 0.75]), 0.2           # the head in (a)
BAG, BX, BY = np.array([0.48, 0.75]), 0.4, 0.42  # the airbag in (a), an ellipse pushed in by the head
HR, LR, SR = 0.42, 0.6, 0.65                       # (b): the head, the outside of the liner, the outside of the shell
A0, A1 = -15.0, 195.0                              # (b): the helmet covers the head from A0 to A1 degrees
HIT, CR = 135.0, 20.0                              # (b): the point that meets the road, and the half width crushed


def bag_outline(n=160):
    """The airbag: the points of its ellipse, with those inside the head (and a small gap) moved out onto it."""
    out = []
    for k in range(n):
        t = 2 * math.pi * k / n
        p = BAG + np.array([BX * math.cos(t), BY * math.sin(t)])
        d = p - HEAD_A
        r = np.hypot(*d)
        if r < RA + 0.012:
            p = HEAD_A + d / r * (RA + 0.012)
        out.append(tuple(p))
    return out


def ring(r0, r1, a0, a1, n=60):
    """A band between the radii r0 and r1 from a0 to a1 degrees, about the origin."""
    ts = np.radians(np.linspace(a0, a1, n))
    outer = [(r1 * math.cos(t), r1 * math.sin(t)) for t in ts]
    inner = [(r0 * math.cos(t), r0 * math.sin(t)) for t in ts[::-1]]
    return outer + inner


def at(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


ALT = ("Two drawings in section. (a) A head, seen from the side and facing right, presses into an airbag in front "
       "of a steering wheel. The front of the bag wraps around the face. Near the wheel, two grey arrows leave the "
       "top and the bottom of the bag, marked vent. Labels: head, airbag, steering wheel. (b) A round head inside a "
       "helmet. A thick band of foam, marked foam liner, covers the top of the head, and a thin outer band is "
       "marked hard shell. A strap runs under the chin. At the upper left, the shell touches a hatched line marked "
       "road, and the foam under that point is darker, marked crushed foam.")


@figure("s15-06-airbag-helmet", size=(4.9, 2.1), panels=2, ratios=(1.0, 1.25), alt=ALT)
def airbag_helmet(a, b):
    a.caption = "airbag"
    a.path([(0.86, 0.28), (0.94, 1.22)], color="ink", width=1.6)
    a.path([(0.9, 0.75), (1.3, 0.62)], color="ink", width=style.VECTOR)
    a.path(bag_outline(), color="ink", width=style.VECTOR, closed=True, fill="muted!20")
    neck = HEAD_A + (-0.04, -RA)
    a.path([tuple(neck), tuple(neck + (-0.04, -0.2)), tuple(neck + (-0.16, -0.68))], color="ink", width=1.4)
    a.circle(tuple(HEAD_A), RA, color="ink", width=1.2, fill="white")
    a.text(tuple(HEAD_A + (-RA - 0.04, 0.05)), "head", pos="left")
    a.path([(0.4, 1.08), (0.2, 1.3)], color="muted", width=style.CONSTR)
    a.text((0.2, 1.3), "airbag", pos="left")
    for s in (1, -1):
        p = BAG + np.array([BX * 0.5, s * BY * 0.866])
        u = np.array([0.45, s * 0.89])
        a.path([tuple(p), tuple(p + 0.22 * u)], color="muted", width=style.VECTOR, arrow="->")
    a.text(tuple(BAG + np.array([BX * 0.5, BY * 0.866]) + 0.22 * np.array([0.45, 0.89]) + (0.0, 0.03)), "vent",
           pos="above")
    a.text((0.88, 0.22), "steering wheel", pos="below")

    b.caption = "helmet"
    b.circle((0.0, 0.0), HR, color="ink", width=1.2, fill="white")
    b.path(ring(HR + 0.01, LR, A0, A1), color="ink", width=style.CTRL, closed=True, fill="muted!25")
    b.path(ring(HR + 0.01, LR, HIT - CR, HIT + CR, 20), color=None, closed=True, fill="muted!70")
    b.path(ring(LR, SR, A0, A1), color="ink", width=style.CTRL, closed=True, fill="muted")
    chin = (0.0, -0.56)
    for a_ in (A0, A1):
        b.path([at(LR + 0.02, a_), chin], color="ink", width=style.VECTOR)
    u = np.array(at(1.0, HIT))
    t = np.array([-u[1], u[0]])
    p = SR * u
    ph.surface(b, tuple(p - 0.45 * t), tuple(p + 0.45 * t))
    b.text(tuple(p + 0.4 * t + 0.08 * u), "road", pos="above left")
    b.text((0.0, -0.05), "head", pos="center")
    for txt, r, ang, q in (("hard shell", (LR + SR) / 2, 35.0, (0.95, 0.62)),
                           ("foam liner", (HR + LR) / 2, 10.0, (0.95, 0.2)),
                           ("crushed foam", (HR + LR) / 2, HIT + 12, (-0.95, 0.12))):
        e = at(r, ang)
        b.path([e, q], color="muted", width=style.CONSTR)
        b.text(q, txt, pos="right" if q[0] > 0 else "left")
    b.text((0.24, -0.5), "strap", pos="right")
