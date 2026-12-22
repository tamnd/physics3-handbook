"""F4, Chapter 2, fig:ctr-response. The poles and the two parts of the response of a damped oscillator.

(a) The plane of a complex omega/omega_0. The poles of chi = 1/(m(omega_0^2 - omega^2 + 2 i gamma omega)) for
gamma = 0.2 omega_0 are at +-0.979796 + 0.2 i (dots, asserted). As gamma grows from 0 to omega_0 they climb the circle
|omega| = omega_0 from +-1 to i, since omega_d^2 + gamma^2 = omega_0^2; as gamma grows on to 2 omega_0 they part
along the imaginary axis, to i(2 - sqrt 3) = 0.268 i and i(2 + sqrt 3) = 3.732 i (asserted). The paths are ink, with
arrows in the direction of growing gamma; the lower half plane, where chi is analytic, is shaded. (b) m omega_0^2
chi' (ink) and m omega_0^2 chi'' (accent) of eq:ctr-oscillator-parts against omega/omega_0 from 0 to 3, for
gamma = 0.2 omega_0: chi'' is 2.5 at omega = omega_0 and peaks at 2.525 at 0.98 omega_0, and chi' has its largest
value 1/(4(gamma/omega_0)(1 - gamma/omega_0)) = 1.5625 near 0.78 omega_0 and its smallest -1/(4(gamma/omega_0)(1 +
gamma/omega_0)) = -1.0417 near 1.18 omega_0 (asserted).
"""

import math

import numpy as np
from _f4_01 import xy, zaxes
from _f4_02 import along, circle_pts

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 0.2
WD = math.sqrt(1 - G * G)
POLES = [WD + 1j * G, -WD + 1j * G]
for p in POLES:
    assert abs(1 - p * p + 2j * G * p) < 1e-12 and abs(abs(p) - 1) < 1e-12
assert round(WD, 6) == 0.979796
LO, HI = 2 - math.sqrt(3), 2 + math.sqrt(3)
for p in (1j * LO, 1j * HI):
    assert abs(1 - p * p + 2j * 2.0 * p) < 1e-12
assert round(LO, 3) == 0.268 and round(HI, 3) == 3.732

W = np.linspace(0.0, 3.0, 3001)
D = (1 - W * W) ** 2 + 4 * G * G * W * W
C1 = (1 - W * W) / D
C2 = 2 * G * W / D
assert abs(C2[1000] - 2.5) < 1e-9 and round(float(C2.max()), 3) == 2.525 and abs(W[C2.argmax()] - 0.98) < 0.005
assert abs(C1.max() - 1 / (4 * G * (1 - G))) < 1e-4 and abs(W[C1.argmax()] - 0.78) < 0.01
assert abs(C1.min() + 1 / (4 * G * (1 + G))) < 1e-4 and abs(W[C1.argmin()] - 1.18) < 0.01

ALT = ("(a) The plane of a complex frequency, with the lower half shaded. Two dots sit a little above the real axis, "
       "near minus 1 and plus 1. Two quarter circles of radius 1 rise from minus 1 and plus 1 to meet at i on the "
       "imaginary axis, with arrows upward; from there two arrows run along the imaginary axis, one down toward 0.27 "
       "and one up toward 3.7. (b) A graph against the frequency from 0 to 3 times the natural frequency. The "
       "coloured curve is near zero except for a peak of about 2.5 at 1. The dark curve starts at 1, rises to about "
       "1.56 a little below 1, swings through zero at 1 down to about minus 1.04 a little above it, and then climbs "
       "back toward zero.")


@figure("f4-02-response", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def response(a, b):
    a.view(-1.75, 1.95, -1.05, 4.35)
    a.region([(-1.55, 0.0), (1.55, 0.0), (1.55, -0.9), (-1.55, -0.9)], color="muted", k=0.8)
    zaxes(a, -1.55, 1.55, -0.9, 4.1, xticks=[-1, 1], yticks=[2, 3], names=("", ""))
    a.label((1.75, 0.0), "\\mathrm{Re}\\,\\omega/\\omega_0", pos="below left", gap=4)
    a.label((0.0, 4.25), "\\mathrm{Im}\\,\\omega/\\omega_0", pos="right", gap=4)
    for s in (1, -1):
        arc = circle_pts(0, 1.0, 0.0, math.pi / 2, 200) if s > 0 else circle_pts(0, 1.0, math.pi, math.pi / 2, 200)
        a.path(xy(arc), color="ink", width=style.CURVE)
        along(a, xy(arc), 0.55, width=style.CURVE)
    up = np.array([[0.0, 1.0 + t * (HI - 1)] for t in np.linspace(0, 1, 100)])
    down = np.array([[0.0, 1.0 - t * (1 - LO)] for t in np.linspace(0, 1, 100)])
    a.path(up, color="ink", width=style.CURVE)
    along(a, up, 0.7, width=style.CURVE)
    along(a, down, 0.7, width=style.CURVE)
    for p in POLES:
        a.point((p.real, p.imag), r=2.0)
    a.caption = "the poles as $\\gamma$ grows"

    f = ph.Frame(b, (0, 3), (-1.5, 2.6), box=(0, 0, 2.6, 2.0))
    f.axes("\\omega/\\omega_0", "", xticks=[0, 1, 2, 3], yticks=[-1, 0, 1, 2], grid=False, xat=-1.5)
    b.path([f(0, 0), f(3, 0)], color="light", width=style.GRID)
    f.curve((W, C1), color="ink", width=style.CURVE)
    f.curve((W, C2), color="accent", width=style.CURVE)
    b.caption = "$\\chi'$ and $\\chi''$"
