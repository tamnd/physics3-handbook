"""F3, Chapter 6, fig:dvc-stencil. The stencil of five points of eq:dvc-central.

The four neighbours E, W, N and S of the centre at the steps Delta x and Delta y, each with a vector of the grid
(the same vectors in both panels, units of the drawing). (a) The divergence uses the component of each vector along
the line from the centre, outward: v_x at E and -v_x at W, v_y at N and -v_y at S. (b) The curl uses the component
across that line, counterclockwise: v_y at E and -v_y at W, -v_x at N and v_x at S.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

DX, DY = 1.0, 0.85
PTS = {"E": (DX, 0.0), "W": (-DX, 0.0), "N": (0.0, DY), "S": (0.0, -DY)}
VEC = {"E": (0.45, 0.35), "W": (0.2, -0.45), "N": (-0.5, 0.15), "S": (0.4, -0.3)}
OUT = {"E": (1, 0), "W": (-1, 0), "N": (0, 1), "S": (0, -1)}
ROUND = {"E": (0, 1), "W": (0, -1), "N": (-1, 0), "S": (1, 0)}
for k in PTS:
    assert OUT[k][0] * ROUND[k][1] - OUT[k][1] * ROUND[k][0] > 0     # the round direction is counterclockwise

ALT = ("Two drawings of a centre point with four neighbours, E to the right, W to the left, N above and S below, "
       "each with a black arrow of the field in some direction. (a) At each neighbour a coloured arrow shows the "
       "part of the field along the line from the centre. (b) At each neighbour a coloured arrow shows the part of "
       "the field across that line, in the counterclockwise sense.")


@figure("f3-06-stencil", size=(WIDE, 2.0), panels=2, alt=ALT)
def stencil(a, b):
    for c, dirs in ((a, OUT), (b, ROUND)):
        c.view(-1.65, 1.65, -1.4, 1.4)
        c.segment(PTS["W"], PTS["E"], color="muted", width=style.CONSTR)
        c.segment(PTS["S"], PTS["N"], color="muted", width=style.CONSTR)
        c.point((0, 0), r=1.8, hollow=True)
        for k, p in PTS.items():
            p = np.array(p)
            v, d = np.array(VEC[k]), np.array(dirs[k], float)
            c.arrow(p, p + v, color="ink", width=style.VECTOR)
            c.arrow(p, p + (v @ d) * d, color="accent", width=style.CURVE)
            c.point(p, r=1.6)
            c.label(p, k, pos={"E": "below right", "W": "below left", "N": "right", "S": "below left"}[k],
                    gap=4)
    a.label((DX / 2, 0), "\\Delta x", pos="below", gap=3)
    a.label((0, -DY / 2), "\\Delta y", pos="right", gap=3)
    a.caption = "divergence"
    b.caption = "curl"
