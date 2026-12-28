"""M3, Chapter 3, fig:act-opening. A ball thrown 4.0 m from one hand to another in 1.0 s, computed from
@eq:projectile-position, not filmed. The ink arc is the true path z = (g/2) t (T - t) with x = v_x t, which rises
1.23 m. The grey curves are other paths between the same hands at the same times: z_a for a = 0, 0.5 and 1.5, and the
true path bent by 0.35 sin(2 pi t/T) and by -0.3 sin(3 pi t/T). The ball is drawn on the true path at t = 0.3 s."""

import math

import numpy as np

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, k.T, 201)
XS = k.VX * TS
TRUE = np.array([k.z_true(t) for t in TS])
OTHERS = [0.0 * TRUE, 0.5 * TRUE, 1.5 * TRUE, TRUE + 0.35 * np.sin(2 * math.pi * TS / k.T),
          TRUE - 0.3 * np.sin(3 * math.pi * TS / k.T)]
assert abs(TRUE.max() - 1.226) < 1e-3 and abs(XS[-1] - 4.0) < 1e-12
ALT = ("Two stick figures stand 4 metres apart, each with a hand held out at the same height. Between the hands run "
       "several curves: a straight line, a low arc, a high arc and two wavy paths, all in grey. One arc, drawn in "
       "black, rises a little over a metre between the hands, and a ball sits on it near the left hand.")


@figure("m3-03-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    c.view(-1.0, 5.0, -1.75, 2.05)
    feet = k.hands_person(c, (0.0, 0.0), 1)
    k.hands_person(c, (k.D, 0.0), -1)
    ph.ground(c, -0.9, 4.9, feet[1])
    for zs in OTHERS:
        c.path(np.stack([XS, zs], axis=1), color="muted", width=style.CTRL)
    c.path(np.stack([XS, TRUE], axis=1), color="ink", width=style.VECTOR)
    t = 0.3
    c.circle((k.VX * t, k.z_true(t)), 0.09, color="ink", width=style.CTRL, fill="white")
    ph.dimension(c, (0.0, -0.9), (k.D, -0.9), r"4.0\,\mathrm{m}")
    c.label((0.0, 0.0), r"t = 0", pos="below right", gap=3)
    c.label((k.D, 0.0), r"t = 1.0\,\mathrm{s}", pos="below left", gap=3)
