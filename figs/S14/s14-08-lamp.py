"""S14, Chapter 8, fig:trd-lamp (ex:trd-lamp). A lamp with a weight of 12 N (LAMP_W of _s14_08a.py) hangs at rest
from a ceiling on a light cord. (a) The scene. (b) The free-body diagram of the lamp: the pull of the cord, 12 N up,
and the weight, 12 N down. (c) The free-body diagram of the cord (its weight left out): the pull of the ceiling, 12 N
up, at its top, and the pull of the lamp, 12 N down, at its bottom. The pull of the cord on the lamp (b) and the pull
of the lamp on the cord (c) are an interaction pair: one small stroke each. All arrows to one scale.
"""

import numpy as np

from _s14_08a import LAMP_W, lamp, pair_marks

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.034                                # inches for each newton
F = K * LAMP_W

ALT = ("Three panels. (a) A lamp hangs from a ceiling on a cord. The words ceiling, cord and lamp name the parts. "
       "(b) Under the words on the lamp, a dot with an arrow up, marked pull of the cord, 12 N, and an arrow of "
       "the same length down, marked weight, 12 N. (c) Under the words on the cord, a short vertical line. From its "
       "top an arrow points up, marked pull of the ceiling, 12 N, and from its bottom an arrow of the same length "
       "points down, marked pull of the lamp, 12 N. The pull of the cord in (b) and the pull of the lamp in (c) "
       "carry one small stroke each.")


@figure("s14-08-lamp", size=(5.3, 2.0), panels=3, ratios=(0.75, 1.1, 1.15), alt=ALT)
def lamp_fig(a, b, c):
    top, low = 1.0, 0.35
    ph.ceiling(a, -0.35, 0.35, top)
    a.path([(0.0, top), (0.0, low)], color="ink", width=style.CTRL)
    lamp(a, (0.0, low), s=0.32)
    a.text((0.36, top), "ceiling", pos="right", gap=2)
    a.text((0.0, 0.5 * (top + low)), "cord", pos="right", gap=3)
    a.text((0.18, low - 0.2), "lamp", pos="right", gap=3)

    m = np.array([0.0, 0.45])
    b.text((0.0, 1.3), "on the lamp", pos="center")
    ph.force(b, m, (0.0, F), kind="tension")
    ph.force(b, m, (0.0, -F), kind="weight")
    b.point(m, r=1.8)
    pair_marks(b, m, (0.0, F))
    b.text(tuple(m + (0.0, F)), "pull of the cord, 12 N", pos="right", gap=4, color="series4")
    b.text(tuple(m + (0.0, -F)), "weight, 12 N", pos="right", gap=4, color="series1")

    c.text((0.0, 1.3), "on the cord", pos="center")
    up, dn = np.array([0.0, 0.62]), np.array([0.0, 0.28])
    c.path([tuple(up), tuple(dn)], color="ink", width=style.VECTOR)
    ph.force(c, up, (0.0, F), kind="tension")
    ph.force(c, dn, (0.0, -F), kind="tension")
    pair_marks(c, dn, (0.0, -F))
    c.text(tuple(up + (0.0, F)), "pull of the ceiling, 12 N", pos="right", gap=4, color="series4")
    c.text(tuple(dn + (0.0, -F)), "pull of the lamp, 12 N", pos="right", gap=4, color="series4")
