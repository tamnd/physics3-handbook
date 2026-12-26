"""E3, Chapter 7, exr:ifr-tilt. M1 tilted by the small angle epsilon to the image M2' of M2, seen from the side of the
screen, with the arms equal at the middle.

(a) Not to scale: epsilon is drawn as 12 degrees, far too large. M1 crosses M2' at the middle, and the air between
them is a wedge whose thickness grows as epsilon times the distance from the line where they cross.
(b) The straight fringes on the screen: I / I_max = cos^2(2 pi epsilon y / lambda) across the mirror, in grey, six
spacings across; the value of epsilon is not shown.
"""

import math

import numpy as np

from _e3_07 import W, grey
from phb.figlib import figure, style

EPS = math.radians(12.0)     # drawn
HL = 1.5                    # the drawn half length of the mirrors
BW, BH = 2.4, 1.5           # the drawn size of the patch of fringes
NSP = 6                     # spacings across it
NSL = 480

ALT = ("Two panels. (a) A sketch, not to scale: the mirror M1 is tilted by a small angle epsilon to the image M2 "
       "prime. They cross at the middle, and the air between them forms a wedge. The angle is drawn far too large. "
       "(b) The screen shows straight, parallel dark and bright fringes, evenly spaced.")


@figure("e3-07-exr-tilt", size=(W(0.75), 1.9), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def exr_tilt(a, b):
    # ------------------------------------------------------------------------------------- (a) the wedge
    u = np.array([math.cos(EPS), math.sin(EPS)])
    p0, p1 = -HL * u, HL * u
    a.region([(-HL * math.cos(EPS), 0.0), (0.0, 0.0), tuple(p0)], color="muted", k=0.85)
    a.region([(0.0, 0.0), (HL * math.cos(EPS), 0.0), tuple(p1)], color="muted", k=0.85)
    a.segment((-HL, 0.0), (HL, 0.0), color="ink", width=1.6, dash="dashed")
    a.segment(p0, p1, color="ink", width=1.6)
    a.angle((0.0, 0.0), (1.0, 0.0), u, label=r"\varepsilon", r=40)
    a.label(p1, "M_1", pos="right", gap=3)
    a.label((-HL, 0.0), "M_2'", pos="left", gap=3)
    a.text((0.0, -0.45), "not to scale", pos="center")
    a.caption = "the wedge of air"
    # ------------------------------------------------------------------------------------- (b) the fringes
    ys = np.linspace(-BW / 2, BW / 2, NSL + 1)
    sp = BW / NSP
    for y0, y1 in zip(ys[:-1], ys[1:]):
        v = math.cos(math.pi * 0.5 * (y0 + y1) / sp) ** 2
        b.path([(y0, 0), (min(BW / 2, y1 + 0.004), 0), (min(BW / 2, y1 + 0.004), BH), (y0, BH)], color=None,
               fill=grey(v), closed=True)
    b.polygon([(-BW / 2, 0), (BW / 2, 0), (BW / 2, BH), (-BW / 2, BH)], color="ink", width=style.CONSTR)
    b.caption = "the fringes on the screen"
