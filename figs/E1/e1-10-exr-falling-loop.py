"""E1, Chapter 10, fig:far-exr-falling-loop. A rectangular loop of width l, mass m and resistance R falls out of a
region of uniform field into the page; its upper side is still in the field (Problem far-falling-loop). Not to scale.
"""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph
from _e1_10 import b_grid

W = 1.4                        # the width l of the loop
H = 1.25                       # its height
YB = 0.0                       # the lower edge of the field
YTOP = 0.45                    # the upper side of the loop, in the field
X0, X1 = -1.15, 1.15           # the field region across
FTOP = 1.35                    # the top of the field region in the drawing
assert YTOP > YB > YTOP - H    # the upper side in the field, the lower side below it

ALT = ("A rectangular loop of wire hangs across the lower edge of a region with crosses for a uniform field into the "
       "page. Its upper side, of length l, is in the field and its lower side is below the field. An arrow v shows "
       "that the loop falls.")


def _skip(x, y):
    near_top = abs(y - YTOP) < 0.16 and -0.5 * W - 0.15 < x < 0.5 * W + 0.15
    near_side = abs(abs(x) - 0.5 * W) < 0.16 and y < YTOP + 0.1
    near_label = abs(y - (YTOP + 0.2)) < 0.1 and abs(x) < 0.5 * W + 0.1      # the dimension of l
    return near_top or near_side or near_label


@figure("e1-10-exr-falling-loop", size=(HALF, 2.4), alt=ALT)
def falling_loop(c):
    c.region([(X0, YB), (X1, YB), (X1, FTOP), (X0, FTOP)], color="accent", k=0.9)
    c.segment((X0 - 0.1, YB), (X1 + 0.1, YB), color="muted", width=style.CTRL, dash="dashed")
    b_grid(c, -0.9, 0.9, 0.2, 1.1, 0.45, sign=-1, r=0.07, skip=_skip)
    c.label((X1, FTOP - 0.25), r"\mathbf{B}", pos="right", color="accent", gap=3)
    c.polygon([(-0.5 * W, YTOP), (0.5 * W, YTOP), (0.5 * W, YTOP - H), (-0.5 * W, YTOP - H)], color="ink",
              width=style.CURVE)
    ph.dimension(c, (-0.5 * W, YTOP), (0.5 * W, YTOP), r"\ell", offset=0.2)
    c.arrow((0, YTOP - H - 0.08), (0, YTOP - H - 0.5), color="ink", width=style.VECTOR, label=r"\mathbf{v}",
            pos="right", at=0.6)
