"""M3, Chapter 2, fig:lag-parting. Two computed runs of the double pendulum of rulers of 0.30 m, from
@eq:lag-rulers with _m3_02.rulers_run: both from rest, one at theta_1 = theta_2 = 90 degrees (solid), one at
theta_1 = 90 and theta_2 = 91 degrees (dashed). The angle theta_2 of the lower ruler against time, not wrapped. They
differ by 5 degrees at 1.34 s and by 30 degrees at 2.60 s; the lower ruler of the second run first passes the top
(180 degrees) at 4.28 s. K + U changes by less than 1e-9 m g l in either run."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, Y0 = k.rulers_run(math.radians(90), math.radians(90), 4.5)
_, Y1 = k.rulers_run(math.radians(90), math.radians(91), 4.5)
for ys in (Y0, Y1):
    assert max(abs(k.rulers_energy(y) - k.rulers_energy(ys[0])) for y in ys) < 1e-9
D = np.degrees(np.abs(Y0[:, 1] - Y1[:, 1]))
assert abs(T[np.argmax(D > 30)] - 2.60) < 0.01
assert abs(T[np.argmax(np.abs(Y1[:, 1]) > math.pi)] - 4.28) < 0.01
ALT = ("A graph of the angle theta 2 of the lower ruler, from minus 180 to 270 degrees, against the time, from 0 to "
       "4.5 seconds. A solid curve and a dashed curve start at 90 and 91 degrees and swing between about minus 150 "
       "and 150 degrees. For the first second they lie on top of each other. After two seconds they part, and "
       "then they have nothing in common. Near 4.3 seconds the dashed curve rises past a dotted line at 180 "
       "degrees.")


@figure("m3-02-parting", size=(0.85 * FULL, 2.4), alt=ALT)
def parting(c):
    f = ph.Frame(c, (0, 4.5), (-180, 270), box=(0, 0, 3.8, 2.0))
    f.axes("t", r"\theta_2", xunit="s", yunit=r"^\circ", xticks=[0, 1, 2, 3, 4],
           yticks=[-180, -90, 0, 90, 180, 270], xat=-180)
    c.segment(f(0, 180), f(4.5, 180), color="muted", width=style.CTRL, dash="dotted")
    m = Y1[:, 1] <= math.radians(270)
    f.curve((T, np.degrees(Y0[:, 1])), color="accent")
    f.curve((T[m], np.degrees(Y1[m, 1])), color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(0.05, 180), "over the top", pos="above right", gap=2, color="mutedtext")
