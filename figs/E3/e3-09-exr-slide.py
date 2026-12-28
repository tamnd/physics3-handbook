"""E3, Chapter 9, fig:fpi-exr-slide. The lab with a microscope slide, seen from the side, not to scale.

The card stands upright with the focus in its hole; the beam comes in from the left. Right of the card the light
spreads as a cone to a narrow microscope slide (25 mm wide) a distance L away (L = 0.200 m in exr:fpi-lab-slide; in
the drawing L = 3.2 and the slide is 0.84 high). The cone is wider than the slide: the rays that meet the slide at
the heights h = 0.18 and 0.34 come back to the card at 2h; the outer rays, aimed at 0.6 and 0.8, pass above and
below the slide and are drawn dashed and faint (asserted: the inner rays meet the slide and the outer ones miss it).
The reflection from the back face of the slide is left out.
"""

import numpy as np

from _e3_09b import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

L = 3.2
XC, TC, HC, HOLE = 0.0, 0.07, 1.0, 0.07     # the right face of the card, its thickness, half height, half hole
XS, TS, HS = XC + L, 0.08, 0.42               # the front face of the slide, its thickness, half its height
H_IN, H_OUT = (0.18, 0.34), (0.6, 0.8)         # the heights at which the rays reach the plane of the slide
assert all(h < HS for h in H_IN) and all(h > HS for h in H_OUT) and 2 * max(H_IN) < HC - 0.1
XE = XS + 0.6                                # where the outer rays end

ALT = ("A sketch from the side, not to scale. An upright card on the left has the focus of the laser in its hole. "
       "A cone of light spreads to the right, to a narrow microscope slide a distance L away. The rays that meet "
       "the slide come back to the card on both sides of the hole. The outer rays of the cone, drawn dashed, pass "
       "above and below the slide and do not come back.")


@figure("e3-09-exr-slide", size=(W(0.75), 1.9), alt=ALT)
def exr_slide(c):
    # the beam into the hole
    c.polygon([(XC - 0.6, -0.06), (XC, 0.0), (XC - 0.6, 0.06)], fill="accent!30", color=None)
    for s in (1, -1):
        c.segment((XC - 0.6, s * 0.06), (XC, 0.0), color="accent", width=style.CTRL)
    # the cone and the rays
    for s in (1, -1):
        for h in H_IN:
            ray(c, (XC, 0.0), (XS, s * h), width=style.CTRL, at=0.5)
            ray(c, (XS, s * h), (XC, 2 * s * h), width=style.CTRL, at=0.45)
        for h in H_OUT:
            q = np.array([XE, s * h * (XE - XC) / L])
            c.segment((XC, 0.0), q, color="accent", width=style.CONSTR, dash="dashed", opacity=0.6)
    # the card
    for y0, y1 in ((HOLE, HC), (-HC, -HOLE)):
        c.path([(XC - TC, y0), (XC, y0), (XC, y1), (XC - TC, y1)], color="ink", width=style.CTRL, fill="white",
               closed=True)
    c.text((XC - TC - 0.06, HC - 0.1), "card", pos="left", gap=2)
    c.point((XC, 0.0), color="accent", r=1.6)
    c.segment((XC - 0.04, -0.03), (XC - 0.35, -0.42), color="ink", width=style.CONSTR)
    c.text((XC - 0.35, -0.42), "focus", pos="below left", gap=0)
    # the slide
    c.region([(XS, -HS), (XS + TS, -HS), (XS + TS, HS), (XS, HS)], color="muted", k=0.75, edge="ink",
             width=style.CTRL)
    c.text((XS + TS + 0.1, 0.0), "slide", pos="right", gap=2)
    yt = HC + 0.25
    for p, q in (((XC, HC + 0.04), (XC, yt + 0.06)), ((XS, HS + 0.04), (XS, yt + 0.06))):
        c.segment(p, q, color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (XC, yt), (XS, yt), "L", ext=False)
