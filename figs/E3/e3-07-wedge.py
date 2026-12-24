"""E3, Chapter 7, fig:ifr-wedge. The air wedge between two flat glass plates held apart at one end by a hair.

(a) Side view, the angle alpha drawn far larger than it is: light falls from above; the two plates touch at the left
and the hair holds them apart at the right, so the air gap grows in proportion to the distance from the contact.

(b) Top view, in light of one wavelength: straight fringes parallel to the line of contact, dark at the contact (the
reflection off the lower plate turns the wave over), one dark fringe each time the gap grows by lambda/2, so their
spacing is lambda / (2 alpha). The irradiance is drawn as I = sin^2(pi x / s) in grey, s the drawn spacing.
"""

import math

import numpy as np

from _e3_07 import W, grey, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

LP = 3.6                    # the drawn length of the plates
AL = 0.12                   # the drawn slope of the upper plate
TP = 0.22                   # the drawn thickness of a plate
XH = 3.35                   # where the hair is
SP = 0.5                    # the drawn fringe spacing in (b)
HB = 1.5                    # the drawn width of the plates seen from above
NSL = 360

ALT = ("Two panels. (a) A side view of two flat glass plates, the upper one tilted by a small angle alpha, drawn much "
       "too large. They touch at the left; at the right a hair holds them apart, so a thin wedge of air lies between "
       "them. Light falls on them from above. (b) A top view of the plates: straight dark and bright fringes run "
       "parallel to the edge where the plates touch, which is dark. The spacing between neighbouring dark fringes "
       "is marked lambda over 2 alpha.")


@figure("e3-07-wedge", size=(W(1.0), 2.0), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def wedge(a, b):
    # ------------------------------------------------------------------------------------- (a) side view
    th = math.atan(AL)
    u = np.array([math.cos(th), math.sin(th)])
    n = np.array([-math.sin(th), math.cos(th)])
    a.path([(0, 0), (LP, 0), (LP, -TP), (0, -TP)], color="ink", width=style.CTRL, fill="muted!40", closed=True)
    top = [np.zeros(2), LP * u, LP * u + TP * n, TP * n]
    a.path(top, color="ink", width=style.CTRL, fill="muted!40", closed=True)
    rh = AL * XH / (1 + math.sqrt(1 + AL ** 2))      # a hair that touches both plates
    yh = rh
    a.circle((XH, yh), rh, color="ink", width=style.CTRL, fill="ink!75")
    for x in (0.9, 1.7, 2.5):
        y0 = x * AL + TP / math.cos(th)
        ray(a, (x, y0 + 0.75), (x, y0), width=style.VECTOR, at=0.6)
    a.text((1.7, AL * 1.7 + TP + 0.75), "light", pos="above", gap=2)
    a.angle((0, 0), (1, 0), u, r=40)
    a.segment((0.85, 0.05), (0.75, -0.55), color="muted", width=style.CONSTR)
    a.label((0.75, -0.55), r"\alpha", pos="below", gap=1)
    a.segment((2.2, 0.5 * 2.2 * AL), (2.55, -0.55), color="muted", width=style.CONSTR)
    a.text((2.55, -0.55), "air", pos="below", gap=1)
    a.segment((XH + 0.05, yh - 0.05), (XH + 0.45, -0.55), color="muted", width=style.CONSTR)
    a.text((XH + 0.45, -0.55), "hair", pos="below", gap=1)
    a.caption = "side view"
    # ------------------------------------------------------------------------------------- (b) top view
    edges = np.linspace(0, LP, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        v = math.sin(math.pi * 0.5 * (e0 + e1) / SP) ** 2
        x1 = min(LP, e1 + 0.004)
        b.path([(e0, 0), (x1, 0), (x1, HB), (e0, HB)], color=None, fill=grey(v), closed=True)
    b.path([(0, 0), (LP, 0), (LP, HB), (0, HB)], color="ink", width=style.CTRL, closed=True)
    for x in (2 * SP, 3 * SP):
        b.segment((x, HB), (x, HB + 0.3), color="muted", width=style.CONSTR)
    b.arrow((2 * SP, HB + 0.22), (3 * SP, HB + 0.22), color="muted", width=style.CONSTR, both=True)
    b.label((3 * SP, HB + 0.22), r"\lambda/(2\alpha)", pos="right", gap=3)
    b.segment((0.0, 0.0), (0.0, -0.25), color="muted", width=style.CONSTR)
    b.text((0.0, -0.25), "contact", pos="below", gap=1)
    b.caption = "top view"
