"""E1, Chapter 13, fig:emw-poynting-wire. The energy flows into a resistor from the side.

A straight wire along +x (to the right) with the current I. E is along the wire, inside and just outside. B circles
the wire by the right-hand rule: with I to the right and the page in the plane of the wire, B is out of the page
above the wire and into it below. S = E x B / mu0: above, x-hat x z-hat = -y-hat (down, to the axis); below,
x-hat x (-z-hat) = +y-hat (up, to the axis). (b) The end view, with the current out of the page: B counterclockwise,
E out of the page, and S = z-hat x phi-hat = -r-hat, toward the axis from every side.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from _e1_13 import S_COLOR, S_WIDTH, into, outof

X, Z = np.array([1, 0, 0]), np.array([0, 0, 1])
assert tuple(np.cross(X, Z)) == (0, -1, 0)             # above: S down, toward the axis
assert tuple(np.cross(X, -Z)) == (0, 1, 0)             # below: S up, toward the axis
for t in np.linspace(0, 2 * math.pi, 7):
    rhat = np.array([math.cos(t), math.sin(t), 0])
    phat = np.array([-math.sin(t), math.cos(t), 0])
    assert np.allclose(np.cross(Z, phat), -rhat)        # end view: S toward the axis

W = 0.36                     # half the thickness of the wire in the drawing

ALT = ("Two panels. The first shows a horizontal wire with a resistor section, the current I to the right and the "
       "field E along the wire inside it. Above the wire, circles with dots show B out of the page; below it, circles "
       "with crosses show B into the page. Arrows S above the wire point down to it and arrows S below the wire "
       "point up to it. The second shows the wire end on as a circle with a dot for the current out of the page, "
       "a circle of B going counterclockwise around it, and arrows S from every side pointing to the centre.")


@figure("e1-13-poynting-wire", size=(FULL, 2.3), panels=2, alt=ALT)
def poynting_wire(a, b):
    a.view(-3.3, 3.3, -1.8, 1.8)
    a.segment((-3.2, 0), (-1.8, 0), color="ink", width=style.CURVE)
    a.segment((1.8, 0), (3.2, 0), color="ink", width=style.CURVE)
    a.rounded_rect(-1.8, -W, 1.8, W, 0.08, color="ink", width=style.VECTOR, fill="light")
    a.arrow((-3.1, 0.12), (-2.2, 0.12), color="ink", width=style.VECTOR, label="I", pos="above")
    a.arrow((-1.0, 0), (0.6, 0), color="ink", width=style.VECTOR, label="\\mathbf{E}", pos="right")
    for x in (-1.5, -0.3, 0.9):
        outof(a, (x + 0.3, 1.3), r=0.13, color="accent", width=style.CTRL)
        into(a, (x + 0.3, -1.3), r=0.13, color="accent", width=style.CTRL)
    a.label((1.5, 1.3), "\\mathbf{B}", pos="right", color="accent")
    for x in (-1.2, 0.0, 1.2):
        a.arrow((x, 1.1), (x, W + 0.05), color=S_COLOR, width=S_WIDTH)
        a.arrow((x, -1.1), (x, -W - 0.05), color=S_COLOR, width=S_WIDTH)
    a.label((-1.2, 0.75), "\\mathbf{S}", pos="left", color=S_COLOR)
    a.caption = "side view"

    b.view(-1.9, 1.9, -1.8, 1.8)
    b.circle((0, 0), 0.4, color="ink", width=style.VECTOR, fill="light")
    outof(b, (0, 0), r=0.14, color="ink")
    b.arc((0, 0), 1.05, 10, 350, color="accent", width=style.VECTOR, arrow="->")
    b.label((1.05 * math.cos(math.radians(60)), 1.05 * math.sin(math.radians(60))), "\\mathbf{B}", pos="above right",
            color="accent")
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        u = np.array([math.cos(t), math.sin(t)])
        b.arrow(1.6 * u, 0.5 * u, color=S_COLOR, width=S_WIDTH)
    b.label(1.6 * np.array([math.cos(math.radians(202.5)), math.sin(math.radians(202.5))]), "\\mathbf{S}",
            pos="left", color=S_COLOR)
    b.caption = "end view"
