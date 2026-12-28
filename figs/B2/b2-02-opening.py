"""B2, Chapter 2, fig:ebl-opening, the opening. The global mean flows of sunlight and infrared at the top of the air
and at the surface, in W/m^2, averaged over 2001 to 2022 from CERES EBAF Edition 4.2 (data/B2/ceres-ebaf,
refs/loeb2018, refs/kato2018). Each flow is a band whose width is proportional to its flux. At the top: 340.5 in,
99.0 sent back, 240.5 of infrared out, so 1.1 W/m^2 stays (1.0 from the rounded values). At the surface: 187.3 of
sunlight down, 23.4 sent back up, 346.4 of infrared down from the air and 398.8 up from the ground."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import GLOBAL  # noqa: E402

from phb.figlib import figure  # noqa: E402

K = 0.0036                  # width of a band per W/m^2, in units of the drawing
TOP, GROUND = 3.0, 0.0
G = {k: round(v, 1) for k, v in GLOBAL.items()}
assert (G["rsdt"], G["rsut"], G["rlut"]) == (340.5, 99.0, 240.5)
assert (G["rsds"], G["rsus"], G["rlds"], G["rlus"]) == (187.3, 23.4, 346.4, 398.8)
assert round(G["rsdt"] - G["rsut"] - G["rlut"], 1) == 1.0

ALT = ("A diagram of the flows of energy of the Earth as bands of width proportional to the flux, between a "
       "dashed line for the top of the air and a strip for the ground. Sunlight of 340.5 watts per square metre "
       "comes down through the top of the air; 99.0 goes back up to space. Sunlight of 187.3 reaches the "
       "ground and 23.4 goes back up from it. Infrared of 398.8 goes up from the ground, infrared of 346.4 "
       "comes down from the air, and infrared of 240.5 leaves through the top of the air.")


def band(c, x, y0, y1, flux, color):
    """A vertical band with an arrow head from y0 to y1, of width K * flux, centred on x."""
    w = K * flux / 2
    d = 1 if y1 > y0 else -1
    h = min(0.25, abs(y1 - y0) / 3)
    tip = y1 - d * h
    pts = [(x - w, y0), (x - w, tip), (x - w - 0.12, tip), (x, y1), (x + w + 0.12, tip), (x + w, tip), (x + w, y0)]
    c.region(pts, color=color, k=0.55, edge=color, width=0.3)


@figure("b2-02-opening", size=(5.2, 3.1), aspect="equal", alt=ALT)
def opening(c):
    c.segment((-0.3, TOP), (10.3, TOP), color="ink", dash="dashed", width=0.6)
    c.text((6.8, TOP + 0.1), "top of the air", pos="above")
    c.region([(-0.3, GROUND - 0.3), (10.3, GROUND - 0.3), (10.3, GROUND), (-0.3, GROUND)], color="ink", k=0.7)
    c.text((5.0, GROUND - 0.15), "ground", pos="center")
    sun, ir = "series2", "series1"
    band(c, 1.0, 4.3, TOP + 0.05, G["rsdt"], sun)
    band(c, 3.5, TOP + 0.05, 4.3, G["rsut"], sun)
    band(c, 9.5, TOP - 0.6, 4.3, G["rlut"], ir)
    band(c, 1.0, TOP - 0.6, GROUND + 0.05, G["rsds"], sun)
    band(c, 2.85, GROUND + 0.05, 1.9, G["rsus"], sun)
    band(c, 5.6, GROUND + 0.05, TOP - 0.6, G["rlus"], ir)
    band(c, 7.3, TOP - 0.6, GROUND + 0.05, G["rlds"], ir)
    for x, y, word, v, side in ((1.8, 3.9, "sunlight", G["rsdt"], "right"),
                                (3.8, 3.9, "sent back", G["rsut"], "right"),
                                (8.85, 3.9, "infrared", G["rlut"], "left"),
                                (1.5, 1.2, "sunlight", G["rsds"], "right"),
                                (3.0, 1.75, "sent back", G["rsus"], "right"),
                                (4.75, 0.8, "infrared up", G["rlus"], "left"),
                                (8.0, 1.2, "infrared down", G["rlds"], "right")):
        c.text((x, y + 0.15), word, pos=side)
        c.text((x, y - 0.17), f"{v:.1f}", pos=side)
    c.text((5.5, 3.75), "space", pos="center")
    c.text((4.3, 2.7), "air", pos="center")
    c.label((10.3, -0.62), "\\mathrm{W/m^2}", pos="left")
