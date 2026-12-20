"""M2, Chapter 7, fig:trw-join-pulses. A pulse at the join of a string of 1 g/m and a string of 4 g/m at 10 N.

Z1 = 0.100 kg/s and Z2 = 0.200 kg/s (ex:trw-join, sims/M2/join), so R = -1/3 and T = 2/3, and the waves on the
heavy string are half as fast (100 and 50 m/s). (a) Before: the incident pulse moves toward the join. (b) After: the
reflected pulse, upside down and a third of the height, and the transmitted pulse, two thirds of the height and half
as wide. Drawn from _m2_07.join.
"""

import numpy as np

from _m2_07 import R12, T12, V1, V2, Z1, Z2, join

from phb.figlib import FULL, figure, style

ALT = ("Two rows. Top, before: a light string on the left and a heavier string on the right meet at a knot. An "
       "upward pulse of height 1 on the light string moves right toward the knot. Bottom, after: on the light string "
       "a pulse upside down, a third as high, moves left; on the heavy string a pulse two thirds as high and half as "
       "wide moves right.")

H, W, ROW = 0.55, 0.007, 1.25          # height in the drawing; duration of the pulse in s; rows apart
XL, XR = -2.6, 2.6                     # m


def p(s):
    return np.exp(-(s / W) ** 2)


@figure("m2-07-join-pulses", size=(FULL, 2.7), alt=ALT)
def join_pulses(c):
    xs = np.concatenate([np.linspace(XL, -1e-6, 700), np.linspace(1e-6, XR, 700)])
    left = xs < 0
    for row, t in enumerate((-0.014, 0.016)):
        y0 = -row * ROW
        ys = y0 + H * join(xs, t, Z1, Z2, V1, V2, p=p)
        c.path(list(zip(xs[left], ys[left])), color="ink", width=1.0)
        c.path(list(zip(xs[~left], ys[~left])), color="ink", width=2.0)
        c.point((0, y0 + H * float(join(np.array([0.0]), t, Z1, Z2, V1, V2, p=p)[0])), r=2.2, color="accent")
        c.label((XL - 0.05, y0 + 0.1), "(a)" if row == 0 else "(b)", pos="left", math=False)
    xi = V1 * -0.014
    c.text((xi, H + 0.05), "incident", pos="above")
    c.arrow((xi + 0.55, H), (xi + 0.95, H))
    c.label((-1.3, -0.12), "\\mu_1,\\ Z_1", pos="below")
    c.label((1.3, -0.12), "\\mu_2,\\ Z_2", pos="below")
    y1 = -ROW
    xr, xt = -V1 * 0.016, V2 * 0.016
    c.text((xr, y1 + H * R12 - 0.05), "reflected", pos="below")
    c.arrow((xr - 0.45, y1 + H * R12), (xr - 0.85, y1 + H * R12))
    c.text((xt, y1 + H * T12 + 0.05), "transmitted", pos="above")
    c.arrow((xt + 0.35, y1 + H * T12), (xt + 0.75, y1 + H * T12))
