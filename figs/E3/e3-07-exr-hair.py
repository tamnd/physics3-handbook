"""E3, Chapter 7, exr:ifr-hair. Two glass slides 75.0 mm long touch at one end; a hair at the other end holds them
apart, so a wedge of air lies between them. Seen from above in sodium light of 589 nm.

(a) The side view, not to scale (the wedge angle is drawn far too large), with the length 75.0 mm and the hair.
(b) A 10.0 mm stretch of the fringes seen from above: 41 dark fringes, the first and the last 10.0 mm apart, so 40
spacings of 0.250 mm, as the exercise gives them; drawn as grey, sin^2(pi x / spacing).
"""

import math

import numpy as np

from _e3_07 import W, grey
from phb.figlib import figure, style
from phb.figlib import physics as ph

LEN = 4.0                   # the drawn length of a slide
TS = 0.12                   # the drawn thickness of a slide
GAP = 0.45                  # the drawn height of the hair
NDARK = 41
SPAN = 10.0                 # mm, from the first dark fringe to the last
SP = SPAN / (NDARK - 1)
assert round(SP, 3) == 0.250
BW = 3.6                    # the drawn length of the strip of fringes
HB = 0.35                   # its drawn height
NSL = 720

ALT = ("Two panels. (a) A side view, not to scale, of two glass slides 75.0 millimetres long. They touch at the left "
       "end; at the right end a hair lies between them, so the upper slide tilts up and a thin wedge of air lies "
       "between them. (b) Seen from above in light of 589 nanometres, a strip of straight dark and bright fringes "
       "running across the slides: 41 dark fringes, with the first and the last 10.0 millimetres apart.")


@figure("e3-07-exr-hair", size=(W(0.75), 2.9), panels=2, cols=1, share=False, alt=ALT)
def exr_hair(a, b):
    # ------------------------------------------------------------------------------------- (a) side view
    a.path([(0, -TS), (LEN, -TS), (LEN, 0), (0, 0)], color="ink", width=style.CTRL, fill="muted!30", closed=True)
    ang = math.atan2(GAP, LEN - 0.25)
    u = np.array([math.cos(ang), math.sin(ang)])
    nrm = np.array([-u[1], u[0]])
    o = np.array([0.0, 0.0])
    top = [o, o + LEN * u, o + LEN * u + TS * nrm, o + TS * nrm]
    a.path(top, color="ink", width=style.CTRL, fill="muted!30", closed=True)
    rh = GAP / 2
    a.circle((LEN - 0.25, rh), rh * 0.92, color="ink", width=style.CTRL, fill="ink")
    a.segment((LEN - 0.25 + 0.12, rh + 0.12), (LEN + 0.35, 0.75), color="muted", width=style.CONSTR)
    a.text((LEN + 0.35, 0.75), "hair", pos="right", gap=2)
    ph.dimension(a, (LEN, -TS), (0, -TS), r"75.0\ \mathrm{mm}", offset=0.25)
    a.caption = "side view"
    # ------------------------------------------------------------------------------------- (b) from above
    x0 = 0.0
    k = BW / (SPAN + SP)    # drawing units per mm; half a spacing of margin at each end
    edges = np.linspace(-SP / 2, SPAN + SP / 2, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        v = math.sin(math.pi * 0.5 * (e0 + e1) / SP) ** 2
        xa, xb = x0 + k * (e0 + SP / 2), x0 + k * (min(SPAN + SP / 2, e1 + 0.01) + SP / 2)
        b.path([(xa, 0), (xb, 0), (xb, HB), (xa, HB)], color=None, fill=grey(v), closed=True)
    b.path([(x0, 0), (x0 + BW, 0), (x0 + BW, HB), (x0, HB)], color="ink", width=style.CONSTR, closed=True)
    xf, xl = x0 + k * (SP / 2), x0 + k * (SPAN + SP / 2)
    for xv in (xf, xl):
        b.segment((xv, -0.05), (xv, -0.3), color="muted", width=style.CONSTR)
    ph.dimension(b, (xl, -0.25), (xf, -0.25), r"10.0\ \mathrm{mm}")
    b.caption = r"from above, in $589\ \mathrm{nm}$ light"
