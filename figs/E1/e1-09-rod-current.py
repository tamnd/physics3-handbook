"""E1, Chapter 9, fig:mmt-rod-current. (a) A rod magnetized along its axis, with M uniform inside. The bound current
flows round its side with the current per length K_b = M, counterclockwise seen from the top, and none flows inside.
(b) A solenoid with N/l turns per length and the current I, with (N/l) I = M. Both have the same current per length on the
same surface, so they make the same field everywhere: B = mu_0 M inside, if the rod is long."""

import math

import numpy as np
from _e1_09 import ellipse_pts

from phb.figlib import FULL, figure, style, tint

R, RY, H = 0.8, 0.22, 3.0

ALT = ("(a) An upright rod with an arrow M pointing up inside it. Rings of current go round its side, "
       "counterclockwise seen from the top, labelled K b equals M. (b) A coil with the same shape and many turns, "
       "with the current I in its wire going round the same way, labelled N over l times I equals M.")


def body(c, fill):
    top = ellipse_pts(0, H, R, RY)
    c.path([(-R, 0), (-R, H)], color="ink", width=style.CTRL)
    c.path([(R, 0), (R, H)], color="ink", width=style.CTRL)
    c.path(np.vstack([ellipse_pts(0, 0, R, RY, math.pi, 2 * math.pi), ellipse_pts(0, H, R, RY, 0, math.pi)]),
           color=None, closed=True, fill=fill, layer=0)
    c.path(top, color="ink", width=style.CTRL, closed=True, fill=fill)
    c.path(ellipse_pts(0, 0, R, RY, math.pi, 2 * math.pi), color="ink", width=style.CTRL)


def ring(c, y, color="accent", width=style.VECTOR, arrow=True):
    pts = ellipse_pts(0, y, R + 0.02, RY, math.pi, 2 * math.pi, n=60)
    c.path(pts, color=color, width=width)
    if arrow:
        k = len(pts) // 2
        c.arrow(pts[k - 3], pts[k + 3], color=color, width=width)


@figure("e1-09-rod-current", size=(FULL, 2.3), panels=2, alt=ALT)
def rod(a, b):
    for c in (a, b):
        c.view(-2.0, 2.0, -0.45, H + 0.45)
    body(a, tint("muted", 0.8))
    for y in np.linspace(0.35, H - 0.35, 6):
        ring(a, y)
    a.arrow((0, 0.6), (0, H - 0.5), color="ink", width=style.CURVE)
    a.label((0, H / 2 + 0.3), r"\mathbf{M}", pos="left")
    a.label((R + 0.05, H / 2), r"K_\mathrm{b} = M", pos="right", color="accent")
    a.caption = "a magnetized rod"

    body(b, "white")
    for y in np.linspace(0.12, H - 0.12, 16):
        ring(b, y, color="ink", width=style.CTRL, arrow=False)
    pts = ellipse_pts(0, 0.12 + (H - 0.24) * 7 / 15, R + 0.02, RY, math.pi, 2 * math.pi, n=60)
    b.arrow(pts[27], pts[33], color="accent", width=style.CURVE)
    b.label(pts[30], "I", pos="below", color="accent")
    b.label((R + 0.05, H / 2), r"(N/\ell)\,I = M", pos="right")
    b.caption = "a solenoid"
