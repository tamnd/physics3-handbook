"""M2, Chapter 5, fig:chn-exr-shape (exr:chn-shape-read). Seven beads on a cord between two posts at the largest swing
of mode 3 of N = 7: y_j = A sin(3 j pi/8) with A = 3 cm, i.e. 2.77, 2.12, -1.15, -3.00, -1.15, 2.12, 2.77 cm, on a
grid of horizontal lines 1 cm apart. The bead spacing is drawn as 2 cm; the grid has no vertical lines, so that
nothing in the figure sets the scale along the cord (the exercise gives 10 cm)."""

import math

from _m2_05 import post
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Seven beads on a cord between two posts, in front of horizontal grid lines 1 centimetre apart. The cord "
       "runs straight from bead to bead. Counting the grid lines from the line of the posts, the beads are at "
       "about 2.8 above, 2.1 above, 1.2 below, 3.0 below, 1.2 below, 2.1 above and 2.8 above.")

N, A, DX = 7, 3.0, 2.0


@figure("m2-05-exr-shape", size=(FULL * 0.8, 2.4), alt=ALT)
def exr_shape(c):
    L = (N + 1) * DX
    c.view(-0.9, L + 0.9, -4.6, 4.2)
    for y in range(-4, 5):
        c.path([(-0.6, y), (L + 0.6, y)], color="light", width=style.GRID)
    pts = [(0, 0)] + [(j * DX, A * math.sin(3 * j * math.pi / 8)) for j in range(1, N + 1)] + [(L, 0)]
    c.path(pts, color="ink", width=0.8)
    for p in pts[1:-1]:
        ph.ball(c, p, 0.22)
    post(c, 0, -4.4, 1.0, w=0.4)
    post(c, L, -4.4, 1.0, w=0.4)
    ph.dimension(c, (L + 0.6, 1), (L + 0.6, 0), r"1\ \mathrm{cm}")
