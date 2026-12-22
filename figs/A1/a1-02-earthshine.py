"""A1, Chapter 2, fig:ems-earthshine. (a) Earthshine: at a thin crescent, about two days after new Moon (elongation
24 degrees, 2 x 12.19), sunlight sent back from the nearly full Earth lights the dark part of the Moon; seen from the
north, not to scale. (b) The Earth seen from the Moon and the Moon seen from the Earth, to the same scale.

The angular diameters are 2 asin(R/D_MOON) with the mean radii and the mean distance of _a1_02: the Earth 1.90
degrees and the Moon 0.518 degrees, 3.67 times smaller; the areas differ by 13.4. The Earth seen from the Moon has the
phase angle E = 24 degrees, lit fraction (1 + cos 24)/2 = 0.96, and the Moon the phase angle 156 degrees, 0.04.
Seen from the Moon with north up, the lit side of the Earth is on the left; the evening crescent seen from the
north of the Earth is lit on the right.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

E = 24.0
EARTH_DEG = k.ang_diam(2 * k.R_E, k.D_MOON)
MOON_DEG = k.ang_diam(2 * k.R_M, k.D_MOON)
assert round(2 * 12.19) == E
assert round(EARTH_DEG, 2) == 1.90 and round(EARTH_DEG / MOON_DEG, 1) == 3.7 and round((EARTH_DEG / MOON_DEG) ** 2) == 13
assert k.lit_fraction(E) > 0.95 and k.lit_fraction(180 - E) < 0.05

ALT = ("Two panels. (a) A view from the north, not to scale, with sunlight from the right. The Moon is a little "
       "above the line from the Earth to the Sun, as about two days after new Moon, with its right half lit. Arrows "
       "of earthshine go from the lit half of the Earth to the dark half of the Moon that faces the Earth. (b) To "
       "the same scale, the Earth as it looks from the Moon, a nearly full disc 1.90 degrees wide, and the Moon as "
       "it looks from the Earth, a thin crescent 0.52 degrees wide. The Earth is 3.7 times as wide as the Moon and "
       "covers 13 times the area of sky.")


@figure("a1-02-earthshine", size=(WIDE, 2.3), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def earthshine(a, b):
    re, rm, d = 0.36, 0.11, 2.15
    earth = np.array([0.0, 0.0])
    u = np.array([math.cos(math.radians(E)), math.sin(math.radians(E))])
    moon = d * u
    for y in (1.25, 0.7, 0.15, -0.4):
        a.arrow((3.35, y), (2.8, y), color="accent", width=0.7)
    a.text((3.08, 1.25), "sunlight", pos="above", gap=4, color="accent")
    for t in (-12.0, 12.0, 36.0):
        p = re * np.array([math.cos(math.radians(t)), math.sin(math.radians(t))]) + 0.04 * u
        q = moon - (rm + 0.06) * (moon - p) / np.linalg.norm(moon - p)
        a.arrow(p + 0.05 * (q - p) / np.linalg.norm(q - p), q, color="ink", width=0.6)
    k.moon_face(a, earth, re, 90.0, waxing=True)
    k.moon_face(a, moon, rm, 90.0, waxing=True)
    mid = 0.5 * (earth + moon)
    a.text(mid + (0.0, 0.18), "earthshine", pos="above left", gap=2, halo=True)
    a.text(earth, "Earth", pos="below", gap=12)
    a.text(moon, "Moon", pos="above", gap=7)
    k.not_to_scale(a, (-0.42, -1.0), pos="right")

    r_e, r_m = EARTH_DEG / 2, MOON_DEG / 2
    pe, pm = np.array([0.0, 0.0]), np.array([r_e + 0.95, 0.0])
    k.moon_face(b, pe, r_e, E, waxing=False)
    k.moon_face(b, pm, r_m, 180.0 - E, waxing=True)
    for p, r, lab, top, frm in ((pe, r_e, rf"{EARTH_DEG:.2f}^\circ", "Earth", "from the Moon"),
                                (pm, r_m, rf"{MOON_DEG:.2f}^\circ", "Moon", "from the Earth")):
        ph.dimension(b, p + (-r, -r - 0.17), p + (r, -r - 0.17), None)
        b.label(p + (0.0, -r - 0.17), lab, pos="below", gap=3)
        b.text(p + (0.0, r_e + 0.24), top, pos="above", gap=3)
        b.text(p + (0.0, r_e), frm, pos="above", gap=3)
