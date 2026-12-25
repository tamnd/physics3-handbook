"""M3, Chapter 2, fig:lag-bolt-friction. The ideal double pendulum of rulers of 0.30 m with friction in the bolt,
F = (1/2) c (w_1 - w_2)^2, from the equations of ex:lag-bolt-friction with c/(m l^2) = 0.146 per second
(_m3_02b.friction_run). Both rulers start at rest, theta_1 = 0 and theta_2 = 10 degrees: the two modes with equal
and opposite amplitudes 2.84 degrees in theta_1. By the formula of the example the fast mode loses its energy at
Gamma_2 = 13.66 c/(m l^2) = 2.0 per second and the slow one at Gamma_1 = 0.0538 c/(m l^2) = 0.008 per second. After
three seconds the run is the slow mode: theta_1 swings with 2.8 degrees and theta_2 with 4.0 degrees."""

import math

import numpy as np

import _m3_02 as k
import _m3_02b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAMMA = 0.146
T, Y = kb.friction_run(0.0, math.radians(10), 8.0, GAMMA)
A1, A2 = np.degrees(Y[:, 0]), np.degrees(Y[:, 1])
LATE = T > 5.0
assert abs(A1[LATE].max() - 2.80) < 0.06 and abs(A2[LATE].max() - 4.01) < 0.08
G1 = (1 - k.SHAPES[0]) ** 2 / (4 / 3 + k.SHAPES[0] + k.SHAPES[0] ** 2 / 3)
G2 = (1 - k.SHAPES[1]) ** 2 / (4 / 3 + k.SHAPES[1] + k.SHAPES[1] ** 2 / 3)
assert abs(G2 * GAMMA - 2.0) < 0.01 and abs(G1 * GAMMA - 0.0079) < 0.0002
ALT = ("A graph of the two angles in degrees, from minus 10 to 10, against the time from 0 to 8 seconds. The angle "
       "theta 2 of the lower ruler starts at 10 degrees and theta 1 at 0. For the first two seconds both curves "
       "wobble fast, the fast mode riding on a slow swing, and the wobble dies away. From three seconds on the "
       "two curves swing together, slowly and evenly, theta 2 about 4 degrees and theta 1 about 3.")


@figure("m3-02-bolt-friction", size=(0.85 * FULL, 2.3), alt=ALT)
def bolt_friction(c):
    f = ph.Frame(c, (0, 8), (-10, 10), box=(0, 0, 3.8, 1.9))
    f.axes("t", r"\theta", xunit="s", yunit=r"^\circ", xticks=[0, 2, 4, 6, 8], yticks=[-10, -5, 0, 5, 10],
           xat=-10)
    c.segment(f(0, 0), f(8, 0), color="ink", width=style.CTRL)
    f.curve((T, A2), color="series1", width=style.VECTOR)
    f.curve((T, A1), color="series2", width=style.VECTOR, dash="dashed")
    c.label(f(0.15, 10), r"\theta_2", pos="right", gap=3, color="series1")
    # above the peak of theta_1 near 1.2 s, where theta_2 dips below it
    w = (T > 1.0) & (T < 1.4)
    i1 = np.flatnonzero(w)[np.argmax(A1[w])]
    c.label(f(T[i1], A1[i1]), r"\theta_1", pos="above left", gap=3, color="series2")
