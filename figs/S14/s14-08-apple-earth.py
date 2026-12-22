"""S14, Chapter 8, fig:trd-apple-earth (ex:trd-apple). An apple of 0.20 kg falls toward the Earth (APPLE_* and EARTH_*
of _s14_08a.py). (a) The forces: the pull of the Earth on the apple (down, from the middle of the apple) and the pull
of the apple on the Earth (up, from the middle of the Earth), equal (1.96 N each, in the text). (b) The
accelerations: the apple about 9.8 m/s^2 down (thin arrow); the Earth 3.3e-25 m/s^2, far too small to draw. The
Earth is not to scale; no values in the figure.
"""

import numpy as np

from _s14_03a import acc_arrow
from _s14_08a import apple, earth, pair_marks

from phb.figlib import figure
from phb.figlib import physics as ph

F = 0.42

ALT = ("Two panels, each with an apple above a ball that stands for the Earth. (a) From the apple an arrow points "
       "down, marked pull of the Earth on the apple. From the middle of the Earth an arrow of the same length points "
       "up, marked pull of the apple on the Earth. Each arrow has one small stroke across it. (b) From the apple a "
       "thin arrow points down, marked a apple. Beside the Earth the words acceleration too small to draw.")


@figure("s14-08-apple-earth", size=(5.3, 2.2), panels=2, ratios=(1.15, 1.0), alt=ALT)
def apple_earth(a, b):
    ce, pa = np.array([0.0, 0.0]), np.array([0.0, 1.25])
    earth(a, ce, r=0.4)
    apple(a, pa, r=0.09)
    ph.force(a, pa, (0.0, -F))
    ph.force(a, ce, (0.0, F))
    pair_marks(a, pa, (0.0, -F))
    pair_marks(a, ce, (0.0, F))
    a.text(tuple(pa - (0.0, F / 2)), "pull of the Earth on the apple", pos="right", gap=5)
    a.text((0.0, 0.5), "pull of the apple on the Earth", pos="right", gap=5)

    earth(b, ce, r=0.4)
    apple(b, pa, r=0.09)
    acc_arrow(b, pa + (0.0, -0.12), pa + (0.0, -0.62))
    b.label(tuple(pa + (0.0, -0.4)), r"\mathbf{a}_\text{apple}", pos="right", gap=4)
    b.text((0.45, 0.0), "acceleration too small to draw", pos="right", gap=2)
