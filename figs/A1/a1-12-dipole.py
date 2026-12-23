"""A1, Chapter 12, fig:bbg-dipole. The dipole of the cosmic microwave background: the whole sky in Galactic
coordinates (Mollweide, l = 0 in the middle and l growing to the left, as in the maps of fig:bbg-maps), coloured by
the temperature difference Delta T = A cos(theta), theta the angle from the apex.

Numbers of Planck 2018 (planck2020i, Planck 2018 results I, Table 3, from the HFI maps): amplitude A = 3362.08 +-
0.99 uK toward (l, b) = (264.021 +- 0.011, 48.253 +- 0.005) degrees. With T0 = 2.7255 K (fixsen2009) the speed of
the Sun against the background is v = c A / T0 = 369.8 km/s, to first order in v/c (Delta T / T = (v / c) cos theta).
The apex, turned into equatorial coordinates (J2000, the rotation of the Hipparcos catalogue, ESA 1997, vol. 1,
section 1.5.3), is at right ascension 11 h 12 min and declination -6.9 degrees: in Crater, close to its border with
Leo (the boundaries of the IAU, Delporte 1930).

The figure draws the dipole alone, with no data: the pattern is a cosine, and the monopole (2.7255 K) and the
fluctuations (some 0.1 mK, 30 times smaller than the dipole) are left out.

Numbers checked below: v = 369.8 km/s; the apex at RA 168.0 degrees, Dec -6.9 degrees; the hottest cell of the grid
within 2 degrees of the apex; the apex on the right half of the map, above the middle.
"""

import math

import numpy as np
from phb.figlib import WIDE, figure, style

import _a1_12 as s

A_MK, L_APEX, B_APEX = 3.36208, 264.021, 48.253
V_KMS = s.C_SI * A_MK / 1000 / s.T0 / 1000
assert abs(V_KMS - 369.8) < 0.1, V_KMS


def unit(l_deg, b_deg) -> np.ndarray:
    lr, br = np.radians(l_deg), np.radians(b_deg)
    return np.stack([np.cos(br) * np.cos(lr), np.cos(br) * np.sin(lr), np.sin(br)], axis=-1)


# Galactic to equatorial (ICRS), the matrix of the Hipparcos catalogue (its transpose takes equatorial to Galactic)
A_G = np.array([[-0.0548755604, +0.4941094279, -0.8676661490],
                [-0.8734370902, -0.4448296300, -0.1980763734],
                [-0.4838350155, +0.7469822445, +0.4559837762]])
_eq = A_G @ unit(L_APEX, B_APEX)
RA, DEC = math.degrees(math.atan2(_eq[1], _eq[0])) % 360, math.degrees(math.asin(_eq[2]))
assert abs(RA - 168.0) < 0.2 and abs(DEC + 6.9) < 0.2, (RA, DEC)

N = 5                                       # 2 N + 1 bands of colour, the middle one white
FILLS = s.diverging(N)
J, I = np.mgrid[0:s.GH, 0:s.GW]
LL, BB = s.cell_lb(J, I)
XC = ((I + 0.5) / (s.GW / 2) - 1) * 2 * math.sqrt(2)
YC = (1 - (J + 0.5) / (s.GH / 2)) * math.sqrt(2)
INSIDE = (XC / (2 * math.sqrt(2))) ** 2 + (YC / math.sqrt(2)) ** 2 <= 1
COS = unit(LL, BB) @ unit(L_APEX, B_APEX)
LEVELS = np.where(INSIDE, np.clip(np.rint((COS + 1) * N), 0, 2 * N), -1).astype(int)
jh, ih = np.unravel_index(np.argmax(np.where(INSIDE, COS, -2)), COS.shape)
assert math.degrees(math.acos(min(1.0, COS[jh, ih]))) < 2
AX, AY = (float(v) for v in s.mollweide(L_APEX, B_APEX))
assert AX > 0 and AY > 0

W = 6.0                                     # the width of the map
SC = W / (4 * math.sqrt(2))                 # from the Mollweide plane to the drawing
STEP = W / s.GW

ALT = ("A map of the whole sky, an oval, coloured by how much hotter or cooler the cosmic microwave background is "
       "than average. The upper right of the oval is amber, hottest at a point marked toward Leo and Crater, 3.36 "
       "millikelvin above average; the lower left is blue, coolest at the opposite point, 3.36 millikelvin below. "
       "Between them the colours fade smoothly through white along a band across the sky. A key under the map runs "
       "from minus 3.36 to plus 3.36 millikelvin. A note at the top left says that the Sun moves at 370 "
       "kilometres per second toward the hot point.")


@figure("a1-12-dipole", size=(WIDE, 3.42), alt=ALT)
def dipole(c):
    s.draw_cells(c, LEVELS, FILLS, -W / 2, W / 4, STEP)
    s.mask_outside(c, 0.0, SC, 2.5 * STEP)
    c.path([tuple(SC * p) for p in s.ellipse()], color="ink", width=style.AXIS, closed=True)
    apex, anti = np.array([SC * AX, SC * AY]), np.array([-SC * AX, -SC * AY])
    c.point(apex, color="ink", r=2.0)
    c.circle(anti, 0.06, color="ink", width=style.VECTOR)
    q = np.array([2.05, 1.75])
    c.segment(apex, q + (-0.05, -0.08), color="ink", width=style.CONSTR)
    c.text(q + (0, 0.49), "toward Leo", pos="right", size="footnotesize")
    c.text(q + (0, 0.17), "and Crater", pos="right", size="footnotesize")
    c.label(q + (0, -0.15), r"+3.36\ \mathrm{mK}", pos="right", size="footnotesize")
    r = np.array([-2.05, -1.75])
    c.segment(anti, r + (0.05, 0.08), color="ink", width=style.CONSTR)
    c.label(r, r"-3.36\ \mathrm{mK}", pos="left", size="footnotesize")
    kx, ky, kw, kh = -1.5, -2.15, 3.0, 0.16
    s.colour_key(c, kx, ky, kw, kh, FILLS)
    for v, lab in ((-1, r"-3.36"), (0, "0"), (1, r"+3.36")):
        x = kx + kw * (v + 1) / 2
        c.tick((x, ky), (0, -1), length=2.5)
        c.label((x, ky), lab, pos="below", size="footnotesize", gap=3.5)
    c.label((kx + kw, ky + kh / 2) + np.array([0.08, 0]), r"\Delta T\;(\mathrm{mK})", pos="right",
            size="footnotesize")
    c.text((-3.0, 2.24), "the Sun moves at 370 km/s", pos="right", size="footnotesize")
    c.text((-3.0, 1.92), "toward the hot point", pos="right", size="footnotesize")
