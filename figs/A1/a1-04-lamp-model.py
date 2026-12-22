"""A1, Chapter 4, fig:tel-lamp-model. The reading of the phone of the Predict against the distance from the lamp: the
inverse square, 100 lx at 1 m falling as 1/r^2 (25 lx at 2 m, 11.1 lx at 3 m), against a fall as 1/r, dashed.

A model, not a measurement: a small lamp in a dark room with black walls.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

E1 = 100.0                         # lx at 1 m
X0, X1, Y1 = 0.5, 3.5, 200.0


def inv_sq(r):
    return E1 / r ** 2


def inv(r):
    return E1 / r


assert inv_sq(2) == 25.0 and round(inv_sq(3), 1) == 11.1 and inv(2) == 50.0
RS = np.linspace(1 / np.sqrt(2), X1, 200)          # 100/r^2 stays below 200 lx
RS1 = np.linspace(X0, X1, 200)

ALT = ("A graph of the reading of the phone in lux, from 0 to 200, against the distance r from the lamp, from 0.5 "
       "to 3.5 metres. A solid curve falls as one over r squared: 100 lux at 1 metre, 25 at 2 metres and 11.1 at 3 "
       "metres, marked by points. A dashed curve falls as one over r: 100 at 1 metre and 50 at 2 metres. It is a "
       "model of a small lamp in a dark room, not a measurement.")


@figure("a1-04-lamp-model", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def lamp_model(c):
    f = ph.Frame(c, (X0, X1), (0, Y1))
    f.axes("r", r"E_\mathrm{v}", "m", "lx", xticks=[1, 2, 3], yticks=[0, 50, 100, 150, 200])
    c.curve(f.pts(RS1, inv(RS1)), color="ink", width=style.VECTOR, dash="dashed")
    c.curve(f.pts(RS, inv_sq(RS)))
    for r in (1, 2, 3):
        c.point(f(r, inv_sq(r)), color="accent", r=2.0)
    c.label(f(2, 25), r"25", pos="above right", gap=2)
    c.label(f(3, inv_sq(3)), r"11.1", pos="above", gap=3)
    c.label(f(1, 100), r"100", pos="above right", gap=3)
    c.label(f(2.6, inv(2.6)), r"1/r", pos="above", gap=3)
    c.label(f(1.35, inv_sq(1.35)), r"1/r^2", pos="below left", gap=3, color="accent")
