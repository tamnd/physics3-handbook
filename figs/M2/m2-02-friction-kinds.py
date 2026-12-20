"""M2, Chapter 2, fig:dmp-friction-kinds. One oscillator under three kinds of friction (_m2_02_friction).

T = 1 s (omega0 = 2 pi rad/s), released from rest at x0 = 1. Each loss is set so that the amplitude falls at 0.1 x0
per second at the start. (a) Dry friction, x_f = 0.024 x0: the turning points fall by 2 x_f each half swing, on the
line 1 - 0.096 t; the 21st turning point, at t = 10.5 s, is 0.008 x0 from the centre and the block stays there.
(b) Linear drag, gamma = 0.2 1/s: the envelope e^(-t/10). (c) Quadratic drag, kappa = 4 B omega0/(3 pi m) = 0.1
1/(x0 s), so B/m = 3 pi kappa/(4 omega0) = 0.0375 1/x0, integrated by RK4: the envelope 1/(1 + 0.1 t).
"""

import math

import numpy as np
from _m2_02 import from_rest
from _m2_02_friction import coulomb_motion, coulomb_turns, drag_motion, turning_points

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
XF = 0.024
GAM = 0.2
KAPPA = 0.1
B_M = 3 * math.pi * KAPPA / (4 * W0)
T1 = 12.0
TURNS = coulomb_turns(1.0, XF)
assert len(TURNS) == 22 and round(abs(TURNS[-1]), 3) == 0.008
assert abs(B_M - 0.0375) < 1e-12
tq, xq, _ = drag_motion(W0, 1.0, T1, 24000, b_m=B_M)
tt, aa = turning_points(tq, xq)
assert np.allclose(1 / aa[1:13], 1 + KAPPA * tt[1:13], rtol=0.01)

ALT = ("Three graphs of position against time from 0 to 12 seconds, each starting at x 0 and oscillating once a "
       "second. (a) Dry friction: the peaks lie on two straight dashed lines that meet the time axis at about 10 "
       "seconds, where the motion stops. (b) Linear drag: the peaks lie on two dashed exponential curves, and at 12 "
       "seconds the swing is still about 0.3 of x 0. (c) Quadratic drag: the peaks fall fast at first and then "
       "more and more slowly, and at 12 seconds the swing is still about 0.45 of x 0.")


def panel(c, t, x, env, t_env, caption):
    f = ph.Frame(c, (0, T1), (-1.1, 1.1), box=(0, -0.9, 2.3, 0.9))
    f.axes("t", r"x/x_0", "s", "", xticks=[0, 4, 8, 12], yticks=[-1, 0, 1], xat=0, over=0.12)
    for s in (1, -1):
        f.curve(lambda u, s=s: s * env(u), 0, t_env, color="muted", width=style.CONSTR, dash="dashed")
    f.curve((t, x), color="accent", width=style.CTRL)
    c.caption = caption


@figure("m2-02-friction-kinds", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def friction_kinds(a, b, c):
    t = np.linspace(0, T1, 1800)
    xd, _ = coulomb_motion(t, 1.0, XF, W0)
    panel(a, t, xd, lambda u: 1 - 4 * XF * u, 1 / (4 * XF), "dry friction")
    panel(b, t, from_rest(t, W0, GAM), lambda u: math.exp(-GAM * u / 2), T1, "linear drag")
    panel(c, tq[::12], xq[::12], lambda u: 1 / (1 + KAPPA * u), T1, "quadratic drag")
