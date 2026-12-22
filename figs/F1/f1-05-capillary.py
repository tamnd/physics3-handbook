"""F1, Chapter 5, fig:bpi-capillary. Water rises in a narrow glass tube that stands in a dish of water: the height h
of the column above the flat surface, the inner radius r_t of the tube and the contact angle theta between the surface
of the water and the glass. Not to scale; the tube is drawn wide so that r_t and theta can be seen.
"""

import math

from phb.figlib import WIDE, figure, style, tint

XL, XR, LEVEL, TOP_W, TUBE_TOP = 1.5, 1.9, 0.6, 1.75, 2.2
TH = math.radians(30)

ALT = ("A dish of water drawn in cross-section, with a vertical glass tube standing in it. Inside the tube the water "
       "stands higher than in the dish, and its top surface curves down in the middle. A double arrow at the left of "
       "the tube, marked h, runs from the flat surface of the dish to the top of the column. A short arrow at the top "
       "of the tube, marked r t, runs from the axis of the tube to its wall. At the right wall the angle between the "
       "curved surface and the glass is marked theta. The words glass tube and water point to the tube and the dish.")


@figure("f1-05-capillary", size=(WIDE, 2.4), alt=ALT)
def capillary(c):
    c.region([(0.3, 0.0), (3.1, 0.0), (3.1, LEVEL), (0.3, LEVEL)], color="accent", k=0.8)
    c.path([(0.3, 0.9), (0.3, 0.0), (3.1, 0.0), (3.1, 0.9)], color="ink", width=0.8)
    xm, w = (XL + XR) / 2, (XR - XL) / 2
    rad = w / math.cos(TH)
    yc = TOP_W + w * math.tan(TH)
    arc = [(xm + rad * math.cos(math.radians(a)), yc + rad * math.sin(math.radians(a)))
           for a in range(int(-90 - (90 - math.degrees(TH))), int(-90 + (90 - math.degrees(TH))) + 1)]
    arc = [(XL, TOP_W)] + arc + [(XR, TOP_W)]
    c.region([(XL, 0.15)] + arc + [(XR, 0.15)], color="accent", k=0.8)
    c.path(arc, color="accent", width=0.8)
    for x in (XL, XR):
        c.path([(x, 0.15), (x, TUBE_TOP)], color="ink", width=1.0)
    c.path([(0.3, LEVEL), (XL, LEVEL)], color="accent", width=0.8)
    c.path([(XR, LEVEL), (3.1, LEVEL)], color="accent", width=0.8)
    c.arrow((XL - 0.25, LEVEL), (XL - 0.25, TOP_W), both=True, width=0.6)
    c.label((XL - 0.25, (LEVEL + TOP_W) / 2), "h", pos="left", gap=2)
    c.path([(xm, TUBE_TOP - 0.05), (xm, TUBE_TOP + 0.05)], color="muted", width=style.CTRL)
    c.arrow((xm, TUBE_TOP + 0.12), (XR, TUBE_TOP + 0.12), width=0.6)
    c.label(((xm + XR) / 2, TUBE_TOP + 0.12), r"r_\text{t}", pos="above", gap=2)
    c.arc((XR, TOP_W), 0.22, 270 - math.degrees(TH), 270, color="ink", width=style.CTRL)
    c.label((XR - 0.12, TOP_W - 0.28), r"\theta", pos="left", gap=1)
    c.text((XR + 0.05, 1.35), "glass tube", pos="right", gap=4)
    c.text((2.6, 0.3), "water", pos="center")
