"""A1, Chapter 10, fig:mwy-angles. The angles of the Galactic centre on one logarithmic scale, from a microarcsecond to
ten thousand arcseconds: above, the sizes of things on the sky; below, the smallest angles that the telescopes
resolve or measure.

Sizes (at the distance 8.3 kpc of the chapter, _a1_10c.py): the Schwarzschild radius of Sgr A*, 2 G M / c^2 for
M = 4.36 million solar masses, 10.4 microarcseconds; its shadow, the ring of 51.8 microarcseconds that the Event
Horizon Telescope measured (EHT 2022; the shadow of a black hole without spin is sqrt(27) R_S = 54 microarcseconds);
the pericentre distance of S2, a (1 - e) = 120 au, 14.5 mas; the orbit of S2, 2a = 0.25 arcsec; the full Moon, about
1800 arcsec.
Resolution: one 10 m telescope in the K band, lambda / D = 2.2 um / 10 m = 45 mas (the image of a star, the
diffraction limit that adaptive optics reaches); the GRAVITY interferometer, lambda / B = 2.2 um / 130 m = 3.5 mas,
whose positions of S2 are good to about 30 microarcseconds; the Event Horizon Telescope, 1.3 mm over the diameter
of the Earth, 10 700 km, 25 microarcseconds.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_10c import A_S2, D_AU, E_S2, RS_UAS

RAD = 180 / math.pi * 3600                 # arcsec per radian
UAS, MAS = 1e-6, 1e-3                      # in arcsec
SHADOW = 51.8 * UAS
PERI = A_S2 * D_AU * (1 - E_S2) / D_AU     # arcsec: a (1 - e) in au over 8300 au per arcsec
TEL = 2.2e-6 / 10 * RAD
VLTI = 2.2e-6 / 130 * RAD
EHT = 1.3e-3 / 1.07e7 * RAD
assert abs(RS_UAS - 10.4) < 0.05 and abs(math.sqrt(27) * RS_UAS - 54) < 0.5 and abs(SHADOW / UAS - 52) < 0.5
assert abs(A_S2 * D_AU * (1 - E_S2) - 120.3) < 0.1 and abs(PERI / MAS - 14.5) < 0.05
assert abs(2 * A_S2 - 0.25) < 1e-9
assert abs(TEL / MAS - 45) < 0.5 and abs(VLTI / MAS - 3.5) < 0.05 and abs(EHT / UAS - 25) < 0.5
assert TEL / PERI > 3 and VLTI < PERI and EHT < SHADOW < 2.5 * EHT

# (angle in arcsec, level, words, side of the stem)
SIZES = [(RS_UAS * UAS, 2, r"$R_S$ of Sgr A*, 10 $\mu$as", "right"),
         (SHADOW, 1, r"shadow, 52 $\mu$as", "right"),
         (PERI, 2, "S2 at pericentre, 14.5 mas", "right"),
         (2 * A_S2, 1, r"S2 orbit, $0.25''$", "right"),
         (1800.0, 2, r"Moon, $1800''$", "left")]
RES = [(EHT, 1, r"EHT, 25 $\mu$as", "left"),
       (30 * UAS, 3, r"GRAVITY positions, 30 $\mu$as", "right"),
       (VLTI, 2, "GRAVITY, 3.5 mas", "right"),
       (TEL, 1, r"10 m telescope at 2.2 $\mu$m, 45 mas", "right")]
TICKS = {-6: r"1 $\mu$as", -5: r"10 $\mu$as", -4: r"100 $\mu$as", -3: "1 mas", -2: "10 mas", -1: "100 mas",
         0: "$1''$", 1: "$10''$", 2: "$100''$", 3: "$1000''$", 4: r"$10\,000''$"}
H = 0.45                                   # the two axis lines are at y = +H and -H
STEP = 1.0                                 # from one level of labels to the next

ALT = ("Two parallel scales of angle, logarithmic, from 1 microarcsecond at the left to 10 000 arcseconds at the "
       "right, a factor of ten at each tick. Above the scales are sizes on the sky: the Schwarzschild radius of "
       "Sgr A* at 10 microarcseconds, its shadow at 52, S2 at pericentre at 14.5 milliarcseconds, the orbit of S2 at "
       "0.25 arcseconds and the Moon at 1800 arcseconds. Below, in red, the resolution of telescopes: the Event "
       "Horizon Telescope at 25 microarcseconds, the positions of GRAVITY at 30 microarcseconds, the GRAVITY "
       "interferometer at 3.5 milliarcseconds, and one 10 m telescope at 45 milliarcseconds.")


@figure("a1-10-angles", size=(FULL, 1.9), aspect="auto", alt=ALT)
def angles(c):
    f = ph.Frame(c, (-6.25, 4.25), (-H - 3 * STEP - 0.35, H + 2 * STEP + 0.35))
    for y in (H, -H):
        c.path([f(-6, y), f(4, y)], color="ink", width=style.AXIS)
    for k, words in TICKS.items():
        c.segment(f(k, H), f(k, H - 0.18), color="ink", width=style.AXIS)
        c.segment(f(k, -H), f(k, -H + 0.18), color="ink", width=style.AXIS)
        c.text(f(k, 0), words, size="footnotesize")
    for group, sign, color in ((SIZES, 1, "ink"), (RES, -1, "accent")):
        for theta, level, words, side in group:
            x = math.log10(theta)
            y0, y1 = sign * H, sign * (H + level * STEP)
            c.segment(f(x, y0), f(x, y1), color=color, width=style.CONSTR)
            c.point(f(x, y0), color=color, r=1.6)
            c.text(f(x, y1), words, pos=side, gap=2, color=color)
