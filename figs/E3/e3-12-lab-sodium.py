"""E3, Chapter 12, fig:grt-lab-sodium (lab lab:grt-dvd-spectrometer). The D lines in the sample record, simulated.

Both panels plot the light against the pixel x from 2160 to 2225, mapped to wavelengths with the calibration of the
sample record, cal_lam(x) = 562.59 cos(psi) + 474.75 sin(psi), psi = atan((x - 2016)/f), f = 4250/1.41 (_e3_12b),
so that 0.146 nm fall on one pixel near the D lines.
(a) Sunlight on white paper: the residual flux of the Sun (solar of _e3_12: windows.csv "Na D" at its full step and
    atlas.csv outside it, data/A1/solar-spectrum, Kurucz 2005), from 583 to 596 nm at a step of 0.001 nm, through
    the lab kernel (smooth of _e3_12 with LAB_K = (0.247, 0.112, 0.1485) nm, the slit, the pupil and one pixel), so
    1 is the band around the lines. The two dark lines dip to 0.72 (D2) and 0.78 (D1) (asserted within 0.015, as the
    text and calc9.py).
(b) A low-pressure sodium lamp: the two lines D2 (588.995 nm, weight 2) and D1 (589.592 nm, weight 1) with the shape
    of the lab kernel, scaled so that the top of D2 is 1. The tops stand in the ratio 2.0 (asserted within 0.1).
In both the curve is the computed light; the dots are the whole pixels, the curve at each whole x (the kernel holds
the pixel already) plus a noise of standard deviation 0.01 from a fixed seed (numpy default_rng(589)). A short tick
above each line marks the pixel read in the record: 2190.1 and 2193.7 in (a), 2189.8 and 2194.2 in (b); the tops
of the computed curve lie within 0.5 px of them (asserted). The ticks run from 1.05 to 1.13 with D2 and D1 above
them, inside the frame (up to 1.32), so that the word brightness above the frame stays clear of them.
"""

import numpy as np

from _e3_12 import D1, D2, LAB_K, kernel, smooth, solar
from _e3_12b import W, cal_lam
from phb.figlib import figure, physics as ph, style

X0, X1 = 2160.0, 2225.0
XS = np.arange(X0, X1 + 0.01, 0.02)
XP = np.arange(X0, X1 + 0.5, 1.0)
H = 0.001
LAM, FLUX = solar(583.0, 596.0, H)
SUN = smooth(FLUX, H, *LAB_K)
KX, KK = kernel(H, *LAB_K)


def sun(x):
    return np.interp(cal_lam(x), LAM, SUN)


def lamp(x):
    lam = cal_lam(x)
    return 2 * np.interp(lam - D2, KX, KK, left=0.0, right=0.0) + np.interp(lam - D1, KX, KK, left=0.0, right=0.0)


TOPL = lamp(np.arange(2185.0, 2192.0, 0.001)).max()
YA, YB = sun(XS), lamp(XS) / TOPL
_rng = np.random.default_rng(589)
PA = sun(XP) + _rng.normal(0.0, 0.01, len(XP))
PB = lamp(XP) / TOPL + _rng.normal(0.0, 0.01, len(XP))


def extreme(xs, ys, lo, hi, fn):
    m = (xs >= lo) & (xs <= hi)
    i = fn(ys[m])
    return xs[m][i], ys[m][i]


XA2, DA2 = extreme(XS, YA, 2187.0, 2192.0, np.argmin)
XA1, DA1 = extreme(XS, YA, 2192.0, 2197.0, np.argmin)
XB2, TB2 = extreme(XS, YB, 2187.0, 2192.0, np.argmax)
XB1, TB1 = extreme(XS, YB, 2192.0, 2197.0, np.argmax)
assert abs(DA2 - 0.72) < 0.015 and abs(DA1 - 0.78) < 0.015
assert abs(TB2 / TB1 - 2.0) < 0.1
READ_A, READ_B = (2190.1, 2193.7), (2189.8, 2194.2)
assert abs(XA2 - READ_A[0]) < 0.5 and abs(XA1 - READ_A[1]) < 0.5
assert abs(XB2 - READ_B[0]) < 0.5 and abs(XB1 - READ_B[1]) < 0.5

BOX = (0.0, 0.0, 2.2, 1.6)
XT = [2160, 2180, 2200, 2220]

ALT = ("Two graphs, simulated, of the light against the pixel x from 2160 to 2225, each with a smooth curve and dots "
       "at the whole pixels. (a) Sunlight on white paper: the curve stays near 1 and dips twice, close together, to "
       "about 0.72 near the pixel 2190 and to about 0.78 near 2194, with a few shallower dips around. (b) A "
       "low-pressure sodium lamp: on a dark background two bright peaks at the same pixels, the left one, D2, twice "
       "as tall as the right one, D1. A short tick above each line marks the pixel read in the record.")


def panel(c, ys, pts, reads, ymax, cap):
    f = ph.Frame(c, (X0, X1), (0.0, ymax), box=BOX)
    f.axes("", "", xticks=XT, yticks=[0, 0.5, 1], grid=False, over=(0.12, 0.1))
    c.label(f(X1, 0.0) + (0.12, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, ymax) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XS, ys), color="accent", width=style.CTRL)
    for x, y in zip(XP, pts, strict=True):
        f.point(x, y, r=1.1)
    for x, name, pos in zip(reads, ("D2", "D1"), ("above left", "above right"), strict=True):
        c.segment(f(x, 1.05), f(x, 1.13), color="ink", width=style.CTRL)
        c.text(f(x, 1.13), name, pos=pos, gap=1)
    c.caption = cap


@figure("e3-12-lab-sodium", size=(W(1.0), 2.3), panels=2, share=True, alt=ALT)
def lab_sodium(a, b):
    panel(a, YA, PA, READ_A, 1.32, "sunlight on paper")
    panel(b, YB, PB, READ_B, 1.32, "sodium lamp")
