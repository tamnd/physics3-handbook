"""S15, Chapter 1, fig:fan-picture (ex:fan-picture). (a) A framed picture on a wall, hung from one nail by two
strings tied at its top corners; each string rises to the nail at 20 degrees above the horizontal, marked by an arc
and a dotted horizontal line. (b) The free-body diagram of the picture as a dot, to scale: its weight F_g = 19.62 N
down, and the two tensions F_T = 28.7 N, each at 20 degrees above the horizontal, up and to the left and up and to
the right, with their upward components (9.81 N each) and horizontal components (27.0 N each) dashed (PIC_* of
_s15_01a.py).
"""

import numpy as np

from _s15_01a import PIC_FG, PIC_FT, PIC_T, cosd, parts, sind, tand, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.035                      # units of the drawing in (b) for each newton

ALT = ("Two panels. (a) A framed picture hangs on a wall. Two strings run from its top corners up to one nail in "
       "the middle above it. A dotted horizontal line starts at the top left corner, and an arc between it and the "
       "left string is marked 20 degrees. (b) A dot with three solid arrows from it. One points straight down, "
       "marked F g. Two longer arrows, each marked F T, point up and to the left and up and to the right, each at "
       "20 degrees above the horizontal. From the dot, dashed arrows show the components of each tension: a short "
       "one straight up, and one to each side along the horizontal. Dotted lines join their tips to the tips of the "
       "tensions.")


@figure("s15-01-picture", size=(5.2, 2.0), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def picture(a, b):
    a.caption = "the picture on the wall"
    b.caption = "the free-body diagram"
    w, h = 1.6, 1.05
    top = 0.0
    nail = np.array([0.0, top + (w / 2) * tand(PIC_T)])
    a.path([(-w / 2, top - h), (w / 2, top - h), (w / 2, top), (-w / 2, top)], color="ink", width=style.VECTOR,
           closed=True, fill="muted!15")
    a.path([(-w / 2 + 0.1, top - h + 0.1), (w / 2 - 0.1, top - h + 0.1), (w / 2 - 0.1, top - 0.1),
            (-w / 2 + 0.1, top - 0.1)], color="ink", width=style.CTRL, closed=True, fill="muted!35")
    ph.rope(a, [(-w / 2, top), tuple(nail), (w / 2, top)])
    a.circle(tuple(nail), 0.035, color="ink", fill="ink")
    a.path([(-w / 2, top), (-w / 2 + 0.75, top)], color="muted", width=style.CONSTR, dash="dotted")
    a.angle((-w / 2, top), (-w / 2 + 0.75, top), tuple(nail), r"20^\circ", r=40)

    P = np.array([0.0, 0.0])
    tg = ph.force(b, P, (0.0, -K * PIC_FG), kind="weight")
    b.label(tuple(tg), "F_g", pos="right", gap=4, color="series1")
    for t, side in ((180.0 - PIC_T, "left"), (PIC_T, "right")):
        v = K * PIC_FT * unit(t)
        tip = ph.force(b, P, v, kind="tension")
        b.label(tuple(tip), "F_T", pos="above " + side, gap=3, color="series4")
        parts(b, P, v, color="series4")
    b.point(tuple(P))
