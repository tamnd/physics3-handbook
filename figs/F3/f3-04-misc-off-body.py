"""F3, Chapter 4, fig:mul-misc-off-body. Three bodies whose centre of mass (accent dot) is off the body.

(a) A thin ring of radius R: the centre of mass is its centre, in the empty middle. (b) A wire bent into the upper half
of a circle of radius R: the centre of mass is on the axis of symmetry at 2R/pi = 0.637R above the centre (the mean of
R sin(phi) over the arc, computed by quadrature and asserted), inside the empty half disc. (c) An L of card with the
outer corner at the origin, the rectangles [0, 10] x [0, 2] and [0, 2] x [2, 10] in cm: the centre of mass is at
(20 x 5 + 16 x 1)/36 = 3.222 cm in both coordinates (asserted), in the empty corner, since the card ends 2 cm from the
outer edges. The bodies are grey; the arm length 10 cm and the width 2 cm are marked.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

PHI = np.linspace(0, math.pi, 20001)
Y_WIRE = float(np.trapezoid(np.sin(PHI), PHI)) / math.pi            # in units of R
assert abs(Y_WIRE - 2 / math.pi) < 1e-8 and round(2 / math.pi, 3) == 0.637
RECTS = ((0, 10, 0, 2), (0, 2, 2, 10))                                # x0, x1, y0, y1 in cm
MASS = [(x1 - x0) * (y1 - y0) for x0, x1, y0, y1 in RECTS]
XL = sum(m * (x0 + x1) / 2 for m, (x0, x1, _, _) in zip(MASS, RECTS, strict=True)) / sum(MASS)
YL = sum(m * (y0 + y1) / 2 for m, (_, _, y0, y1) in zip(MASS, RECTS, strict=True)) / sum(MASS)
assert MASS == [20, 16] and abs(XL - (20 * 5 + 16 * 1) / 36) < 1e-12 and abs(XL - YL) < 1e-12
assert round(XL, 3) == 3.222 and XL > 2 and YL > 2                    # off the card
BODY = tint("ink", 0.72)
T = 0.07                                                              # the half width of the ring and the wire (R)

ALT = ("Three bodies in grey, each with its centre of mass as an accent dot. (a) A thin ring of radius R; the dot is "
       "at its centre, in the empty middle. (b) A thin wire bent into the upper half of a circle of radius R; the "
       "dot is on the vertical axis of symmetry, 2 R over pi above the centre of the circle, inside the arc and off "
       "the wire. (c) An L cut from card, with two arms 10 centimetres long on the outside and 2 centimetres wide, "
       "the outer corner at the bottom left. The dot is at 3.22 centimetres from both outer edges, in the empty "
       "corner between the arms.")


def band(c, a0: float, a1: float):
    """A grey band of mean radius 1 and width 2T from a0 to a1 degrees."""
    t = np.radians(np.linspace(a0, a1, 145))
    outer = np.stack([(1 + T) * np.cos(t), (1 + T) * np.sin(t)], axis=1)
    inner = np.stack([(1 - T) * np.cos(t), (1 - T) * np.sin(t)], axis=1)[::-1]
    if a1 - a0 >= 360:
        c.circle((0, 0), 1 + T, color="ink", width=style.CONSTR, fill=BODY)
        c.circle((0, 0), 1 - T, color="ink", width=style.CONSTR, fill="white")
    else:
        c.polygon(np.vstack([outer, inner]), fill=BODY, width=style.CONSTR)


@figure("f3-04-misc-off-body", size=(4.6, 1.75), panels=3, ratios=(1, 1.1, 1), share=False, alt=ALT)
def off_body(a, b, c):
    band(a, 0, 360)
    u = np.array([math.cos(math.radians(140)), math.sin(math.radians(140))])
    a.segment((0, 0), (1 - T) * u, color="ink", width=style.CTRL)
    a.label(0.5 * u, "R", pos="below left", gap=1.5)
    a.point((0, 0), color="accent", r=2.2)
    a.caption = "ring"

    band(b, 0, 180)
    b.segment((-1, 0), (1, 0), color="muted", width=style.CONSTR, dash="dotted")
    b.construction((0, 0), (0, 1.25))
    b.segment((0, 0), (1 - T) * u, color="ink", width=style.CTRL)
    b.label(0.55 * u, "R", pos="below left", gap=1.5)
    b.point((0, 0), r=1.2)
    b.point((0, Y_WIRE), color="accent", r=2.2)
    ph.dimension(b, (0.0, 0.0), (0.0, Y_WIRE), offset=-0.3)
    b.label((0.3, Y_WIRE / 2), "2R/\\pi", pos="right", gap=2)
    b.caption = "half-circle wire"

    c.polygon([(0, 0), (10, 0), (10, 2), (2, 2), (2, 10), (0, 10)], fill=BODY, width=style.CONSTR)
    ph.dimension(c, (0, 0), (10, 0), offset=-1.0)
    c.label((5, -1.0), "10\\,\\mathrm{cm}", pos="below", gap=2)
    ph.dimension(c, (10, 0), (10, 2), offset=-1.0)
    c.label((11.0, 1.0), "2\\,\\mathrm{cm}", pos="right", gap=2)
    c.point((XL, YL), color="accent", r=2.2)
    c.label((XL, YL), "(3.22, 3.22)", pos="above right", gap=3)
    c.caption = "L of card"
