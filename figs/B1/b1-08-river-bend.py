"""B1, Chapter 8, fig:srf-river-bend, Section 5 (rivers). Left: a river bend seen from above, a half ring between the
inner bank (radius 1.2) and the outer bank (radius 2.4) with straight reaches at both ends; the main flow runs
round the bend; the outer bank is cut (hatched), and a point bar of sand (light fill) lies on the inner bank. The
dashed line across the river at the top of the bend is where the cut on the right is taken. Right: the cut across
the river, inner bank on the left and outer bank on the right. The surface tilts up towards the outer bank (by
v^2 w/(g R), 5.1 cm for the river of the text, drawn far steeper); near the bed the slow water flows towards the
inner bank, near the surface towards the outer bank. A sketch, not to scale."""

import math

from phb.figlib import figure

from _b1_08 import G

ALT = ("Two drawings side by side. Left: a river seen from above turns round a half circle, with arrows along it "
       "showing the main flow. Short strokes mark the outer bank, labelled cut bank. A light patch along the inner "
       "bank is labelled point bar. A dashed line crosses the river at the top of the bend. Right: a cut across "
       "the river. The bed slopes gently down from the inner bank on the left and rises steeply to the outer bank "
       "on the right. The surface line rises from left to right. An arrow near the surface points towards the "
       "outer bank, and an arrow near the bed points towards the inner bank.")

assert round(1.0 ** 2 * 10 / (G * 20) * 100, 1) == 5.1
RI, RO, LEG = 1.2, 2.4, 1.0
XS = 4.6                                    # the left end of the cut


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def bed(u):
    """The bed of the cut at u from 0 (inner bank) to 1 (outer bank): shallow over the point bar, deepest near the
    outer bank, steep at the outer bank."""
    return -1.5 * math.sin(math.pi * u ** 2.2) ** 0.8 * (1 - 0.15 * (1 - u))


@figure("b1-08-river-bend", size=(5.3, 2.1), alt=ALT)
def river_bend(c):
    arc_o = [pol(RO, 180 - 180 * k / 60) for k in range(61)]
    arc_i = [pol(RI, 180 - 180 * k / 60) for k in range(61)]
    outer = [(-RO, -LEG)] + arc_o + [(RO, -LEG)]
    inner = [(-RI, -LEG)] + arc_i + [(RI, -LEG)]
    c.region(outer + inner[::-1], color="accent", k=0.8)
    bar = [pol(RI, 150 - 120 * k / 40) for k in range(41)] + [pol(RI + 0.32 * math.sin(math.pi * k / 40), 30 + 120
                                                                  * k / 40) for k in range(41)]
    c.polygon(bar, fill="light", color="muted", width=0.5)
    c.curve(outer, color="ink", width=1.2)
    c.curve(inner, color="ink", width=1.2)
    for a in range(20, 161, 10):
        p, q = pol(RO, a), pol(RO + 0.18, a + 4)
        c.segment(p, q, color="ink", width=0.6)
    rm = (RI + RO) / 2
    c.arrow((-rm, -LEG), (-rm, -0.1), color="ink", width=1.0)
    c.path([pol(rm, 165 - 55 * k / 20) for k in range(21)], color="ink", width=1.0, arrow="->")
    c.path([pol(rm, 70 - 55 * k / 20) for k in range(21)], color="ink", width=1.0, arrow="->")
    c.arrow((rm, -0.1), (rm, -LEG), color="ink", width=1.0)
    c.segment(pol(RI, 90), pol(RO, 90), color="muted", width=0.6, dash="dashed")
    c.text((0, RO + 0.2), "cut bank", pos="above")
    c.text((0, 0.55), "point bar", pos="center")

    w = 3.6                                 # the width of the cut as drawn
    tilt = 0.35                             # the rise of the surface across it, as drawn
    sx = [XS + w * k / 60 for k in range(61)]
    bedline = [(x, bed((x - XS) / w)) for x in sx]
    s0, s1 = (XS, 0.0), (XS + w, tilt)
    c.region([s0] + bedline + [s1], color="accent", k=0.8)
    c.region([(XS - 0.3, 0.12), s0] + bedline + [s1, (XS + w + 0.3, tilt + 0.4), (XS + w + 0.3, -1.9),
              (XS - 0.3, -1.9)], color="muted", k=0.85)
    c.curve([(XS - 0.3, 0.12)] + bedline + [(XS + w, tilt), (XS + w + 0.3, tilt + 0.4)], color="ink", width=1.2)
    c.segment(s0, s1, color="accent", width=1.0)
    c.arrow((XS + 1.3, tilt * 1.3 / w - 0.25), (XS + 3.0, tilt * 3.0 / w - 0.25), color="accent", width=1.2)
    c.arrow((XS + 3.0, -1.05), (XS + 1.6, -0.6), color="accent", width=1.2)
    c.text((XS, 0.15), "inner bank", pos="above")
    c.text((XS + w - 0.1, tilt + 0.15), "outer bank", pos="above left")
    c.view(-RO - 0.4, XS + w + 0.9, -1.95, RO + 0.65)
