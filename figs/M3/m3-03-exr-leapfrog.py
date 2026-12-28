"""M3, Chapter 3, fig:act-exr-leapfrog. An oscillator with omega_0 = pi rad/s, a period of 2 s, let go from rest at
x = 1 (dashed), and the leapfrog with steps of 0.5 s (exr:act-leapfrog-period): the dots x_k from the rule, which lie
on cos(Omega t) with sin(Omega Dt/2) = omega_0 Dt/2 (ink), a period of 1.739 s."""

import math

import numpy as np

import _m3_03 as k
import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DT = 0.5
OMEGA = 2 / DT * math.asin(k.W0 * DT / 2)
TK, XK, _ = kb.leapfrog(h=DT, tend=4.0, x0=1.0)
assert np.allclose(XK, np.cos(OMEGA * TK)) and abs(2 * math.pi / OMEGA - kb.leapfrog_period(DT)) < 1e-12
ALT = ("A graph of the place over the release, from minus 1 to 1, against the time from 0 to 4 seconds. A dashed cosine swings with "
       "a period of 2 seconds. Dots every half second lie on a solid cosine that swings a little faster, so that "
       "the dots run ahead of the dashed curve more and more.")


@figure("m3-03-exr-leapfrog", size=(0.7 * FULL, 2.2), alt=ALT)
def leapfrog(c):
    f = ph.Frame(c, (0, 4), (-1.2, 1.2), box=(0, 0, 3.6, 2.0))
    f.axes("t", r"x/x_0", xunit="s", xticks=[0, 1, 2, 3, 4], yticks=[-1, 0, 1], xat=-1.2)
    c.segment(f(0, 0), f(4, 0), color="ink", width=style.CTRL)
    f.curve(lambda t: math.cos(k.W0 * t), 0, 4, color="muted", width=style.CTRL, dash="dashed")
    f.curve(lambda t: math.cos(OMEGA * t), 0, 4, color="ink", width=style.VECTOR)
    for t, x in zip(TK, XK):
        f.point(t, x, color="ink", r=2.0)
