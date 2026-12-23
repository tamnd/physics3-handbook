"""F4, Chapter 7, fig:sep-string. The guitar string of ex:sep-fifth plucked at L/5 to 2.0 mm.

L = 0.648 m, f1 = 329.63 Hz, period 3.0337 ms (asserted). (a) The modes 1 to 4 with the weights A_n = 1.4889, 0.60226,
0.26767 and 0.093055 mm (asserted), and the triangle of the pluck (dashed). (b) string_shape at t = 0 (dashed), 1/8,
1/4 (accent) and 1/2 of the period, from 400 terms. At half a period the shape is the triangle turned over and mirrored,
u(x, T/2) = -u(L - x, 0), to within 0.02 mm (asserted).
"""

import math

import numpy as np
from _f4_07 import F_E, H_PL, L_G, pluck, string_shape

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_G, 2001)
XC = 100 * X
D = L_G / 5
A = [pluck(n, D) for n in (1, 2, 3, 4)]
assert [round(v * 1e3, 4) for v in A] == [1.4889, 0.6023, 0.2677, 0.0931]
PER = 1 / F_E
assert round(PER * 1e3, 4) == 3.0337
TRI = np.where(X < D, H_PL * X / D, H_PL * (L_G - X) / (L_G - D))
SH = {k: string_shape(X, k * PER, 0.2) for k in (0.125, 0.25, 0.5)}
assert float(np.abs(SH[0.5] + TRI[::-1]).max()) < 2e-5

ALT = ("(a) Four sine curves along a string 64.8 centimetres long: mode 1 (highlighted) 1.49 millimetres high, mode 2 "
       "0.60, mode 3 0.27 and mode 4 0.09 millimetres, under a dashed triangle that peaks at 2 millimetres a fifth of "
       "the way along. (b) The string at four times, each made of straight pieces. The dashed triangle at the start; "
       "after an eighth and a quarter of a period (highlighted) shapes with two corners that have moved apart; after "
       "half a period the triangle upside down, with its corner a fifth of the way from the other end.")


@figure("f4-07-string", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def string(a, b):
    f = ph.Frame(a, (0, 64.8), (-0.8, 2.2), box=(0, 0, 2.0, 1.45))
    f.axes("x", "y", "cm", "mm", xticks=[0, 20, 40, 60], yticks=[0, 1, 2], grid=False)
    a.path([f(0, 0), f(64.8, 0)], color="muted", width=style.CTRL)
    f.curve((XC, 1e3 * TRI), color="ink", width=style.VECTOR, dash="dashed")
    for n in (4, 3, 2, 1):
        f.curve((XC, 1e3 * A[n - 1] * np.sin(n * math.pi * X / L_G)), color="accent" if n == 1 else "ink",
                width=style.CURVE if n == 1 else style.VECTOR)
    a.label(f(32.4, 1e3 * A[0]), "n = 1", pos="above right", size="small", color="accent", gap=2)
    a.label(f(16.2, 1e3 * A[1]), "n = 2", pos="above right", size="small", gap=1)
    a.caption = "the modes"

    g = ph.Frame(b, (0, 64.8), (-2.9, 2.2), box=(0, 0, 2.0, 1.45))
    g.axes("x", "y", "cm", "mm", xticks=[0, 20, 40, 60], yticks=[-2, 0, 2], grid=False)
    b.path([g(0, 0), g(64.8, 0)], color="muted", width=style.CTRL)
    g.curve((XC, 1e3 * TRI), color="ink", width=style.VECTOR, dash="dashed")
    for k in (0.125, 0.25, 0.5):
        g.curve((XC, 1e3 * SH[k]), color="accent" if k == 0.25 else "ink",
                width=style.CURVE if k == 0.25 else style.VECTOR)
    b.label(g(13, 2.0), "t = 0", pos="above right", size="small", gap=2)
    b.label(g(51.8, -2.0), "T/2", pos="below", size="small", gap=2)
    b.caption = "half a period"
