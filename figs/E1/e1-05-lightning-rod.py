"""E1, Chapter 5, fig:cap-lightning-rod. A grounded rod of radius 0.03 and height 1, with a round top, stands on
flat ground under a uniform field E0 = 1 that points up (the base of the cloud is negative, the ground positive).
The potential is -E0 z plus the potential of rings of charge inside the rod and their images below the ground
(_e1_05.Rings with images=True), chosen so that the rod and the ground have V = 0. The field lines are traced back
against E from evenly spaced points at the top of the picture, so far from the rod they are evenly spaced; near the
rod they bend toward it and crowd at its tip. The equipotentials are the levels -0.25, -0.5, ..., -2 of V."""

import math

import numpy as np
from _e1_05 import Rings, draw_line, grid_contours, trace

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("Flat ground with a thin vertical rod standing on it, under the negative base of a cloud at the top. Field "
       "lines come up from the ground and go straight up to the cloud far from the rod. Near the rod they bend "
       "toward it, and many of them end on its tip. Dashed grey equipotentials run flat and evenly spaced far from "
       "the rod; near the rod they bend up over it, and they are crowded together directly above the tip.")

RHO, HGT = 0.03, 1.0             # the radius and the height of the rod
BOX = (-1.6, 1.6, 0.0, 2.2)


def surface(n=300):
    """The outline of the rod (z, r), from the top of the round end down the side to the ground."""
    pts = [(HGT - RHO + RHO * math.cos(t), RHO * math.sin(t)) for t in np.linspace(0, math.pi / 2, n // 3)]
    pts += [(z, RHO) for z in np.linspace(HGT - RHO, 0.012, n)[1:]]
    return np.array(pts)


def spacing(z, r):
    return 0.012 if z > HGT - 4 * RHO else 0.025


def on_rod(x, z):
    return abs(x) < RHO * 1.05 and z < HGT + 0.01 if z < HGT - RHO else math.hypot(x, z - HGT + RHO) < RHO * 1.05


@figure("e1-05-lightning-rod", size=(WIDE, 2.9), alt=ALT)
def lightning_rod(c):
    c.view(BOX[0], BOX[1], -0.3, BOX[3] + 0.4)
    # the outline runs from the tip down; reversed it runs up the side and over the top, inside on the right
    rod = Rings(surface()[::-1], spacing, depth=1.0, images=True).solve(lambda z, r: z)

    def field(x, y):
        ez, er = rod.field(y, x)
        return (er if x >= 0 else -er), ez + 1.0

    for x in np.linspace(-1.5, 1.5, 21):
        pts = trace(field, (x if x != 0 else 1e-3, BOX[3]), -1.0, BOX, h=0.02, nmax=600,
                    stop=lambda x, z: on_rod(x, z) or z < 0.005)
        draw_line(c, pts[::-1], head=0.55)

    xs = np.linspace(BOX[0], BOX[1], 241)
    zs = np.linspace(BOX[2], BOX[3], 241)
    xx, zz = np.meshgrid(xs, zs)
    v = -zz.ravel() + rod.v(zz.ravel(), xx.ravel())
    v = v.reshape(xx.shape)
    v[(np.abs(xx) < RHO) & (zz < HGT)] = 0.0
    for level in np.arange(-0.25, -2.01, -0.25):
        for piece in grid_contours(v, xs, zs, level):
            c.path(piece, color="muted", width=0.6, dash="dashed")

    arc = [(RHO * math.cos(t), HGT - RHO + RHO * math.sin(t)) for t in np.linspace(math.pi, 0, 24)]
    c.polygon([(-RHO, 0.0)] + arc + [(RHO, 0.0)], fill="muted", color="ink", width=0.8)
    ph.ground(c, BOX[0], BOX[1], 0.0)
    for x in np.linspace(-1.4, 1.4, 11):
        c.label((x, BOX[3] + 0.2), "-", pos="center", gap=0)
    c.path([(BOX[0], BOX[3] + 0.08), (BOX[1], BOX[3] + 0.08)], color="muted", width=0.6)
    c.text((BOX[1] - 0.05, BOX[3] + 0.33), "cloud", pos="left")
    c.text((0.07, 0.12), "rod", pos="right")
