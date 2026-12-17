"""M1, Chapter 2, fig:galileo-folio-116v.

Galileo's folio 116v redrawn from its numbers, to scale in punti: a ball leaves a table 828 punti high horizontally
after a roll from the height h, and lands at the distance d. The five paths are half parabolas from the edge to the
landing points.
"""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from _m1_02 import GALILEO_D, GALILEO_H, GALILEO_TABLE, ground  # noqa: E402

from phb.figlib import WIDE, figure  # noqa: E402

H = GALILEO_TABLE

ALT = ("A table 828 punti high stands at the left. Five half parabolas start at its top edge and land on the floor "
       "at 800, 1172, 1328, 1340 and 1500 punti from its foot. Each landing point is labelled with its distance d; "
       "the shortest and longest paths carry their release heights, h = 300 and h = 1000.")


@figure("m1-02-galileo-folio-116v", size=(WIDE, 2.2), alt=ALT)
def folio(c):
    ground(c, -260, 1620, step=50)
    c.polygon([(-240, H - 20), (0, H - 20), (0, H), (-240, H)], color="ink", width=0.6)
    c.segment((-220, H - 20), (-220, 0), color="ink", width=0.8)
    c.segment((-20, H - 20), (-20, 0), color="ink", width=0.8)
    for k, (h, d) in enumerate(zip(GALILEO_H, GALILEO_D)):
        xs = np.linspace(0, d, 80)
        ys = H * (1 - (xs / d) ** 2)
        c.curve(np.stack([xs, ys], axis=1), color="accent" if k % 2 == 0 else "ink", width=0.9,
                dash="solid" if k % 2 == 0 else "dashed")
        c.point((d, 0), None, r=1.4)
        if k in (0, 1, 4):
            c.label((d, 0), rf"{d}", pos=("below" if k == 0 else "below left" if k == 1 else "above right"),
                    size="footnotesize")
        if k in (0, 4):
            c.label((d * 0.72, H * (1 - 0.72 ** 2)), rf"h = {h}", pos="above right" if k == 4 else "left",
                    size="footnotesize", color="accent")
    c.label((0.5 * (GALILEO_D[2] + GALILEO_D[3]), 0), f"{GALILEO_D[2]}, {GALILEO_D[3]}", pos="below",
            size="footnotesize")
    c.arrow((-300, 0), (-300, H), color="ink", width=0.5, both=True)
    c.label((-300, H / 2), "828", pos="left", size="footnotesize")
    assert math.isclose(H, 828)
