"""F3, Chapter 5, fig:grd-parcel. The net push of the pressure on a small box of air.

(a) A box of the sides dx, dy and dz, drawn in an oblique view, with the push of the air on its left face,
p(x) dy dz, to the right, and the smaller push on its right face, p(x + dx) dy dz, to the left: the pressure falls
along x, and the net push is -(dp/dx) dV along +x. (b) The same box in still air: the push on the bottom face is
larger than the push on the top face, and their difference, the net push of the pressure (accent), is up and holds up
the weight rho g dV (down).
"""

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

W, H, DEP = 1.2, 1.0, (0.45, 0.3)          # the box in the drawing: width, height and the offset of the back face

ALT = ("(a) A small box of air drawn in perspective, with its side d x marked. A long arrow from the "
       "left pushes on its left face, labelled p of x d y d z, and a shorter arrow from the right pushes on its "
       "right face, labelled p of x plus d x, d y d z. (b) The same box. A long arrow from below pushes up on its "
       "bottom face and a shorter arrow from above pushes down on its top face. From the middle of the box a "
       "coloured arrow, the net push of the pressure, points up, and an arrow of the same length, the weight rho "
       "g d V, points down.")


def box(c):
    d = np.array(DEP)
    front = [(0, 0), (W, 0), (W, H), (0, H)]
    c.path(front, color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.88))
    c.path([(0, H), (0, H) + d, (W, H) + d, (W, H)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("ink", 0.8))
    c.path([(W, 0), (W, 0) + d, (W, H) + d, (W, H)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("ink", 0.72))


@figure("f3-05-parcel", size=(WIDE, 1.9), panels=2, ratios=(1.45, 1.0), alt=ALT)
def parcel(a, b):
    box(a)
    d = np.array(DEP)
    ph.dimension(a, (0, 0), (W, 0), r"\mathrm{d}x", offset=-0.22)
    y = 0.5 * H
    a.path([(-1.25, y), (-0.02, y)], color="ink", width=style.CURVE, arrow="->")
    a.label((-0.65, y), r"p(x)\,\mathrm{d}y\,\mathrm{d}z", pos="above", size="footnotesize")
    xr = W + 0.5 * d[0]
    yr = y + 0.5 * d[1]
    a.path([(xr + 1.02, yr), (xr + 0.02, yr)], color="ink", width=style.CURVE, arrow="->")
    a.label((xr + 1.15, yr), r"p(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z", pos="above",
            size="footnotesize")
    a.caption = "the push along $x$"

    box(b)
    cx = 0.22 * W
    b.path([(cx, -0.95), (cx, -0.02)], color="ink", width=style.CURVE, arrow="->")
    b.path([(cx + 0.5 * d[0], H + 0.5 * d[1] + 0.64), (cx + 0.5 * d[0], H + 0.5 * d[1] + 0.02)], color="ink",
           width=style.CURVE, arrow="->")
    m = np.array([0.72 * W, 0.5 * H])
    b.path([m, m + (0, 0.62)], color="accent", width=style.CURVE, arrow="->")
    b.path([m, m - (0, 0.62)], color="ink", width=style.CURVE, arrow="->")
    b.point(m)
    b.label(m + (0, 0.62), r"-(\partial p/\partial z)\,\mathrm{d}V", pos="above right", color="accent",
            size="footnotesize", halo=True)
    b.label(m - (0, 0.62), r"\rho g\,\mathrm{d}V", pos="below right", size="footnotesize")
    b.caption = "still air"
