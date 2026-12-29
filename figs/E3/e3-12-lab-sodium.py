"""E3, Chapter 12, fig:grt-lab-sodium (lab lab:grt-dvd-spectrometer). The D lines in the sample record, simulated.

Both panels plot the light against the pixel x from 2160 to 2225: the dots are the pixels of the sun row and the
sodium row of the sample record of calc12c.py (record of _e3_12b, rebuilt with its seed: a DVD with d = 741 nm lit
0.5 degrees from square behind a collimator of 333 mm, the camera turned by 50.4 degrees, its axis at the pixel 2028,
f = 4250/1.41 px, so 0.146 nm per pixel near the D lines), and the curve is the computed light of that spectrometer,
the same model without the noise, at every 0.02 px (rec_lam of _e3_12b maps x to the wavelength). The kernel of the
record: the slit 0.2225 nm (0.1 mm over 333 mm), the pupil 0.110 nm and one pixel, 0.146 nm (kernel of _e3_12).
(a) Sunlight on white paper: the residual flux of the Sun (solar of _e3_12: windows.csv "Na D" and atlas.csv,
    data/A1/solar-spectrum, Kurucz 2005) through that kernel. The record multiplies it by a gentle slope of the
    camera, 1 - 0.0006 (lam - 560), and scales it to 200; both curve and dots are divided by that slope and scale, so
    1 is the band around the lines (the noise-free row is asserted to be the curve times them). The two dark lines
    dip to 0.71 (D2) and 0.76 (D1) (asserted within 0.006, as the text).
(b) A low-pressure sodium lamp: D2 (588.995 nm, strength 2) and D1 (589.592 nm, strength 1) on a faint even glow, as
    in the record, divided by 200, so the top of D2 is 1; above the glow the tops stand in the ratio 2.0 (asserted
    within 0.1).
A short tick above each line marks the pixel read in the record by eq:grt-lab-top (asserted): 2190.0 and 2194.2 in
(a), 2189.9 and 2194.0 in (b). The ticks run from 1.07 to 1.15 with D2 and D1 above them, inside the frame (up to
1.32), so that the word brightness above the frame stays clear of them; the dots next to them stay below 1.05
(asserted).
"""

import numpy as np

from _e3_12 import D1, D2, kernel, smooth, solar
from _e3_12b import REC_SLIT, W, rec_lam, rec_px, rec_step, rec_zp, record, top
from phb.figlib import figure, physics as ph, style

X0, X1 = 2160, 2225
XS = np.arange(X0, X1 + 0.01, 0.02)
XP = np.arange(X0, X1 + 1, dtype=float)
REC = record()
H = 0.0005
LAM, FLUX = solar(580.0, 599.0, H)
SUN = smooth(FLUX, H, REC_SLIT, rec_zp(589.3), rec_step(589.3))


def slope(x):
    return 1.0 - 0.0006 * (rec_lam(x) - 560.0)


def sun(x):
    return np.interp(rec_lam(x), LAM, SUN)


_xa = np.arange(4032.0)
_w = (rec_lam(_xa) > 586) & (rec_lam(_xa) < 593)
SCALE = 200.0 / np.max((sun(_xa) * slope(_xa))[_w])
assert np.allclose(REC["sun"][1][X0:X1 + 1], SCALE * slope(XP) * sun(XP), rtol=1e-9)
YA = sun(XS)
PA = REC["sun"][0][X0:X1 + 1] / (SCALE * slope(XP))


def lamp(x):
    y = 0.5 + 0 * np.asarray(x, float)
    for l0, s in ((D2, 2.0), (D1, 1.0)):
        kx, kk = kernel(0.001, REC_SLIT, rec_zp(l0), rec_step(l0))
        y = y + s * np.interp(rec_lam(x) - l0, kx, kk, left=0, right=0) * rec_step(l0)
    return y


TOPL = lamp(np.arange(4032.0)).max()
assert np.allclose(REC["lamp"][1][X0:X1 + 1], 200.0 * lamp(XP) / TOPL, rtol=1e-9)
YB = lamp(XS) / TOPL
PB = REC["lamp"][0][X0:X1 + 1] / 200.0


def extreme(xs, ys, lo, hi, fn):
    m = (xs >= lo) & (xs <= hi)
    i = fn(ys[m])
    return xs[m][i], ys[m][i]


XA2, DA2 = extreme(XS, YA, 2187.0, 2192.0, np.argmin)
XA1, DA1 = extreme(XS, YA, 2192.0, 2197.0, np.argmin)
XB2, TB2 = extreme(XS, YB, 2187.0, 2192.0, np.argmax)
XB1, TB1 = extreme(XS, YB, 2192.0, 2197.0, np.argmax)
GLOW = 0.5 / TOPL
assert abs(DA2 - 0.71) < 0.006 and abs(DA1 - 0.76) < 0.006
assert abs((TB2 - GLOW) / (TB1 - GLOW) - 2.0) < 0.1
READ_A = tuple(round(top(REC["sun"][0], rec_px(l0), True, 1), 1) for l0 in (D2, D1))
READ_B = tuple(round(top(REC["lamp"][0], rec_px(l0), False, 1), 1) for l0 in (D2, D1))
assert READ_A == (2190.0, 2194.2) and READ_B == (2189.9, 2194.0)
for _p, _r in ((PA, READ_A), (PB, READ_B)):
    assert all(_p[int(round(x)) - X0 + k] < 1.05 for x in _r for k in (-1, 0, 1))
assert max(PA.max(), PB.max()) < 1.2

BOX = (0.0, 0.0, 2.2, 1.6)
XT = [2160, 2180, 2200, 2220]

ALT = ("Two graphs, simulated, of the light against the pixel x from 2160 to 2225, each with a smooth curve and "
       "dots at the whole pixels that scatter a little about it. (a) Sunlight on white paper: the curve stays near "
       "1 and dips twice, close together, to about 0.71 near the pixel 2190 and to about 0.76 near 2194, with a few "
       "shallower dips around. (b) A low-pressure sodium lamp: on a faint glow near 0.3 two bright peaks at the "
       "same pixels, the left one, D2, twice as bright as the right one, D1. A short tick above each line marks the "
       "pixel read in the record.")


def panel(c, ys, pts, reads, ymax, cap):
    f = ph.Frame(c, (X0, X1), (0.0, ymax), box=BOX)
    f.axes("", "", xticks=XT, yticks=[0, 0.5, 1], grid=False, over=(0.12, 0.1))
    c.label(f(X1, 0.0) + (0.12, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, ymax) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XS, ys), color="accent", width=style.CTRL)
    for x, y in zip(XP, pts, strict=True):
        f.point(x, y, r=1.1)
    for x, name, pos in zip(reads, ("D2", "D1"), ("above left", "above right"), strict=True):
        c.segment(f(x, 1.07), f(x, 1.15), color="ink", width=style.CTRL)
        c.text(f(x, 1.15), name, pos=pos, gap=1)
    c.caption = cap


@figure("e3-12-lab-sodium", size=(W(1.0), 2.3), panels=2, share=True, alt=ALT)
def lab_sodium(a, b):
    panel(a, YA, PA, READ_A, 1.32, "sunlight on paper")
    panel(b, YB, PB, READ_B, 1.32, "sodium lamp")
