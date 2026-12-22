"""A1, Chapter 6, fig:dst-exr-lab-calib. The simulated calibration record of exr:dst-lab-calib: the pixels n_c between
the posts of a football goal, 7.32 m apart, in photos taken square on from 14 m to 34 m, against l/d_c.

The record is a model, not a measurement: a model phone as in _a1_06, with a focal length of 3150 pixels, a random
error of 5 cm in each distance from the tape and of 1 pixel in each position (fixed seed 20271). The program checks
it against the table of the exercise, and checks the numbers of the solution: the reading at 22 m gives 3.175e-4 rad a
pixel, the slope of the line through the origin is 3151 pixels a radian, and the tower of part (c) is 240 m away.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

F, GOAL = 3150.0, 7.32
D = [14.0, 18.0, 22.0, 26.0, 30.0, 34.0]
RNG = np.random.default_rng(20271)


def photo(d: float) -> int:
    a = math.atan(GOAL / 2 / (d + 0.05 * RNG.normal()))
    return k.read(k.pixel(a, F), RNG) - k.read(k.pixel(-a, F), RNG)


N = [photo(d) for d in D]
assert N == [1645, 1285, 1048, 888, 768, 679]
X = np.array([GOAL / d for d in D])
SLOPE = float(X @ np.array(N) / (X @ X))
assert round(GOAL / (22.0 * 1048) * 1e4, 3) == 3.175 and round(SLOPE) == 3151
D0 = 4.00 / (52.0 / SLOPE)
assert round(D0, 1) == 242.4 and round(1 / (1 / D0 + 1 / 25000)) == 240

ALT = ("A graph of a simulated record, not a measurement: the pixels between the posts of a football goal in a "
       "photo, against the width of the goal divided by its distance, for six photos from 14 to 34 metres. The six "
       "dots rise from 679 pixels at 0.215 to 1645 pixels at 0.523, on a straight line that points back to the "
       "origin.")


@figure("a1-06-exr-lab-calib", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exr_lab_calib(c):
    x0, x1, y0, y1 = 0.0, 0.6, 0.0, 1800.0
    ph.plot_frame(c, x0, x1, y0, y1, x=r"\ell/d_\mathrm{c}", y=r"n_\mathrm{c}", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
                  yticks=[0, 400, 800, 1200, 1600],
                  xticklabels=["0", "0.1", "0.2", "0.3", "0.4", "0.5"])
    for x, n in zip(X, N):
        c.point((x, n), r=1.9)
    c.text((0.02, 1480), "posts 7.32 m apart, photos from 14 m to 34 m", pos="right", gap=2, halo=True)
