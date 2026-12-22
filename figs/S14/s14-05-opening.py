"""S14, Chapter 5, fig:tdm-opening. A ball rolls off a table 0.80 m high at 1.5 m/s, with no air (made up, drawn to
scale). The ball is drawn every 0.1 s from the edge (0 to 0.4 s), on its dashed path, and the cross is the landing mark
at R = 0.606 m from the foot of the edge (TABLE of _s14_05a); the distance is marked with a question mark, the
question of the chapter. Scale: 2.2 in per metre. The open arrow is the velocity at the edge, 0.3 in per m/s.
"""

import numpy as np

from _s14_05a import STROBE_TS, TABLE_H, TABLE_R, TABLE_T, TABLE_V, open_arrow, table_xy

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 2.2          # in per metre
U = 0.3          # in per m/s
R = 0.06         # the radius of the ball, in

ALT = ("A table seen from the side, with its top on the left and its right edge in the middle of the picture. A "
       "dimension line beside the table is marked 0.80 m. Five balls show the ball at equal times after it leaves "
       "the edge, on a dashed curve that goes right and down to the floor. At the first ball an open arrow points to "
       "the right, marked 1.5 m/s. The gaps across between the balls are equal, and the gaps down grow. On the floor "
       "a cross is marked landing mark, and a dimension line from the foot of the table to the cross is marked with a "
       "question mark.")


def at(t):
    x, y = table_xy(t)
    return K * x, K * y + R


@figure("s14-05-opening", size=(5.2, 2.4), alt=ALT)
def opening(c):
    top = K * TABLE_H
    ph.ground(c, -2.2, 2.4, 0.0)
    c.path([(-2.0, top), (0.0, top), (0.0, top - 0.1), (-2.0, top - 0.1)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!35")
    for x in (-1.85, -0.15):
        c.path([(x - 0.04, top - 0.1), (x + 0.04, top - 0.1), (x + 0.04, 0.0), (x - 0.04, 0.0)], color="ink",
               width=style.CTRL, closed=True, fill="muted!35")
    ph.dimension(c, (-2.15, 0.0), (-2.15, top), r"0.80\,\mathrm{m}")
    ts = np.linspace(0.0, TABLE_T, 60)
    c.path([at(t) for t in ts], color="muted", width=style.CONSTR, dash="dashed")
    for t in STROBE_TS:
        c.circle(at(t), R, color="ink", width=style.CTRL, fill="accent!60")
    x0, y0 = at(0.0)
    open_arrow(c, (x0 + R + 0.03, y0 + 0.2), (x0 + R + 0.03 + U * TABLE_V, y0 + 0.2), w=0.035, head=0.13)
    c.label((x0 + R + 0.03 + U * TABLE_V, y0 + 0.2), r"1.5\,\mathrm{m/s}", pos="right", gap=3)
    xr = K * TABLE_R
    c.path([(xr - 0.07, -0.07), (xr + 0.07, 0.07)], color="accent", width=style.CURVE)
    c.path([(xr - 0.07, 0.07), (xr + 0.07, -0.07)], color="accent", width=style.CURVE)
    c.text((xr + 0.12, 0.08), "landing mark", pos="above right")
    ph.dimension(c, (0.0, -0.28), (xr, -0.28), "?")
