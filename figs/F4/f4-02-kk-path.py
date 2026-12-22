"""F4, Chapter 2, fig:ctr-kk-path. The path of the Kramers-Kronig relations.

The plane of a complex omega' in units of omega_0. The path (accent, with arrows, clockwise) runs along the real axis
from -R to R with R = 2, stepping round the point omega = 0.4 (hollow) on a half circle of radius epsilon = 0.25
below it, and comes back on the half circle of radius R through the lower half plane. The poles of chi for
gamma = 0.3 omega_0, at +-0.953939 + 0.3 i (dots, asserted), lie above the axis, outside the path. The enclosed
region, where chi(omega')/(omega' - omega) is analytic, is shaded.
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts

from phb.figlib import WIDE, figure, style

GS = 0.3
WDS = math.sqrt(1 - GS * GS)
POLES = [WDS + 1j * GS, -WDS + 1j * GS]
for p in POLES:
    assert abs(1 - p * p + 2j * GS * p) < 1e-12 and p.imag > 0
assert round(WDS, 6) == 0.953939
R, W, EPS = 2.0, 0.4, 0.25

LOOP = np.concatenate([
    np.linspace(-R, W - EPS, 100),
    circle_pts(W, EPS, math.pi, 2 * math.pi, 60)[1:],
    np.linspace(W + EPS, R, 40)[1:],
    circle_pts(0, R, 0.0, -math.pi, 200)[1:],
])
assert np.all(LOOP.imag <= 1e-12)

ALT = ("The plane of a complex frequency. A coloured closed path runs along the real axis from minus R to R, "
       "dipping under a hollow point marked omega on a small half circle, and returns by a large half circle below "
       "the axis; arrows show that it runs clockwise. The region inside is shaded. Two dots, the poles, lie a "
       "little above the real axis, outside the path.")


@figure("f4-02-kk-path", size=(WIDE, 2.1), alt=ALT)
def kk_path(a):
    a.view(-2.75, 2.95, -2.3, 1.3)
    a.region(xy(LOOP), color="muted", k=0.8)
    zaxes(a, -2.45, 2.45, -2.2, 1.15, xticks=[], yticks=[], names=("", ""))
    a.label((2.75, 0.0), "\\mathrm{Re}\\,\\omega'", pos="below left", gap=4)
    a.label((0.0, 1.2), "\\mathrm{Im}\\,\\omega'", pos="right", gap=4)
    a.path(xy(LOOP), color="accent", width=style.CURVE, closed=True)
    along(a, xy(LOOP), 0.15, color="accent", width=style.CURVE)
    along(a, xy(LOOP), 0.36, color="accent", width=style.CURVE)
    along(a, xy(LOOP), 0.75, color="accent", width=style.CURVE)
    a.point((W, 0.0), "\\omega", pos="above", r=1.8, hollow=True)
    for p in POLES:
        a.point((p.real, p.imag), r=2.0)
    a.label((-R, 0.0), "-R", pos="above left", gap=2)
    a.label((R, 0.0), "R", pos="above right", gap=2)
