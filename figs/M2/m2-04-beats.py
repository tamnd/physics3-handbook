"""M2, Chapter 4, fig:cpl-beats. x1(t) and x2(t) of two pendulums of L = 1.00 m with the coupling ratio 0.05, from
x1 = 5 cm, x2 = 0 at rest (eq:cpl-beats): omega1 = sqrt(g/L) = 3.132 rad/s, omega2 = omega1 sqrt(1.1) = 3.285 rad/s,
T_b = 2 pi/(omega2 - omega1) = 41.0 s. The dashed curves are the envelopes +-A cos((omega2 - omega1) t/2) and
+-A sin((omega2 - omega1) t/2)."""

import math

import numpy as np

from _m2_04 import motion, pendulum_modes
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two graphs of displacement in centimetres against time from 0 to 60 seconds. Top, x 1: fast swings of 5 "
       "centimetres at the start, which shrink to zero near 20 seconds and grow back to 5 centimetres near 41 "
       "seconds, inside a dashed envelope. Bottom, x 2: no swing at the start, the largest swing near 20 seconds, "
       "and no swing again near 41 seconds. A double arrow on the top graph marks one beat period, from 0 to 41 "
       "seconds.")

W1, W2 = pendulum_modes(1.0, 0.05)
A = 5.0


@figure("m2-04-beats", size=(FULL, 3.2), alt=ALT)
def beats(c):
    c.view(0, 10.6, 0, 6.4)
    Tb = 2 * math.pi / (W2 - W1)
    t = np.linspace(0, 60, 3000)
    x1, x2 = motion(t, A, 0.0, W1, W2)
    h = (W2 - W1) / 2
    env = (A * np.abs(np.cos(h * t)), A * np.abs(np.sin(h * t)))
    for (y0, y1), x, e, name in (((3.5, 5.7), x1, env[0], "x_1"), ((0.4, 2.6), x2, env[1], "x_2")):
        f = ph.Frame(c, (0, 60), (-6.5, 6.5), box=(1.0, y0, 9.4, y1))
        f.axes("t", name, "s", "cm", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-5, 0, 5], xat=-6.5, grid=False,
               xticklabels=["", "10", "20", "30", "40", "50", "60"])
        f.curve((t, e), color="muted", width=0.5, dash="dashed")
        f.curve((t, -e), color="muted", width=0.5, dash="dashed")
        f.curve((t, x), color="ink", width=0.6)
        if name == "x_1":
            ph.dimension(c, f(0, 5.9), f(Tb, 5.9), r"T_\mathrm{b}")
