"""A1, Chapter 7, fig:str-random-walk. A random walk of 400 steps of one length, each in a random direction in the
plane (a fixed seed), as a picture of a photon in the Sun. The dashed circle has the radius sqrt(N) l, the typical
distance after N steps (eq:str-random-walk).

The program checks the rule of the text on many walks: the mean square distance after N steps is N l^2, within
3 percent for 4000 walks of 400 steps.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

N = 400
rng = np.random.default_rng(7)
ang = rng.uniform(0, 2 * math.pi, size=(4000, N))
ends = np.stack([np.cos(ang).sum(axis=1), np.sin(ang).sum(axis=1)], axis=1)
assert abs((ends ** 2).sum(axis=1).mean() / N - 1) < 0.03

walk = np.cumsum(np.stack([np.cos(ang[31]), np.sin(ang[31])], axis=1), axis=0)
walk = np.vstack([[0.0, 0.0], walk])
END = walk[-1]
assert 0.9 * math.sqrt(N) < math.hypot(*END) < 1.1 * math.sqrt(N)

ALT = ("A tangled path of 400 short steps of the same length, each in a random direction, starting at a dot in the "
       "middle. The path wanders back over itself many times and ends close to a dashed circle "
       "around the start of radius square root of N times the step, 20 steps. The circle is far smaller than the 400 "
       "steps laid end to end.")


@figure("a1-07-random-walk", size=(WIDE, 2.6), alt=ALT)
def random_walk(c):
    r = math.sqrt(N)
    c.circle((0, 0), r, color="muted", width=style.CTRL, dash="dashed")
    c.path([tuple(p) for p in walk], color="accent", width=style.CTRL)
    c.point((0, 0), color="ink")
    c.text((0, 0), "start", pos="above right", gap=3.0, halo=True)
    c.point(tuple(END), color="ink")
    c.text(tuple(END), "end", pos="below", gap=3.0, halo=True)
    c.label((r * math.cos(math.radians(30)), r * math.sin(math.radians(30))), r"\sqrt{N}\,\ell", pos=30, gap=2.0)
    # one step, to show its length
    c.path([(-r - 1, -r + 1), (-r, -r + 1)], color="ink", width=style.VECTOR)
    c.label((-r - 0.5, -r + 1), r"\ell", pos="above", gap=2.0)
    c.label((r + 2, -r + 2), r"N = 400", pos="right")
