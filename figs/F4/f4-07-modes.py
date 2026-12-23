"""F4, Chapter 7, fig:sep-modes. The first four sine modes of a rod with both ends at 0 C, and their decay.

The aluminium rod of _f4_07: L = 0.30 m, tau_n = tau1/n^2 with tau1 = 93.145 s, so 23.286, 10.349 and 5.8216 s for
n = 2, 3, 4 (asserted). (a) sin(n pi x/L) for n = 1 to 4 against x in cm. (b) exp(-t/tau_n) on a log scale from 1
down to 1e-3 against t from 0 to 120 s; the lines are cut where they leave the frame.
"""

import math

import numpy as np
from _f4_07 import L_AL, TAU1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X = np.linspace(0, 30, 1201)
TAUS = [TAU1 / n ** 2 for n in (1, 2, 3, 4)]
assert [round(t, 3) for t in TAUS[1:]] == [23.286, 10.349, 5.822]
assert L_AL == 0.30
LO = math.log(1e-3)

ALT = ("(a) Four sine shapes along a rod 30 centimetres long, each zero at both ends, with one, two, three and four "
       "half-waves; the first is highlighted. (b) The height of each mode on a logarithmic scale from 1 down to 0.001 "
       "against the time from 0 to 120 seconds. Four straight falling lines start together at 1; the line of mode 1 "
       "(highlighted) falls slowly and is near 0.3 at 120 seconds, while the line of mode 4 reaches 0.001 after about "
       "40 seconds.")


@figure("f4-07-modes", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def modes(a, b):
    f = ph.Frame(a, (0, 30), (-1.15, 1.15), box=(0, 0, 2.0, 1.45))
    f.axes("x", "X_n", "cm", "", xticks=[0, 10, 20, 30], yticks=[-1, 0, 1], grid=False)
    a.path([f(0, 0), f(30, 0)], color="muted", width=style.CTRL)
    for n in (4, 3, 2, 1):
        f.curve((X, np.sin(n * math.pi * X / 30)), color="accent" if n == 1 else "ink",
                width=style.CURVE if n == 1 else style.VECTOR)
    a.label(f(15, 1.0), "n = 1", pos="above", size="small", color="accent", gap=2)
    a.caption = "the shapes"

    g = ph.Frame(b, (0, 120), (LO, 0.25), box=(0, 0, 2.0, 1.45))
    g.axes("t", "G_n", "s", "", xticks=[0, 40, 80, 120], yticks=[0, math.log(0.1), math.log(0.01), LO],
           yticklabels=["1", "0.1", "0.01", "0.001"], grid=False)
    for n, tau in zip((1, 2, 3, 4), TAUS):
        tend = min(120.0, -LO * tau)
        t = np.linspace(0, tend, 400)
        g.curve((t, -t / tau), color="accent" if n == 1 else "ink", width=style.CURVE if n == 1 else style.VECTOR)
        tl = 120.0 if n < 3 else -math.log(0.01 if n == 3 else 0.003) * tau
        side = {1: "right", 2: "below right", 3: "right", 4: "left"}[n]
        b.label(g(tl, -tl / tau), f"n = {n}", pos=side, size="small",
                color="accent" if n == 1 else "ink", gap=3)
    b.caption = "the decay"
