"""M1, Chapter 2, fig:exr-cliff (Problem exr:stone-from-cliff).

A stone is thrown from the top of a cliff 25 m high at 12 m/s, 30 degrees above the horizontal, and lands on the flat
ground below 30.7 m from the foot of the cliff. Drawn to scale.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import ground, vacuum_path  # noqa: E402

from phb.figlib import HALF, figure  # noqa: E402

H, V0, TH = 25.0, 12.0, 30.0
path, TF = vacuum_path(V0, TH, H)
assert abs(TF - 2.951) < 1e-3 and abs(path[-1][0] - 30.66) < 0.01

ALT = ("A cliff 25 m high at the left. A stone leaves its top edge at 12 m/s, 30 degrees above the horizontal, rises "
       "a little and falls on a dashed curve to the flat ground at the right.")


@figure("m1-02-exr-cliff", size=(HALF + 0.3, 2.2), alt=ALT)
def cliff(c):
    ground(c, 0, 36, step=1.2)
    c.polygon([(-8, 0), (0, 0), (0, H), (-8, H)], color="ink", width=0.7, fill="black!12")
    c.curve(path, color="accent", dash="dashed")
    c.vector((0, H), (6 * 0.866, 6 * 0.5), color="ink", label=r"12\ \mathrm{m/s}", pos="above")
    c.angle((0, H), (5, H), (0.866, H + 0.5), None, r=18)
    c.helper((0, H), (6, H))
    c.label((6, H), r"30^\circ", pos="right")   # the path runs inside the angle: label it at the helper end
    c.arrow((-9.5, 0), (-9.5, H), color="ink", width=0.5, both=True)
    c.label((-9.5, H / 2), r"25\ \mathrm{m}", pos="left")
