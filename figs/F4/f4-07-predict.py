"""F4, Chapter 7, fig:sep-predict. A hump with a ripple on a rod with both ends at 0 C, and four shapes 10 s later.

The aluminium rod of _f4_07 (L = 0.30 m, tau1 = 93.145 s). The start is 20 K sin(pi x/L) + 4 K sin(6 pi x/L). After
10 s mode 1 keeps the factor exp(-10/tau1) = 0.8982 and mode 6 the factor exp(-360/tau1) = 0.0210 (asserted), so
shape 2 is the true one: the ripple has gone (0.084 K) and the hump is 17.96 K high. Shape 1 shrinks both by 0.6, shape
3 keeps only the ripple, shape 4 moves the start by 4 cm to the right (cut at the ends).
"""

import math

import numpy as np
from _f4_07 import L_AL, TAU1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, L_AL, 1201)
G1, G6 = math.exp(-10 / TAU1), math.exp(-360 / TAU1)
assert round(G1, 4) == 0.8982 and round(G6, 4) == 0.0210


def prof(a1, a6, shift=0.0):
    x = np.clip(X - shift, 0, L_AL)
    return a1 * np.sin(math.pi * x / L_AL) + a6 * np.sin(6 * math.pi * x / L_AL)


START = prof(20, 4)
SHAPES = [("1", prof(12, 2.4)), ("2", prof(20 * G1, 4 * G6)), ("3", prof(0, 4)), ("4", prof(20, 4, 0.04))]

ALT = ("(a) Temperature along a rod 30 centimetres long, zero at both ends: a broad arch about 20 kelvin high with a "
       "fine ripple of six half-waves on it. (b) Four small graphs side by side, numbered 1 to 4, each with the start "
       "dashed. In 1 the arch and the ripple are both lower. In 2 the arch is smooth, without the ripple, and a little "
       "lower. In 3 only a small ripple about the zero line is left. In 4 the start is moved to the right.")


@figure("f4-07-predict", size=(FULL, 1.6), panels=2, ratios=(0.75, 3.2), share=False, alt=ALT)
def predict(a, b):
    f = ph.Frame(a, (0, L_AL), (-5, 25), box=(0, 0, 1.0, 0.9))
    a.path([f(0, 0), f(L_AL, 0)], color="ink", width=style.AXIS)
    f.curve((X, START), color="accent", width=style.CURVE)
    a.caption = "the start"

    for i, (num, y) in enumerate(SHAPES):
        g = ph.Frame(b, (0, L_AL), (-5, 25), box=(1.25 * i, 0, 1.25 * i + 1.0, 0.9))
        b.path([g(0, 0), g(L_AL, 0)], color="ink", width=style.AXIS)
        g.curve((X, START), color="muted", width=style.CTRL, dash="dashed")
        g.curve((X, y), color="accent", width=style.CURVE)
        b.label(g(0.02, 23), num, pos="center", size="small")
    b.caption = "four shapes after 10 s"
