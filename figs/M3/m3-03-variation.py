"""M3, Chapter 3, fig:act-variation. A path and a bent path with fixed ends, drawn, not computed from a system: the
path q(t) = 1.9 + 0.9 s - 0.5 s^2 in units of the drawing, with s = (t - t_1)/(t_2 - t_1), and the bend eta(s) =
sin(pi s)(1 + 0.6 cos(pi s)), which is zero at both ends. The bent path is q + 0.45 eta; below, the bend 0.7 eta."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

X1, X2 = 0.5, 3.7
SS = np.linspace(0, 1, 201)
XS = X1 + (X2 - X1) * SS
Q = 1.9 + 0.9 * SS - 0.5 * SS ** 2
ETA = np.sin(math.pi * SS) * (1 + 0.6 * np.cos(math.pi * SS))
assert abs(ETA[0]) < 1e-12 and abs(ETA[-1]) < 1e-12 and ETA.min() >= 0
ALT = ("Two sets of axes, one above the other, with time to the right. Above, a black curve q of t and a grey curve q "
       "plus epsilon eta run between the same two end dots, the grey one bulging above the black one. Below, the "
       "bend eta of t is a hump that starts at zero at t 1 and ends at zero at t 2. Dashed lines join the ends of "
       "the two drawings.")


@figure("m3-03-variation", size=(0.75 * FULL, 2.6), alt=ALT)
def variation(c):
    for y0, top, name in ((1.35, 3.3, "q"), (0.0, 0.95, r"\eta")):
        c.path([(0, y0), (4.2, y0)], color="ink", width=style.AXIS, arrow="->")
        c.path([(0, y0 - (0.25 if y0 == 0 else 0)), (0, top)], color="ink", width=style.AXIS, arrow="->")
        c.label((4.2, y0), "t", pos="right", gap=3)
        c.label((0, top), name, pos="right", gap=4)
    c.path(np.stack([XS, Q + 0.45 * ETA], axis=1), color="muted", width=style.CTRL)
    c.path(np.stack([XS, Q], axis=1), color="ink", width=style.VECTOR)
    c.path(np.stack([XS, 0.7 * ETA], axis=1), color="accent", width=style.VECTOR)
    for x, q in ((X1, Q[0]), (X2, Q[-1])):
        c.point((x, q), color="ink", r=2.0)
        c.path([(x, q), (x, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
    c.label((X1, 0.0), "t_1", pos="below", gap=3)
    c.label((X2, 0.0), "t_2", pos="below", gap=3)
    c.label((XS[150], Q[150]), "q(t)", pos="below right", gap=2)
    c.label((XS[70], Q[70] + 0.45 * ETA[70]), r"q(t) + \varepsilon\eta(t)", pos="above left", gap=2,
            color="mutedtext")
    c.label((XS[120], 0.7 * ETA[120]), r"\eta(t)", pos="above right", gap=2, color="accent")
