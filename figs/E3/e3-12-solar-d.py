"""E3, Chapter 12, fig:grt-solar-d. The D lines of the Sun, as recorded and through two spectrometers.

The spectrum: solar() of _e3_12, the residual flux of the Kitt Peak atlas [kurucz2005] in units of the continuum,
from 586.0 to 593.0 nm in air on a grid of step h = 0.0005 nm: the full step of windows.csv (window "Na D") from
588.7 to 589.9 nm, and atlas.csv (0.01 nm boxes) linearly interpolated outside it. The NIST wavelengths of D2 and D1
[kramida2026] are 588.995 and 589.592 nm. The two instruments are the kernels of _e3_12 (calc9.py): the trapezoid
of the slit and the pixel convolved with the sinc^2 of the pupil, area 1. LAB_K, slit 0.222, pupil 0.112 and pixel
0.1485 nm (ex:grt-phone-dispersion), full width at half height 0.2355 nm, "lines about 0.3 nm wide"; A1_K, slit
1.047, pupil 0.184 and pixel 0.2445 nm, full width 1.052 nm, "about 1 nm wide, as in A1". smooth() divides by the
part of the kernel that falls inside the data, which reach 2.5 nm beyond the plotted window, so the edges are right.
Three panels, one above the other, each from 588.5 to 590.2 nm and from 0 to 1.2, each with its own axes: (a) the
atlas, with the NIST wavelengths of D2 and D1 dotted and named at their left, low down; (b) through LAB_K; (c) through
A1_K. The continuum, 1, is a thin dashed line, and the area between it and the curve, the equivalent width, is shaded.
Asserted: (b) D2 falls to 0.71 near 589.00 nm and D1 to 0.76 near 589.60 nm, and the top between them is 0.92 (0.709,
0.764, 0.918); (c) has one minimum, 0.84 (0.839); the equivalent width over 588.0 to 590.6 nm (eq_width, trapezoids)
is 0.236 nm in the atlas, 0.233 nm in (b) and 0.231 nm in (c). The depths of (b) and (c) and the three widths are
printed in the panels, the depths below the dips (those of (b) below and to the left, clear of the ticks) and the
widths at the lower right. The curves are drawn with every second point of the grid (3401 and 1701 points), the atlas
with all of them.
"""

import numpy as np

from _e3_12 import A1_K, LAB_K, W, eq_width, maxima, smooth, solar
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

H = 0.0005
LAM, F0 = solar(586.0, 593.0, H)
F_LAB = smooth(F0, H, *LAB_K)
F_A1 = smooth(F0, H, *A1_K)
D2, D1 = 588.995095, 589.592424
XR, YR = (588.5, 590.2), (0.0, 1.2)
BOX = (0.0, 0.0, 7.0, 1.3)
WIN = (LAM >= XR[0] - 1e-9) & (LAM <= XR[1] + 1e-9)


def low(f, a, b):
    w = (LAM > a) & (LAM < b)
    i = int(np.argmin(f[w]))
    return float(f[w][i]), float(LAM[w][i])


EW = [eq_width(LAM, f, 588.0, 590.6) for f in (F0, F_LAB, F_A1)]
_d2, _d1 = low(F_LAB, 588.8, 589.2), low(F_LAB, 589.4, 589.8)
_mid = float(F_LAB[(LAM > _d2[1]) & (LAM < _d1[1])].max())
assert round(_d2[0], 2) == 0.71 and round(_d2[1], 2) == 589.00
assert round(_d1[0], 2) == 0.76 and round(_d1[1], 2) == 589.60 and round(_mid, 2) == 0.92
_a1 = low(F_A1, *XR)
assert round(_a1[0], 2) == 0.84 and len(maxima(-F_A1[WIN])) == 1
assert [round(e, 3) for e in EW] == [0.236, 0.233, 0.231]
assert [round(x, 3) for x in (_d2[0], _d1[0], _mid)] == [0.709, 0.764, 0.918]

ALT = ("Three graphs, one above the other, of the light of the Sun from 588.5 to 590.2 nanometres, in units of the "
       "continuum, with the area between the continuum and the curve shaded. (a) The atlas: two deep, narrow dark "
       "lines, D2 at 589.0 falling to about 0.05 and D1 at 589.6 falling to about 0.05, with weak narrow lines "
       "around them; the shaded area is 0.236 nanometres. (b) Through a spectrometer with lines about 0.3 nanometres "
       "wide: two shallow dips, to 0.71 and 0.76, with 0.92 between them; the area is 0.233 nanometres. (c) Through "
       "lines about 1 nanometre wide: one broad dip, to 0.84; the area is 0.231 nanometres.")


@figure("e3-12-solar-d", size=(W(1.0), 3.6), panels=3, cols=1, share=False, alt=ALT)
def solar_d(a, b, c):
    xt = [588.5, 589.0, 589.5, 590.0]
    for k, (cv, f, step) in enumerate(((a, F0, 1), (b, F_LAB, 2), (c, F_A1, 2))):
        fr = ph.Frame(cv, XR, YR, box=BOX)
        fr.axes(r"\lambda", r"\text{flux}", "nm", xticks=xt, yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.25))
        lam, y = LAM[WIN][::step], f[WIN][::step]
        if lam[-1] < XR[1] - 1e-9:
            lam, y = np.append(lam, LAM[WIN][-1]), np.append(y, f[WIN][-1])
        cv.polygon(list(fr.pts(lam, y)) + [fr(XR[1], 1.0), fr(XR[0], 1.0)], fill="accent", color=None,
                   opacity=0.22, layer=FILL)
        fr.curve((lam, y), color="accent", width=style.CURVE if k else style.VECTOR)
        cv.path([fr(XR[0], 1.0), fr(XR[1], 1.0)], color="ink", width=style.CONSTR, dash="dashed")
        cv.text(fr(590.28, 0.38), f"{EW[k]:.3f} nm", pos="left", gap=0)
        if k == 0:
            for lam0, name in ((D2, r"\mathrm{D}_2"), (D1, r"\mathrm{D}_1")):
                cv.path([fr(lam0, 0.0), fr(lam0, 1.05)], color="ink", width=style.CONSTR, dash="dotted")
                # low down, where the cores are narrow, so that (a) is no taller than (b) and (c)
                cv.label(fr(lam0, 0.3), name, pos="left", gap=6)
    b.label(ph.Frame(b, XR, YR, box=BOX)(_d2[1], _d2[0]), "0.71", pos="below left", gap=3)
    b.label(ph.Frame(b, XR, YR, box=BOX)(_d1[1], _d1[0]), "0.76", pos="below left", gap=3)
    c.label(ph.Frame(c, XR, YR, box=BOX)(_a1[1], _a1[0]), "0.84", pos="below", gap=3)
