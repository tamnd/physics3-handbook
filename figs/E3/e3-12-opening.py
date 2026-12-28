"""E3, Chapter 12, fig:grt-opening. The yellow light of a low-pressure sodium lamp, computed.

(a) A sketch: the glowing tube of a sodium lamp, and in front of it a dark plate with a narrow vertical slit, through
which the yellow light shows.
(b) and (c): the spectrum against lambda (nm) from 587.5 to 591.0, the two D lines in air, D2 at 588.995 nm with the
weight 2 and D1 at 589.592 nm with the weight 1 (D2, D1 of _e3_12), on one vertical scale: the irradiance in units
of the D2 peak of (c).
(c) Each line through a grating that resolves lambda/2000: the shape sinc^2(u), u = pi R (lambda - lambda_0)/lambda_0,
R = 2000, so the first zero lies lambda_0/2000 = 0.295 nm from the top. The lines are 0.597 nm apart, more than
0.295 nm (asserted), and the sum has two peaks (asserted), labelled D2 and D1.
(b) Each line blurred by a Gaussian of full width 1 nm at half height, keeping the light of each line: a line of
area lambda_0/R in (c) gets the Gaussian of the same area, peak (lambda_0/R)/1.0645 (GAUSS_AREA). The two merge into
one peak near 589.13 nm (one maximum, asserted), about a third as high as the D2 peak of (c).
The area under the curves is filled with a light tint of the yellow of 589 nm (SODIUM_FILL of _e3_12).
"""

import numpy as np

from _e3_12 import (D1, D2, GAUSS_AREA, NA_MID, NA_STEP, SODIUM, SODIUM_FILL, W, W_D1, W_D2, gauss_line, maxima,
                    sodium)
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

R = 2000
L0, L1 = 587.5, 591.0
LS = np.linspace(L0, L1, 3501)
SHARP = sodium(LS, R)
PEAK = float(sodium(np.array([D2]), R)[0])           # the D2 peak of (c), the unit of both plots
BLUR = (W_D2 * D2 / R * gauss_line(LS, D2, 1.0) + W_D1 * D1 / R * gauss_line(LS, D1, 1.0)) / GAUSS_AREA
assert round(NA_STEP, 3) == 0.597 and round(NA_MID / R, 3) == 0.295 and NA_STEP > NA_MID / R
assert len(maxima(BLUR)) == 1 and len([i for i in maxima(SHARP) if SHARP[i] > 0.1 * PEAK]) == 2
assert abs(PEAK - 2.0) < 1e-3
_bmax = float(BLUR.max()) / PEAK
assert 0.3 < _bmax < 0.4
BOX = (0.0, 0.0, 2.2, 1.45)
LAMP = "#FFB833"       # the orange-yellow of the glowing tube

ALT = ("Three panels. (a) A sketch of a glowing orange-yellow tube, the sodium lamp, behind a dark plate with a "
       "narrow upright slit, through which the yellow light shows. (b) A graph of the irradiance against the "
       "wavelength from 587.5 to 591 nanometres, through an instrument that blurs each line over 1 nanometre: one "
       "low broad yellow peak near 589.1 nanometres. (c) The same light through a grating that resolves one part in "
       "2000: two narrow peaks, D2 at 588.995 nanometres, twice as high as D1 at 589.592 nanometres. Both graphs "
       "are drawn on one scale, in units of the peak D2 of (c).")


def spectrum(c, ys, peaks):
    f = ph.Frame(c, (L0, L1), (0, 1.1), box=BOX)
    f.axes(r"\lambda", "I", "nm", xticks=[588, 589, 590, 591], yticks=[0, 0.5, 1], grid=False, over=(0.12, 0.1))
    y = ys / PEAK
    pts = f.pts(LS, y)
    c.path([f(L0, 0), *pts, f(L1, 0)], color=None, closed=True, fill=SODIUM_FILL, layer=FILL)
    f.curve((LS, y), color="accent", width=style.CURVE)
    for lam, name in peaks:
        top = float(np.interp(lam, LS, y))
        c.label(f(lam, top), name, pos="above", gap=2)
    return f


@figure("e3-12-opening", size=(W(1.0), 1.75), panels=3, share=False, ratios=(0.8, 1.1, 1.1), alt=ALT)
def opening(a, b, c):
    # (a) the lamp, behind the plate with the slit
    for r, k in ((0.55, 0.85), (0.47, 0.7), (0.40, 0.5)):
        a.rounded_rect(-r * 0.62, -0.95 - r * 0.6, r * 0.62, 0.95 + r * 0.6, r * 0.6, color=None,
                       fill=_tint(LAMP, k))
    a.rounded_rect(-0.16, -1.05, 0.16, 1.05, 0.16, color="ink", width=style.CTRL, fill=LAMP)
    a.rounded_rect(-0.07, -0.95, 0.07, 0.95, 0.07, color=None, fill=SODIUM)
    a.path([(-0.22, -1.05), (0.22, -1.05), (0.22, -1.32), (-0.22, -1.32)], color="ink", width=style.CTRL,
           closed=True, fill="muted!45")
    px0, px1, py0, py1 = 0.35, 1.45, -1.1, 0.9
    a.path([(px0, py0), (px1, py0), (px1, py1), (px0, py1)], color="ink", width=style.CTRL, closed=True,
           fill="ink!75")
    xs = (px0 + px1) / 2
    a.path([(xs - 0.035, py0 + 0.25), (xs + 0.035, py0 + 0.25), (xs + 0.035, py1 - 0.25), (xs - 0.035, py1 - 0.25)],
           color=None, closed=True, fill=SODIUM)
    a.text((0.0, 1.05 + 0.33), "sodium lamp", pos="above", gap=1)
    a.text((xs, py1), "slit", pos="above", gap=2)
    # (b) blurred, (c) resolved
    spectrum(b, BLUR, [])
    spectrum(c, SHARP, [(D2, r"\mathrm{D}_2"), (D1, r"\mathrm{D}_1")])


def _tint(hexc, k):
    v = [int(hexc[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return "#" + "".join(f"{round(255 * (x + (1 - x) * k)):02X}" for x in v)
