"""M1, Chapter 2, fig:safety-envelope.

Paths at one speed, 10 m/s, at angles from 10 to 85 degrees in steps of 5 degrees, and their envelope
y = v0^2/(2g) - g x^2/(2 v0^2), the parabola of safety. No path goes outside it, and each path touches it once.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import G, vacuum_path  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402

V0 = 10.0


def env(x):
    return V0 * V0 / (2 * G) - G * x * x / (2 * V0 * V0)


for th in range(10, 90, 5):
    pts, _ = vacuum_path(V0, th, n=400)
    assert np.all(pts[:, 1] <= env(pts[:, 0]) + 1e-9)

ALT = ("Many parabolic paths start from one point at the same speed and at angles from 10 to 85 degrees. A thicker "
       "dashed parabola lies over all of them and touches each one once: the envelope.")


@figure("m1-02-safety-envelope", size=(WIDE, 2.2), alt=ALT)
def envelope(c):
    xm = V0 * V0 / G
    c.axes(-0.2, xm + 0.6, 0, 5.6, xlabel=r"x\ \mathrm{(m)}", ylabel=r"y\ \mathrm{(m)}", xticks=(0, 2, 4, 6, 8, 10),
           yticks=(0, 2, 4), over=0.5)
    for th in range(10, 90, 5):
        pts, _ = vacuum_path(V0, th)
        c.curve(pts, color="muted", width=0.5)
    xs = np.linspace(0, xm, 100)
    c.curve(np.stack([xs, env(xs)], axis=1), color="accent", width=1.4, dash="dashed")
    c.point((0, V0 * V0 / (2 * G)), None, color="accent")
    c.point((xm, 0), None, color="accent")
    assert math.isclose(env(xm), 0, abs_tol=1e-9)
