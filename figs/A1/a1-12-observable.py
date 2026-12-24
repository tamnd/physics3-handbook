"""A1, Chapter 12, fig:bbg-observable. The observable universe: a sphere around us whose radius, the distance now
of the farthest matter whose light could have reached us, is 46 billion light-years. The light from its edge left
13.8 billion years ago (a diagram not to scale in its parts: the ray stands for light that crossed a growing space).

The radius is the comoving distance of a = 0 in the model of planck2020 (figs/A1/_a1_12b.py): 46.1 Gly, or
14.1 Gpc; the time since the Big Bang is 13.79 Gyr. The program checks both numbers.
"""

import math

import numpy as np

from phb.figlib import HALF, figure, style, tint

from _a1_12b import MPC_M, LY_M, PLANCK, age, comoving

EDGE = comoving(1e-12)                           # Gly
AGE = age(PLANCK)                                # Gyr
assert round(EDGE, 1) == 46.1 and round(EDGE * 1e9 * LY_M / MPC_M / 1e3, 1) == 14.1 and round(AGE, 1) == 13.8

ALT = ("A circle stands for a sphere around us, with a dot marked us at the centre. An arrow from the centre to "
       "the edge is marked 46 billion light-years, now. A wavy arrow comes in from the edge to us, marked: light "
       "from the edge, left 13.8 billion years ago.")


@figure("a1-12-observable", size=(HALF, 2.4), alt=ALT)
def observable(c):
    t = np.linspace(0, 2 * math.pi, 181)
    c.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="ink", width=style.VECTOR, closed=True,
           fill=tint("ink", 0.94))
    c.path(np.stack([np.cos(t), 0.25 * np.sin(t)], axis=1)[:91], color="muted", width=style.CONSTR, dash="dashed")
    c.path(np.stack([np.cos(t), 0.25 * np.sin(t)], axis=1)[90:], color="muted", width=style.CONSTR)
    c.point((0, 0), color="ink", r=2.0)
    c.text((0, 0), "us", pos="right", gap=4)
    a = math.radians(40)
    c.arrow((0.06 * math.cos(a), 0.06 * math.sin(a)), (math.cos(a), math.sin(a)), width=style.VECTOR)
    c.text((0.55 * math.cos(a), 0.55 * math.sin(a)), "46 Gly now", pos="above left", gap=2)
    s = np.linspace(0.97, 0.1, 200)
    b = math.radians(200)
    u, v = np.array([math.cos(b), math.sin(b)]), np.array([-math.sin(b), math.cos(b)])
    pts = [r * u + 0.03 * math.sin(2 * math.pi * (0.97 - r) / 0.07) * v for r in s]
    c.path(pts, color="accent", width=style.VECTOR, arrow="->")
    c.text((0, -0.5), "light from the edge", pos="center", color="accent")
    c.text((0, -0.68), "left 13.8 Gyr ago", pos="center", color="accent")
