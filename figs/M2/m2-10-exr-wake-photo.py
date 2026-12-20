"""M2, Chapter 10, fig:dsp-exr-wake-photo (exercise). Computed, not a photograph: the crests of the Kelvin wake of
a boat on deep water, seen from above, with crests across the track 8.0 m apart (U = sqrt(g lambda/(2 pi)) =
3.53 m/s), and a scale bar of 10 m."""

import math

from phb.figlib import FULL, figure, style, tint

from _m2_10c import HALF_ANGLE, U_EXR, kelvin_crest, wavelength_along

ALT = ("A view from above of the waves behind a boat that moves to the right on deep water. Curved crests fill a "
       "wedge behind the boat. On the track, the crests across the track are 8.0 metres apart. A scale bar shows "
       "10 metres.")

LAM = 8.0
assert abs(wavelength_along(U_EXR) - LAM) < 1e-9


@figure("m2-10-exr-wake-photo", size=(FULL, 2.2), alt=ALT)
def photo(c):
    for k in range(1, 6):
        c.path([tuple(q) for q in kelvin_crest(k, LAM)], color="accent", width=style.VECTOR)
    c.path([(-0.8, -0.6), (1.4, -0.6), (2.4, 0.0), (1.4, 0.6), (-0.8, 0.6)], closed=True, color="ink",
           width=style.CTRL, fill=tint("muted", 0.5))
    c.arrow((3.0, 0.0), (7.0, 0.0), color="ink")
    y = -0.25 * LAM
    c.path([(-2 * LAM, y), (-3 * LAM, y)], color="ink", width=style.CTRL, arrow="<->")
    c.label((-2.5 * LAM, y), "8.0\\ \\mathrm{m}", pos="below", halo=True)
    t = math.tan(math.radians(HALF_ANGLE))
    yb = -t * 5 * LAM * 1.05
    c.path([(-10, yb), (0, yb)], color="ink", width=style.VECTOR)
    for x in (-10, 0):
        c.tick((x, yb), (0, 1))
    c.label((-5, yb), "10\\ \\mathrm{m}", pos="below")
