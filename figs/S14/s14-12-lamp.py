"""S14, Chapter 12, fig:spr-lamp (03-spr-tension, ex:spr-lamp). (a) A lamp of 12 N (LAMP_W of _s14_12a.py) hangs at
rest from two equal ropes, each L = 0.50 m long, with a rise h = 0.30 m and a run d = 0.40 m to its hook (drawn at S
inches for each metre). (b) The scale drawing on squared paper, one square for each 2 N (1 cm for 2 N in the text): the
weight, 6 squares down; from its tip the pull of the right rope, 3 squares up for each 4 across; back to the start the
pull of the left rope. Each pull is 5 squares long, 10 N.
"""

import numpy as np

from _s14_08a import lamp
from _s14_12a import LAMP_SCALE, LAMP_T, LAMP_W, ROPE_D, ROPE_H, ROPE_L

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (LAMP_W, ROPE_L, ROPE_H, ROPE_D, LAMP_SCALE, LAMP_T) == (12.0, 0.50, 0.30, 0.40, 2.0, 10.0)

ALT = ("Two panels. (a) Two hooks in a ceiling. From each hook a rope runs down and inward to a ring above a lamp "
       "that hangs in the middle. Dimension arrows on the right rope show its rise, 0.30 m, and its run, 0.40 m, and "
       "the rope is marked 0.50 m. (b) A triangle of three arrows on squared paper. The weight, marked F g equals 12 N, "
       "points straight down, six squares long. From its tip the pull of the right rope points up and to the right, "
       "three squares up for four across. From there the pull of the left rope points up and to the left, back to the "
       "start. Each pull is marked F T equals 10 N. The words one square: 2 N stand under the grid.")

S = 3.6                  # inches of drawing for each metre in (a)
Q = 0.2                  # inches for each square in (b)


@figure("s14-12-lamp", size=(5.25, 2.3), panels=2, ratios=(1.0, 1.0), alt=ALT)
def lamp_fig(a, b):
    top = 1.9
    ring = np.array([0.0, top - ROPE_H * S])
    hooks = [ring + (-ROPE_D * S, ROPE_H * S), ring + (ROPE_D * S, ROPE_H * S)]
    ph.ceiling(a, -ROPE_D * S - 0.25, ROPE_D * S + 0.25, top)
    for hk in hooks:
        ph.rope(a, [tuple(hk), tuple(ring)])
    a.circle(tuple(ring - (0, 0.025)), 0.025, color="ink", width=style.CTRL)
    a.path([tuple(ring - (0, 0.05)), tuple(ring - (0, 0.15))], color="ink", width=style.CTRL)
    lamp(a, tuple(ring - (0, 0.15)), s=0.4)
    xr = hooks[1][0]
    ph.dimension(a, (xr + 0.12, top), (xr + 0.12, ring[1]), label=r"0.30\,\mathrm{m}", offset=0.0)
    a.path([(xr, ring[1]), (xr + 0.2, ring[1])], color="muted", width=style.CONSTR)
    a.path([tuple(ring), (xr, ring[1])], color="muted", dash="dashed")
    a.label((0.5 * (ring[0] + xr), ring[1]), r"0.40\,\mathrm{m}", pos="below", gap=3)
    mid = 0.5 * (ring + hooks[1])
    a.label(tuple(mid), r"0.50\,\mathrm{m}", pos="above left", gap=2)
    a.view(-1.75, 2.35, 0.6, 2.05)

    nx, ny = 5, 7
    for i in range(nx + 1):
        b.path([(i * Q, 0.0), (i * Q, ny * Q)], color="light", width=style.GRID)
    for j in range(ny + 1):
        b.path([(0.0, j * Q), (nx * Q, j * Q)], color="light", width=style.GRID)
    A = np.array([Q, 6.5 * Q])
    B = A + (0.0, -6 * Q)
    C = B + (4 * Q, 3 * Q)
    ph.force(b, A, B - A, kind="weight")
    ph.force(b, B, C - B, kind="tension")
    ph.force(b, C, A - C, kind="tension")
    b.label((0.0, 0.5 * (A + B)[1]), r"F_g = 12\,\mathrm{N}", pos="left", gap=4, color="series1")
    b.label((nx * Q, 0.5 * (B + C)[1]), r"F_T = 10\,\mathrm{N}", pos="right", gap=4, color="series4")
    b.label((nx * Q, 0.5 * (C + A)[1]), r"F_T = 10\,\mathrm{N}", pos="right", gap=4, color="series4")
    b.text((nx * Q / 2, 0.0), "one square: 2 N", pos="below", gap=4)
    b.view(-0.9, 2.0, -0.35, 1.5)
