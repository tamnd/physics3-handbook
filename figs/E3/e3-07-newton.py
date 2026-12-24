"""E3, Chapter 7, fig:ifr-newton. Newton's rings.

(a) A lens whose lower face is a sphere of radius R rests on a flat plate, touching it at one point; not to scale. At
a distance r from the point of contact the air gap is d. The right triangle from the centre C of the sphere has the
sides r and R - d and the hypotenuse R, so r^2 = 2 R d - d^2, and d = r^2 / (2 R) when d is small.

(b) The rings computed for Newton's lens, R = 91 in = 2.3114 m, in light of 570.8 nm (2/89000 in), seen in
reflection over a square 8 mm across: I = I_max sin^2(pi r^2 / (lambda R)), in grey. The centre is dark, and the dark
rings lie at r_m = sqrt(m lambda R); the fifth is at r_5 = 2.568 mm (asserted in _e3_07), marked.
"""

import math

import numpy as np

from _e3_07 import NEWTON_LAM, NEWTON_R, W, grey, newton_r
from phb.figlib import figure, style
from phb.figlib import physics as ph

RD = 3.0                    # the drawn radius of the sphere
XL = 1.7                    # the drawn half width of the lens
RQ = 1.25                   # the drawn r
TL = 0.3                    # the drawn thickness of the lens at the edge
HALF = 4.0                  # mm, half the side of the square
LR = NEWTON_LAM * 1e-6 * NEWTON_R * 1e3      # lambda R in mm^2
R5 = newton_r(5)
assert round(R5, 2) == 2.57 and round(LR, 4) == 1.3193


def clip_box(poly, h):
    """The polygon poly cut to the square |x|, |y| <= h (Sutherland and Hodgman)."""
    out = list(poly)
    for axis, sign in ((0, 1), (0, -1), (1, 1), (1, -1)):
        pts, out = out, []
        if not pts:
            break
        for i, p in enumerate(pts):
            q = pts[i - 1]
            pin, qin = sign * p[axis] <= h, sign * q[axis] <= h
            if pin != qin:
                t = (h - sign * q[axis]) / (sign * p[axis] - sign * q[axis])
                out.append(q + t * (p - q))
            if pin:
                out.append(p)
    return out


ALT = ("Two panels. (a) A sketch, not to scale, of a lens resting on a flat glass plate. Its lower face is part of a "
       "sphere of radius R, with its centre C high above, and touches the plate at one point. At a distance r from "
       "that point the gap between lens and plate is d. A right triangle with the sides r and R minus d and the "
       "hypotenuse R, drawn from C, gives d = r squared over 2 R. (b) The rings computed for Newton's lens, in a "
       "square 8 millimetres across: a dark centre and dark and bright rings that crowd closer together farther out. "
       "An arrow from the centre to the fifth dark ring marks its radius, r 5 = 2.57 millimetres.")


@figure("e3-07-newton", size=(W(1.0), 2.5), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def newton(a, b):
    # ------------------------------------------------------------------------------------- (a) the lens
    c = np.array([0.0, RD])

    def sag(x):
        return RD - math.sqrt(RD ** 2 - x ** 2)
    a.path([(-2.1, 0), (2.1, 0), (2.1, -0.28), (-2.1, -0.28)], color="ink", width=style.CTRL, fill="muted!40",
           closed=True)
    xs = np.linspace(-XL, XL, 121)
    ytop = sag(XL) + TL
    lens = [(x, sag(x)) for x in xs] + [(XL, ytop), (-XL, ytop)]
    a.path(lens, color="ink", width=style.CTRL, fill="muted!25", closed=True)
    q = np.array([RQ, sag(RQ)])
    foot = np.array([0.0, sag(RQ)])
    a.segment(c, (0.0, 0.0), color="muted", width=style.CTRL, dash="dashed")
    a.segment(c, q, color="ink", width=style.VECTOR)
    a.segment(foot, q, color="ink", width=style.VECTOR)
    a.right_angle(foot, q, c, s=4.5)
    a.point(c, r=1.6)
    a.label(c, "C", pos="above", gap=3)
    a.label(0.5 * (c + q), "R", pos="right", gap=3)
    a.label(0.5 * (foot + q), "r", pos="above", gap=2)
    a.label(0.5 * (c + foot) - (0, 0.4), "R - d", pos="left", gap=3)
    a.segment(q, (RQ, 0.0), color="accent", width=1.6)
    a.segment((RQ, 0.0), (RQ + 0.55, -0.55), color="muted", width=style.CONSTR)
    a.label((RQ + 0.55, -0.55), "d", pos="below right", color="accent", gap=0)
    a.label((-0.12, 2.45), r"d = \frac{r^2}{2R}", pos="left", gap=0)
    a.caption = "the lens on the flat"
    # ------------------------------------------------------------------------------------- (b) the rings
    # bands of equal steps in r^2, twelve to a ring, painted from the outside in; those wider than the square are cut
    us = np.arange(0.0, 2 * HALF ** 2 + LR / 12, LR / 12)[::-1]
    for u0 in us[us > 0]:
        r = math.sqrt(u0)
        v = math.sin(math.pi * max(0.0, u0 - LR / 24) / LR) ** 2
        if r <= HALF:
            b.circle((0, 0), r, color=None, fill=grey(v))
        else:
            ang = np.linspace(0, 2 * math.pi, 240, endpoint=False)
            poly = clip_box([np.array([r * math.cos(t), r * math.sin(t)]) for t in ang], HALF)
            if poly:
                b.path(poly, color=None, fill=grey(v), closed=True)
    f = ph.Frame(b, (-HALF, HALF), (-HALF, HALF))
    f.axes("x", "y", r"\mathrm{mm}", r"\mathrm{mm}", xticks=[-4, -2, 0, 2, 4], yticks=[-4, -2, 0, 2, 4], grid=False,
           over=0.6)
    b.path([(-HALF, -HALF), (HALF, -HALF), (HALF, HALF), (-HALF, HALF)], color="ink", width=style.CONSTR,
           closed=True)
    b.arrow((0, 0), (R5, 0), color="accent", width=style.VECTOR)
    b.segment((R5, 0), (HALF + 0.5, 0), color="accent", width=style.CONSTR, dash="dotted")
    b.label((HALF + 0.5, 0), r"r_5 = 2.57\ \mathrm{mm}", pos="right", gap=2)
    b.caption = "the rings"
