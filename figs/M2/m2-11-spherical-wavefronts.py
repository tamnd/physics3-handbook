"""M2, Chapter 11, fig:wsp-spherical-wavefronts. (a) The crests of a spherical wave from a small source S, cut by a
plane through S: circles one wavelength apart (lambda = 1). Far from S a small piece of a crest is almost straight,
as the box shows. (b) The same wave along one ray at one time, psi = (C/r) cos(omega t - k r) with C = 1, omega t = 0,
k = 2 pi: the wave in the accent, the envelope +-C/r dashed grey."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Left: concentric circles one wavelength apart round a small source S, with an arrow r from S "
       "to a circle and a small box far out where the circles look almost straight. Right: the wave along one ray "
       "against the distance r, a cosine whose height falls as one over r, between two dashed grey curves plus and "
       "minus C over r.")


@figure("m2-11-spherical-wavefronts", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def spherical(a, b):
    S = np.array([0.0, 0.0])
    for m in range(1, 6):
        a.circle(S, m * 0.55, color="ink" if m < 5 else "ink", width=style.VECTOR)
    a.point(S, "S", pos="below left", color="accent", r=2.2)
    a.arrow(S, (0.55 * 3 * math.cos(math.radians(120)), 0.55 * 3 * math.sin(math.radians(120))), color="ink",
            width=style.VECTOR)
    a.label(0.6 * 0.55 * 3 * np.array([math.cos(math.radians(120)), math.sin(math.radians(120))]), "r",
            pos="below left", gap=4)
    # a box round a piece of the outer crest
    R = 0.55 * 5
    cx, cy = R * math.cos(math.radians(25)), R * math.sin(math.radians(25))
    a.rounded_rect(cx - 0.32, cy - 0.32, cx + 0.32, cy + 0.32, 0.05, color="accent", width=style.CTRL)
    for ang in (0, 60, 180, 240, 300):
        u = np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
        a.arrow(S + 0.55 * 4.15 * u, S + 0.55 * 4.75 * u, color="muted", width=style.CTRL)
    a.caption = "crests"
    f = ph.Frame(b, (0, 6), (-2.2, 2.2), box=(0, 0, 4.2, 3.0))
    f.axes("r", "\\psi", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-2, -1, 0, 1, 2], xat=-2.2, grid=False,
           xticklabels=["0", "\\lambda", "2\\lambda", "3\\lambda", "4\\lambda", "5\\lambda", "6\\lambda"])
    b.path([f(0, 0), f(6, 0)], color="muted", width=style.CONSTR)
    k = 2 * math.pi
    r0 = 0.45
    f.curve(lambda r: math.cos(-k * r) / r, r0, 6, n=600)
    f.curve(lambda r: 1 / r, 0.45, 6, color="muted", width=style.CTRL, dash="dashed", label="C/r", at=0.12,
            pos="right")
    f.curve(lambda r: -1 / r, 0.45, 6, color="muted", width=style.CTRL, dash="dashed")
    b.caption = "along one ray"
