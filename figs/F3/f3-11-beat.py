"""F3, Chapter 11, fig:eig-beat. The beat of two pendulums joined by a weak spring, ex:eig-beat.

L = 0.50 m, m = 0.20 kg, k_c = 0.10 N/m, g = 9.81 m/s^2: omega1 = sqrt(g/L) = 4.429 rad/s and
omega2 = sqrt(g/L + 2 k_c/m) = 4.541 rad/s, so omega2 - omega1 = 0.1115 rad/s and the beat period is
2 pi/0.1115 = 56.4 s; the second bob has all the swing after half of it, 28 s (all asserted). The first bob starts at
2 cm, the second at 0: x1 = cos omega1 t + cos omega2 t and x2 = cos omega1 t - cos omega2 t, in centimetres.
(a) x1 (ink) and x2 (accent) over 60 s, with the envelopes +-2 cos(Delta t/2) and +-2 sin(Delta t/2) (dashed),
Delta = omega2 - omega1. (b) The share of the energy in each bob, from the envelopes: cos^2(Delta t/2) for the first
(ink) and sin^2 (accent); a dot marks the full swap at T_b/2 = 28.2 s.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, L, M, KC = 9.81, 0.50, 0.20, 0.10
W1 = math.sqrt(G / L)
W2 = math.sqrt(G / L + 2 * KC / M)
DW = W2 - W1
TB = 2 * math.pi / DW
assert round(W1, 3) == 4.429 and round(W2, 3) == 4.541 and round(DW, 4) == 0.1115
assert round(TB, 1) == 56.4 and round(TB / 2) == 28

TS = np.linspace(0, 60, 6001)
X1 = np.cos(W1 * TS) + np.cos(W2 * TS)
X2 = np.cos(W1 * TS) - np.cos(W2 * TS)
ENV1 = 2 * np.abs(np.cos(DW * TS / 2))
ENV2 = 2 * np.abs(np.sin(DW * TS / 2))
assert np.all(np.abs(X1) <= ENV1 + 1e-9) and np.all(np.abs(X2) <= ENV2 + 1e-9)

ALT = ("Two graphs against the time from 0 to 60 seconds. (a) The shifts of the two bobs in centimetres. The first "
       "bob, in ink, starts swinging 2 centimetres each way; its swing shrinks to nothing near 28 seconds and grows "
       "again. The second bob, in the accent, starts at rest, swings fully near 28 seconds and dies away towards 56 "
       "seconds. Dashed envelopes show the slow cosine and sine. (b) The share of the energy in each bob: the first "
       "falls from 1 to 0 at 28 seconds and rises back; the second does the opposite, with a dot at 28 seconds.")


@figure("f3-11-beat", size=(FULL, 3.3), panels=2, cols=1, share=False, alt=ALT)
def beat(a, b):
    f = ph.Frame(a, (0, 60), (-2.2, 2.2), box=(0, 0, 9.0, 2.2))
    f.axes("t", "x", "s", "cm", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[-2, 0, 2], over=0.3, xat=-2.2)
    f.curve((TS, X1), color="ink", width=style.CTRL)
    f.curve((TS, X2), color="accent", width=style.CTRL)
    for s in (1, -1):
        f.curve((TS, s * ENV1), color="ink", width=style.CTRL, dash="dashed")
        f.curve((TS, s * ENV2), color="accent", width=style.CTRL, dash="dashed")
    a.label(f(TB, 2.0), "x_1", pos="above right", gap=2)
    a.label(f(TB / 2, 2.0), "x_2", pos="above right", color="accent", gap=2)
    a.caption = "the two shifts"

    g = ph.Frame(b, (0, 60), (0, 1), box=(0, 0, 9.0, 1.5))
    g.axes("t", "", "s", "", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 0.5, 1], over=0.3)
    g.curve(lambda t: math.cos(DW * t / 2) ** 2, 0, 60, color="ink", width=style.VECTOR)
    g.curve(lambda t: math.sin(DW * t / 2) ** 2, 0, 60, color="accent", width=style.CURVE)
    g.point(TB / 2, 1, color="accent", r=2.4)
    b.label(g(TB / 2, 1), rf"{TB / 2:.0f}\,\mathrm{{s}}", pos="above right", color="accent", gap=3)
    b.caption = "the share of the energy"
