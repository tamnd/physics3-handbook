"""F4, Chapter 12, fig:tns-lab-setup. How the phone is hung for the lab, in units of 10 cm.

(a) From the front: a shelf 2.5 cm thick, a ruler on it held by two books, and two threads tied 6.0 cm apart. The
threads are 50 cm long, drawn 14.5 cm with a break. The phone, 7.16 cm by 14.76 cm, hangs with its long edge upright,
the threads taped to its top end 3.0 cm each side of the middle, 5.8 mm from its sides.
(b) From the side: the ruler sticks out 3 cm past the edge of the shelf, the thread hangs from it, and the tape holds
it halfway through the thickness, 7.8 mm, so the phone hangs straight.
(c) From a corner: a straw 7 cm long taped across the corner, the threads 3.0 cm each side of the corner, the
diagonal upright (dashed) and 25.9 degrees from the long edge, and the axes x and y of the gyroscope.
"""

import math

import numpy as np

from _f4_12 import DIAG, PA, PB, PC, TD, hung, phone

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

SH, DROP = 0.25, 1.45
W, H, TH = 10 * PB, 10 * PA, 10 * PC
assert round((PB / 2 - TD / 2) * 1000, 1) == 5.8 and round(TD * 10, 2) == 0.6


ALT = ("(a) A shelf seen from the front with a ruler lying on it under two books. Two threads hang from the ruler "
       "6.0 centimetres apart, 50 centimetres long but drawn shorter, and hold the phone by its top end, its long "
       "edge upright. (b) The same seen from the side: the ruler sticks out past the shelf, and the thread holds "
       "the thin phone at the middle of its thickness. (c) The phone hangs from a corner by a short straw taped "
       "across it, the threads tied to the straw. The upright line through the corner, dashed, runs along the "
       "diagonal of the phone, at the angle theta of about 26 degrees from the long edge. Small arrows x and y at "
       "the centre show the axes of the gyroscope, along the short and the long edge.")


def tape(c, p):
    c.path([(p[0] - 0.05, p[1] - 0.07), (p[0] + 0.05, p[1] - 0.07), (p[0] + 0.05, p[1] + 0.05),
            (p[0] - 0.05, p[1] + 0.05)], color="ink", width=style.CONSTR, closed=True, fill=tint("ink", 0.55))


def brk(c, x, y):
    for dy in (-0.03, 0.03):
        c.path([(x - 0.07, y + dy - 0.03), (x + 0.07, y + dy + 0.03)], color="ink", width=style.CONSTR)


@figure("f4-12-lab-setup", size=(FULL, 2.7), panels=3, ratios=(1.5, 0.75, 1.0), alt=ALT)
def setup(a, b, c):
    a.path([(-1.3, 0), (1.3, 0), (1.3, SH), (-1.3, SH)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.8))
    a.path([(-1.05, SH), (1.05, SH), (1.05, SH + 0.03), (-1.05, SH + 0.03)], color="ink", width=style.CONSTR,
           closed=True, fill=tint("ink", 0.6))
    for x0, x1, h in ((-1.15, -0.6, 0.32), (0.6, 1.1, 0.26)):
        a.path([(x0, SH + 0.03), (x1, SH + 0.03), (x1, SH + 0.03 + h), (x0, SH + 0.03 + h)], color="ink",
               width=style.CTRL, closed=True, fill=tint("ink", 0.9))
    top = -DROP
    for s in (-1, 1):
        a.path([(s * TD * 5, SH + 0.03), (s * TD * 5, top)], color="ink", width=style.CONSTR)
        brk(a, s * TD * 5, -0.75)
        tape(a, (s * TD * 5, top))
    phone(a, W, H, 0.0, (0.0, top - H / 2))
    ph.dimension(a, (-TD * 5, -0.32), (TD * 5, -0.32), "6.0\\,\\mathrm{cm}", offset=0.0)
    ph.dimension(a, (0.62, SH), (0.62, top), "50\\,\\mathrm{cm}", offset=0.0)
    a.caption = "long edge upright"

    b.path([(-0.9, 0), (0, 0), (0, SH), (-0.9, SH)], color="ink", width=style.CTRL, closed=True,
           fill=tint("ink", 0.8))
    b.path([(-0.75, SH), (0.3, SH), (0.3, SH + 0.03), (-0.75, SH + 0.03)], color="ink", width=style.CONSTR,
           closed=True, fill=tint("ink", 0.6))
    b.path([(-0.85, SH + 0.03), (-0.35, SH + 0.03), (-0.35, SH + 0.35), (-0.85, SH + 0.35)], color="ink",
           width=style.CTRL, closed=True, fill=tint("ink", 0.9))
    xt = 0.18
    b.path([(xt, SH), (xt, top)], color="ink", width=style.CONSTR)
    brk(b, xt, -0.75)
    b.path([(xt - TH / 2, top), (xt + TH / 2, top), (xt + TH / 2, top - H), (xt - TH / 2, top - H)], color="ink",
           width=style.CTRL, closed=True, fill=tint("ink", 0.75))
    tape(b, (xt, top))
    b.caption = "from the side"

    centre = hung(c, 1, 0.55)
    c.arc((0, 0), 0.5, -90.0, -90.0 + DIAG, color="ink", width=style.CTRL)
    m = math.radians(-90.0 + DIAG / 2)
    c.label(0.5 * np.array([math.cos(m), math.sin(m)]), "\\theta", pos=-90.0 + DIAG / 2, size="small", gap=2)
    c.caption = "from a corner"
    assert round(float(-centre[1]) / 5, 4) == round(math.hypot(PA, PB), 4)
