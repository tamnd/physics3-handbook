"""E3, Chapter 5, fig:pol-wavelets. Huygens wavelets in calcite (n_o = 1.65834, n_e = 1.48613, N_O and N_E of _e3_05),
to scale, in a plane that holds the optic axis (horizontal). After the same time the ordinary wavelet is a circle of
radius c/n_o and the extraordinary one an ellipse with the semi-axis c/n_o along the optic axis and c/n_e across it,
outside the circle since n_e < n_o. With c/n_o = 2 units, c/n_e = 2.232 units.
A plane wavefront with wave vector k at theta = 45 degrees to the axis touches the ellipse x^2/a^2 + y^2/b^2 = 1 at
Q = (a^2, b^2)/sqrt(a^2 + b^2) (the normal there is along k), so the ray O -> Q makes theta + rho with the axis, with
tan(theta + rho) = (n_o/n_e)^2 tan(theta): rho = 6.23 degrees (asserted, and against walk_off of _e3_05).
The ray is farther from the optic axis than k.
"""

import math

import numpy as np

from _e3_05 import N_E, N_O, RHO, W, unit
from phb.figlib import figure, style

A = 2.0                       # c/n_o along the optic axis
B = A * N_O / N_E             # c/n_e across it
THETA = 45.0
K = unit(THETA)
Q = np.array([A * A, B * B]) / math.hypot(A, B)
assert abs(Q[0] ** 2 / A ** 2 + Q[1] ** 2 / B ** 2 - 1) < 1e-12                   # Q is on the ellipse
_n = np.array([Q[0] / A ** 2, Q[1] / B ** 2])
assert abs(math.degrees(math.atan2(_n[1], _n[0])) - THETA) < 1e-9                # the normal at Q is along k
RAY = math.degrees(math.atan2(Q[1], Q[0]))
assert abs(math.tan(math.radians(RAY)) - (N_O / N_E) ** 2 * math.tan(math.radians(THETA))) < 1e-12
assert abs(RAY - THETA - RHO) < 1e-9 and round(RAY - THETA, 2) == 6.23
assert B > A
F = float(Q @ K) * K          # the foot of k on the wavefront
T = unit(THETA + 90)          # along the wavefront

ALT = ("Wavelets from one point in calcite after the same time. A horizontal dashed line is the optic axis. The "
       "ordinary wavelet, o, is a circle of radius c over n o. The extraordinary wavelet, e, is an ellipse that "
       "touches the circle where the optic axis meets it and lies outside it elsewhere, reaching c over n e at a "
       "right angle to the axis. A straight wavefront touches the ellipse at the point Q; its wave vector k is at "
       "the angle theta of 45 degrees to the optic axis. The ray from the centre to Q makes a small angle rho with k, "
       "about 6 degrees, on the side away from the optic axis.")


@figure("e3-05-wavelets", size=(W(0.8), 3.0), alt=ALT)
def wavelets(c):
    o = np.zeros(2)
    c.segment((-2.2, 0), (2.4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text((2.4, 0), "optic axis", pos="right", gap=3.0)
    t = np.linspace(0, 2 * math.pi, 361)
    c.circle(o, A, color="ink", width=style.VECTOR)
    c.curve(np.stack([A * np.cos(t), B * np.sin(t)], axis=1), closed=True)
    c.label(A * unit(122), "o", pos=122 + 180, gap=2.5)
    c.label(np.array([A * math.cos(math.radians(122)), B * math.sin(math.radians(122))]), "e", pos=122,
            color="accent", gap=2.5)
    # the wavefront through Q at a right angle to k, k to its foot, and the ray to Q
    w0, w1 = Q - 1.15 * T, Q + 1.25 * T
    c.segment(w0, w1, color="ink", width=style.VECTOR)
    c.text(w1, "wavefront", pos="left", gap=3.0)
    c.arrow(o, F, color="ink", width=style.VECTOR)
    c.right_angle(F, o, w1)
    c.label(0.72 * F, r"\mathbf{k}", pos=THETA - 90, gap=3.0)
    c.arrow(o, Q, color="accent", width=style.VECTOR)
    c.point(Q, r=2.2, color="accent")
    c.label(Q, "Q", pos=RAY, gap=3.5)
    # the angles
    c.arc(o, 0.6, 0, THETA, color="ink", width=style.CTRL)
    c.label(0.6 * unit(THETA / 2), r"\theta", pos=THETA / 2, gap=2.5)
    c.arc(o, 1.5, THETA, RAY, color="ink", width=style.CTRL)
    c.label(1.5 * unit(RAY + 1.5), r"\rho", pos="left", gap=2.0)
    # the two radii: of the circle, and of the ellipse at a right angle to the axis
    c.arrow(o, A * unit(232), color="muted", width=style.CTRL)
    c.label(0.55 * A * unit(232), r"c/n_\mathrm{o}", pos=232 - 90, gap=2.5)
    c.arrow(o, (0, -B), color="muted", width=style.CTRL)
    c.label((0, -0.55 * B), r"c/n_\mathrm{e}", pos="right", gap=2.5)
