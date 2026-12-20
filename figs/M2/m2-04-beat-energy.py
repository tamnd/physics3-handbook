"""M2, Chapter 4, fig:cpl-beat-energy. The energies of the two pendulums of fig:cpl-beats (L = 1.00 m, eps = 0.05,
x1 = 5 cm at the start) over two beat periods, as fractions of the total energy E = (k + k_c) A^2/2. E_n is the
kinetic energy of pendulum n and the potential energy of its own swing, m v_n^2/2 + k x_n^2/2, with k = mg/L. The
dashed line E1 + E2 falls short of 1 by the energy of the coupling spring, k_c (x1 - x2)^2/2, at most k_c/(k + k_c)
= 4.8 percent here."""

import math

import numpy as np

from _m2_04 import G, motion, pendulum_modes, velocity
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the energies of the two pendulums, as fractions of the total from 0 to 1, against time over two "
       "beat periods, about 82 seconds. The energy of pendulum 1 starts at nearly 1, falls to zero at half a beat "
       "period and rises again. The energy of pendulum 2 starts at zero and rises to nearly 1 at half a beat "
       "period. A dashed line, their sum, stays between 0.95 and 1.")

EPS = 0.05
W1, W2 = pendulum_modes(1.0, EPS)


@figure("m2-04-beat-energy", size=(FULL, 2.4), alt=ALT)
def beat_energy(c):
    c.view(0, 10.6, 0, 4.8)
    Tb = 2 * math.pi / (W2 - W1)
    m, k = 1.0, G / 1.0
    kc = EPS * k
    A = 0.05
    t = np.linspace(0, 2 * Tb, 4000)
    x1, x2 = motion(t, A, 0.0, W1, W2)
    v1, v2 = velocity(t, A, 0.0, W1, W2)
    E = 0.5 * (k + kc) * A * A
    e1 = (0.5 * m * v1 ** 2 + 0.5 * k * x1 ** 2) / E
    e2 = (0.5 * m * v2 ** 2 + 0.5 * k * x2 ** 2) / E
    f = ph.Frame(c, (0, 85), (0, 1.1), box=(1.2, 0.5, 8.6, 4.2))
    f.axes("t", r"E_1/E,\ E_2/E", "s", "", xticks=[0, 20, 40, 60, 80], yticks=[0, 0.5, 1], grid=False,
           yticklabels=["0", "0.5", "1"])
    f.curve((t, e1 + e2), color="muted", width=0.8, dash="dashed")
    f.curve((t, e1), color="accent", width=1.1)
    f.curve((t, e2), color="ink", width=1.1)
    c.label(f(Tb / 2, 0.0), "E_1/E", pos="above", color="accent")
    c.label(f(Tb / 2, 0.93), "E_2/E", pos="below", color="ink")
    c.label(f(85, 1.0), r"(E_1 + E_2)/E", pos="right", color="mutedtext")
    for n in (1, 2):
        c.path([f(n * Tb, 0), f(n * Tb, 1.05)], color="muted", width=0.4, dash="dotted")
        c.label(f(n * Tb, 1.05), rf"{'' if n == 1 else '2'}T_\mathrm{{b}}", pos="above")
