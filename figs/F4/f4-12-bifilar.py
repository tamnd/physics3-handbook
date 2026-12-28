"""F4, Chapter 12, fig:tns-bifilar. Why a body on two threads twists back.

Not to scale: the twist is drawn as 20 degrees and the tilt of the thread as 18 degrees, to be seen.
(a) From above: a bar 2.4 long and 0.2 wide twisted by phi about its centre. The threads hang from the points
(+-d/2, 0) with d/2 = 0.9 (hollow dots, straight above); their lower ends have moved along arcs of length (d/2) phi to
the filled dots. (b) From the side: one thread of length 2.0 from the ceiling, tilted by (d/2) phi / l. The tension
mg/2 along the thread, drawn 0.6 long, has the upward part (mg/2) cos and the sideways part (mg/2) sin (accent)
toward the line below the top of the thread.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

PHI, TILT = 20.0, 18.0
HALF, BL, BW = 0.9, 2.4, 0.2
LT, KT = 2.0, 0.6

ALT = ("(a) Seen from above, a bar with two thread points marked on its middle line, a distance d over 2 each side of "
       "the centre. The bar has been twisted by a small angle phi about its centre; its old place is dashed. Each "
       "thread end has moved along a short arc of length d over 2 times phi from the point straight below the top of "
       "its thread. (b) Seen from the side, one thread hangs from the ceiling, tilted by the angle d phi over 2 l "
       "from the upright. At its lower end the tension mg over 2 points up along the thread, and its small sideways "
       "part, highlighted, points back toward the upright line.")


def rot(p, deg):
    t = math.radians(deg)
    return np.array([p[0] * math.cos(t) - p[1] * math.sin(t), p[0] * math.sin(t) + p[1] * math.cos(t)])


def bar(c, deg, dash, k):
    pts = [rot(p, deg) for p in ((-BL / 2, -BW / 2), (BL / 2, -BW / 2), (BL / 2, BW / 2), (-BL / 2, BW / 2))]
    c.path(pts, color="ink" if dash == "solid" else "muted", width=style.CTRL, dash=dash, closed=True,
           fill=tint("ink", k) if k else None)


@figure("f4-12-bifilar", size=(FULL, 2.1), panels=2, ratios=(1.4, 1.0), alt=ALT)
def bifilar(a, b):
    bar(a, 0.0, "dashed", None)
    bar(a, PHI, "solid", 0.85)
    a.point((0, 0), r=1.4)
    for s in (-1, 1):
        top = np.array([s * HALF, 0.0])
        end = rot(top, PHI)
        a.point(top, hollow=True, r=2.0)
        a.point(end, r=2.0)
        a0 = 0.0 if s > 0 else 180.0
        a.arc((0, 0), HALF, a0, a0 + PHI, color="ink", width=style.VECTOR, arrow="->")
    for deg in (0.0, PHI):
        a.path([rot((BL / 2 + 0.05, 0), deg), rot((BL / 2 + 0.35, 0), deg)], color="muted", width=style.CONSTR,
               dash="dashed")
    a.arc((0, 0), BL / 2 + 0.25, 0, PHI, color="ink", width=style.CTRL)
    a.label((BL / 2 + 0.25) * rot((1, 0), PHI / 2), "\\phi", pos="right", size="small", gap=2)
    m = rot((HALF, 0), PHI / 2)
    q = np.array([HALF + 0.3, -0.42])
    a.path([m + 0.04 * (q - m), q], color="ink", width=style.CONSTR)
    a.label(q, "(d/2)\\,\\phi", pos="right", size="small", gap=2)
    ph.dimension(a, (0, 0), (-HALF, 0), "d/2", offset=0.6)
    a.caption = "from above"

    t = math.radians(TILT)
    top = np.array([0.0, LT])
    end = top + LT * np.array([math.sin(t), -math.cos(t)])
    ph.ceiling(b, -0.45, 0.75, LT)
    b.path([top, (0.0, -0.05)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([top, end], color="ink", width=style.CTRL)
    b.label(top + 0.45 * (end - top), "\\ell", pos="right", gap=3)
    b.arc(top, 0.35, -90.0, -90.0 + TILT, color="ink", width=style.CTRL)
    b.label(top + 0.35 * np.array([math.sin(t / 2), -math.cos(t / 2)]), "\\frac{d\\phi}{2\\ell}", pos="below",
            size="small", gap=3)
    b.point(end, r=2.0)
    v = KT * np.array([-math.sin(t), math.cos(t)])
    b.arrow(end, end + v, color="ink", width=style.VECTOR)
    b.label(end + v, "\\frac{mg}{2}", pos="right", gap=3)
    side = np.array([v[0], 0.0])
    b.arrow(end, end + side, color="accent", width=style.CURVE)
    b.path([end + side, end + v], color="muted", width=style.CONSTR, dash="dashed")
    b.caption = "one thread from the side"


assert round(HALF * math.radians(PHI), 3) == 0.314
