"""M2, Chapter 2, fig:dmp-opening. Three decays on one time axis: a swing, a guitar note and a car after a bump.

Each row is the motion released from rest at x0, in units of x0, from the exact solutions of Section 2.3.
The swing: L = 2.5 m, so T = 2 pi sqrt(L/g) = 3.17 s, with Q = 45 (it halves its amplitude in 10 swings,
ex:dmp-swing). The guitar string: 196 Hz with Q = 1000 (ex:dmp-guitar); its 3900 cycles in 20 s cannot be drawn,
so the row shows the band between the two envelopes. The car: 1200 kg on k = 80 kN/m, so f0 = 1.30 Hz, with
b/b_c = 0.3 (ex:dmp-car-critical).
"""

import math

import numpy as np
from _m2_02 import CAR_GAMMA, CAR_W0, G, GUITAR_F, GUITAR_Q, SWING_L, SWING_Q, from_rest

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

W_SWING = math.sqrt(G / SWING_L)
G_SWING = W_SWING / SWING_Q
G_GUITAR = 2 * math.pi * GUITAR_F / GUITAR_Q
assert round(2 * math.pi / W_SWING, 2) == 3.17 and round(CAR_W0 / (2 * math.pi), 2) == 1.30
T1 = 20.0

ALT = ("Three graphs, one above the other, with one time axis from 0 to 20 seconds. Top: a swing oscillates with a "
       "period of about 3 seconds, and its swings shrink slowly, to about two thirds after 20 seconds. Middle: a "
       "guitar string at 196 hertz, drawn as a shaded band between two curves that close in; the band is almost "
       "gone after 5 seconds. Bottom: a car body after a bump bounces once or twice and is still after about 1.5 "
       "seconds.")


@figure("m2-02-opening", size=(FULL, 3.2), alt=ALT)
def opening(c):
    rows = [(4.3, "a swing"), (2.15, "a guitar string, 196 Hz"), (0.0, "a car after a bump")]
    for k, (y0, words) in enumerate(rows):
        f = ph.Frame(c, (0, T1), (-1.15, 1.15), box=(0, y0, 9.0, y0 + 1.6))
        last = k == len(rows) - 1
        f.axes("t" if last else "", r"x/x_0", "s" if last else "", "", xticks=[0, 5, 10, 15, 20],
               yticks=[-1, 0, 1], xticklabels=None if last else [""] * 5, xat=0, over=0.15)
        c.text(f(T1, 1.15), words, pos="below left", size="small")
        if k == 0:
            t = np.linspace(0, T1, 1200)
            f.curve((t, from_rest(t, W_SWING, G_SWING)), color="accent")
        elif k == 1:
            t = np.linspace(0, T1, 400)
            env = np.exp(-G_GUITAR * t / 2)
            band = np.vstack([f.pts(t, env), f.pts(t[::-1], -env[::-1])])
            c.region(band, color="accent")
            f.curve((t, env), color="accent")
            f.curve((t, -env), color="accent")
        else:
            t = np.linspace(0, T1, 4000)
            f.curve((t, from_rest(t, CAR_W0, CAR_GAMMA)), color="accent")
