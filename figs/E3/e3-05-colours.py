"""E3, Chapter 5, fig:pol-colours. A plate of retardance R = |Delta n| d with its axes at 45 degrees between polarizers
in white light. Between crossed polarizers it passes T = sin^2(Gamma/2) = sin^2(pi R / lambda) of each wavelength
(eq:pol-crossed-plate with theta = 45 degrees and Gamma = 2 pi R / lambda), between parallel ones 1 - T.
(a) T against the wavelength from 400 to 700 nm for R = 275 nm (T = 1 at 550 nm) and R = 550 nm (T = 0 at 550 nm,
a whole wave for green light), asserted.
(b) The colour of the light that passes, against R from 0 to 1600 nm, for crossed and for parallel polarizers, for a
source with equal power at every wavelength: plate_rgb of _e3_05b, the spectrum T(lambda) times the CIE 1931
colour matching functions (the analytic multi-lobe Gaussian fit of Wyman, Sloan and Shirley 2013; no table of the
functions is in the repository), XYZ to linear sRGB, each channel scaled so that T = 1 at every wavelength gives
white (1, 1, 1), clipped and gamma encoded. Asserted: R = 0 is black between crossed and white between parallel
polarizers; at R = 550 nm the crossed colour is magenta-like (its green channel the lowest) and the parallel one
greenish (its green channel the highest). A picture of the colours, not a colorimetric match.
"""

import math

from _e3_04 import leader
from _e3_05b import W, crossed, hexcol, plate_rgb
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

R1, R2 = 275.0, 550.0
assert abs(crossed(R1, 550.0) - 1) < 1e-12 and abs(crossed(R2, 550.0)) < 1e-12
assert plate_rgb(0.0) == (0.0, 0.0, 0.0) and hexcol(plate_rgb(0.0, parallel=True)) == "#FFFFFF"
_m, _g = plate_rgb(R2), plate_rgb(R2, parallel=True)
assert _m[1] == min(_m) and _g[1] == max(_g)
RMAX = 1600.0
N = 400                                   # slices of the strips, 4 nm each

ALT = ("Two panels. (a) A graph of the fraction that crossed polarizers pass against the wavelength from 400 to 700 "
       "nanometres, for two plates. For the plate of 275 nanometres the fraction rises to 1 at 550 nanometres and "
       "stays high across the range. For the plate of 550 nanometres it falls to 0 at 550 nanometres, in the "
       "green, and is large in the blue and the red. (b) Two strips of colour against the product of the "
       "birefringence and the thickness, from 0 to 1600 nanometres. Between crossed polarizers the strip starts "
       "black and turns grey, white near 250 nanometres, yellow and orange, purple near 550 nanometres, blue, pale "
       "green, and yellow near 900 nanometres, then pink, blue, green and pink again. Between parallel "
       "polarizers it starts white and shows the complementary colour at each place: dark blue near 300 "
       "nanometres and a pale yellow green near 550 nanometres.")


@figure("e3-05-colours", size=(W(1.0), 2.05), panels=2, ratios=(1.0, 1.45), share=False, alt=ALT)
def colours(a, b):
    # (a) the fraction against the wavelength
    f = ph.Frame(a, (400, 700), (0, 1), box=(0, 0, 3.0, 2.2))
    f.axes(r"\lambda", "T", xunit="nm", xticks=range(400, 701, 100), yticks=(0, 0.5, 1), over=0.22, grid=False)
    f.curve(lambda x: float(crossed(R1, x)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda x: float(crossed(R2, x)))
    leader(a, f(480, float(crossed(R1, 480))), f(470, 0.72), r"275\,\mathrm{nm}", pos="right", math_=True)
    leader(a, f(575, float(crossed(R2, 575))), f(585, 0.5), r"550\,\mathrm{nm}", pos="right", math_=True)
    a.caption = "crossed polarizers"

    # (b) the colour strips
    g = ph.Frame(b, (0, RMAX), (0, 1), box=(0, 0, 4.4, 2.2))
    rows = (("crossed", False, 0.6), ("parallel", True, 0.0))
    h = 0.4
    w = RMAX / N
    for name, par, y0 in rows:
        for i in range(N):
            r0 = i * w
            r1 = min(RMAX, r0 + 1.4 * w)
            b.path([g(r0, y0), g(r1, y0), g(r1, y0 + h), g(r0, y0 + h)], color=None, closed=True,
                   fill=hexcol(plate_rgb(r0 + w / 2, parallel=par)), layer=FILL)
        b.path([g(0, y0), g(RMAX, y0), g(RMAX, y0 + h), g(0, y0 + h)], color="ink", width=style.AXIS, closed=True)
        b.text(g(0, y0 + h / 2), name, pos="left", gap=3.0)
    for r in range(0, int(RMAX) + 1, 200):
        b.tick(g(r, 0), (0, 1))
        b.label(g(r, 0), f"{r}", pos="below", size="footnotesize", gap=2.6, tick=True)
    b.label(g(RMAX / 2, 0) + (0, -0.42), r"\lvert\Delta n\rvert d\;(\mathrm{nm})", pos="below", gap=2.0)
    b.caption = "the colour that passes"
    assert math.isclose(h + 0.6, 1.0)
