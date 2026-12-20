"""M2, Chapter 11, fig:wsp-membrane-modes. Two modes of a membrane in space at the moment of largest displacement:
(a) the mode (2, 1) of the rectangle 0.40 m by 0.30 m, z = A sin(2 pi x/L_x) sin(pi y/L_y); (b) the mode (1, 1) of a
circle of radius R, z = A J_1(j_11 r/R) cos(theta), one nodal diameter and the rim. The parts above the rest plane
are tinted red, those below grey; the displacement is drawn large. The moving figure lets the reader pick (m, n)
for either shape and watch the mode swing as cos(omega t)."""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib.space import Camera

from _m2_11d import ZEROS, bessel_j, disc_quads, rect_quads, surface

LX, LY = 0.40, 0.30
J11 = ZEROS[(1, 1)]
PHI = math.radians(-30)        # the nodal diameter at 60 degrees, so that it does not lie along the view
J1MAX = float(max(bessel_j(1, np.linspace(0, J11, 400))))        # 0.5819 at x = 1.841

ALT = ("Two membranes drawn in space at the moment of largest displacement. Left: a rectangle in the mode (2, 1). "
       "One half bulges up and is tinted red, the other half dips down and is grey, and the line between them, across "
       "the middle of the long side, stays still. Right: a circular membrane in the mode (1, 1). One half bulges up "
       "and the other dips down, and the diameter between them stays still.")


@figure("m2-11-membrane-modes", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def modes(a, b):
    cam = Camera(azimuth=-60, elevation=32, target=(LX / 2, LY / 2, 0))

    def fr(x, y):
        return 0.10 * math.sin(2 * math.pi * x / LX) * math.sin(math.pi * y / LY)
    quads, zs = rect_quads(fr, LX, LY, 32, 24)
    a.path(cam.project(np.array([(0, 0, 0), (LX, 0, 0), (LX, LY, 0), (0, LY, 0)])), closed=True, color="muted",
           width=0.5, layer=0)
    surface(a, cam, quads, zs)
    a.path(cam.project(np.array([(0, 0, 0), (LX, 0, 0), (LX, LY, 0)])), color="ink", width=0.8)
    a.caption = "rectangle, $(2, 1)$"
    cam2 = Camera(azimuth=-60, elevation=28, target=(0, 0, 0))

    def fc(r, t):
        return 0.28 / J1MAX * float(bessel_j(1, J11 * r)) * math.cos(t - PHI)
    quads, zs = disc_quads(fc, 1.0, 14, 56)
    surface(b, cam2, quads, zs)
    ts = np.linspace(0, 2 * math.pi, 160)
    b.path(cam2.project(np.array([(math.cos(t), math.sin(t), 0) for t in ts])), color="muted", width=0.5)
    ts = np.linspace(math.radians(210), math.radians(390), 80)       # the front half of the rim, nearest the eye
    b.path(cam2.project(np.array([(math.cos(t), math.sin(t), 0) for t in ts])), color="ink", width=0.8)
    b.caption = "circle, $(1, 1)$"
