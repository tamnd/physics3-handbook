"""E3, Chapter 2, fig:rfr-exr-prism-water (exr:rfr-prism-water). The prism of fig:rfr-tir-prism (a), n = 1.52, with a
drop of water (n = 1.333) on its long face where the beam meets it. The critical angle at the face is 61.3 degrees, so
the beam at 45 degrees partly goes on into the water at 53.7 degrees (asserted) and partly is reflected.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, N_WATER, W, glass, ray, snell
from phb.figlib import figure, style

TCW = math.degrees(math.asin(N_WATER / N_GLASS))
TW = snell(45.0, N_GLASS, N_WATER)
assert round(TCW, 1) == 61.3 and round(TW, 1) == 53.7

H = np.array([1.3, 0.7])
NRM = np.array([1.0, 1.0]) / math.sqrt(2.0)
TAN = np.array([-1.0, 1.0]) / math.sqrt(2.0)
OUT = math.cos(math.radians(TW)) * NRM + math.sin(math.radians(TW)) * TAN * -1.0

ALT = ("A glass prism whose section is a right-angled triangle with two angles of 45 degrees, the long face sloping "
       "down to the right. A beam comes in from the left through the vertical short face. Where it meets the long "
       "face, a drop of water sits on the outside of the face. A thinner reflected beam goes down through the bottom "
       "face, and a part of the beam goes on into the drop, bent away from the normal.")


@figure("e3-02-exr-prism-water", size=(W(0.6), 2.2), alt=ALT)
def prism_water(c):
    c.view(-1.4, 2.7, -1.2, 2.5)
    P = [(0.0, 0.0), (2.0, 0.0), (0.0, 2.0)]
    glass(c, P)
    th = np.linspace(0.0, math.pi, 40)
    drop = [H + 0.55 * math.cos(s) * TAN * -1.0 + 0.32 * math.sin(s) * NRM for s in th]
    c.region(drop, color="accent", k=0.8, edge="ink", width=style.CTRL)
    c.polygon(P, color="ink", width=style.VECTOR)
    c.segment(H - 0.7 * NRM, H + 0.9 * NRM, color="muted", width=style.CTRL, dash="dashed")
    ray(c, (-1.2, 0.7), (0.0, 0.7), width=style.VECTOR)
    ray(c, (0.0, 0.7), H, width=style.VECTOR, at=0.6)
    ray(c, H, (1.3, 0.0), width=style.CTRL)
    ray(c, (1.3, 0.0), (1.3, -1.0), width=style.CTRL)
    ray(c, H, H + 0.38 * OUT, width=style.VECTOR, at=0.7)
    c.text(H + 0.32 * NRM + 0.5 * TAN, "water", pos="above")
