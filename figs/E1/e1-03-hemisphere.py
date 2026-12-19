"""E1, Chapter 3, fig:gau-hemisphere. A hemisphere of radius R in a uniform field E along its axis (the example
ex:gau-hemisphere). The flux through the curved surface, summed over 120 x 480 small patches E . n dA, is pi R^2 E
(assert), the flux through the flat disc that closes it: every field line that crosses the disc also crosses the
dome."""

import math

import numpy as np
from _e1_03 import circle3, draw3

from phb.figlib import WIDE, figure, style

NT, NP = 120, 480
th = (np.arange(NT) + 0.5) * (math.pi / 2) / NT
dth, dph = (math.pi / 2) / NT, 2 * math.pi / NP
SUM = float((np.cos(th) * np.sin(th) * dth * dph).sum() * NP)      # E = z-hat, R = 1: E.n dA = cos(th) sin(th) dth dph
assert abs(SUM - math.pi) < 1e-4

ALT = ("A hemisphere of radius R, its dome up, in a uniform field E that points up along its axis. Vertical field "
       "lines enter through the flat disc at the bottom and leave through the dome. Every line that crosses the "
       "disc also crosses the dome, so both have the flux pi R squared E.")


@figure("e1-03-hemisphere", size=(WIDE, 2.5), view=(-60, 18), alt=ALT)
def hemi(c):
    o = np.zeros(3)
    for k in range(6):
        ph = math.pi * k / 6
        t = np.linspace(0, math.pi, 90)
        pts = np.stack([np.cos(t) * math.cos(ph), np.cos(t) * math.sin(ph), np.sin(t)], axis=1)
        draw3(c, pts, (0, 0, 0.0), color="muted", width=style.CONSTR, back="hidden")
    for th0 in (30, 60):
        r = math.sin(math.radians(th0))
        z = math.cos(math.radians(th0))
        draw3(c, circle3((0, 0, z), r, (0, 0, 1)), (0, 0, z), color="muted", width=style.CONSTR)
    draw3(c, circle3(o, 1.0, (0, 0, 1)), o, color="ink", width=style.VECTOR)
    t = np.linspace(0, math.pi, 120)
    side = c.camera.right
    dome = np.array([c.P(math.cos(a) * side + math.sin(a) * np.array([0, 0, 1.0])) for a in t])
    c.path(dome, color="accent", width=style.CURVE)
    for x, y in ((-0.55, -0.3), (0.0, 0.0), (0.5, 0.35), (-0.2, 0.6), (0.3, -0.6), (0.7, -0.2), (-0.65, 0.35)):
        zs = math.sqrt(max(0.0, 1 - x * x - y * y))
        c.path([(x, y, -0.75), (x, y, 0.0)], color="ink", width=style.CTRL)
        c.path([(x, y, 0.0), (x, y, zs)], color="ink", width=style.CTRL, dash="hidden")
        c.path([(x, y, zs), (x, y, 1.55)], color="ink", width=style.CTRL, arrow="->")
    c.label((0.5, 0.35, 1.55), r"\mathbf{E}", pos="right")
    c.path([o, -side], color="ink", width=style.CTRL)
    c.label(-0.5 * side, "R", pos="below")
    c.label(c.P((0, 0, 1.0)) + np.array([0.75, 0.25]), r"\Phi_E = \pi R^2 E", pos="right", color="accent")
