"""E3, Chapter 12, fig:grt-lab-mercury (lab lab:grt-dvd-spectrometer). A simulated row of the photo of a fluorescent
lamp in the sample record, not a measurement.

The model of the sample record (calc10.py, rec_px and rec_lam of _e3_12b): a DVD with d = 741 nm lit 0.5 degrees from
square, the camera turned by 50.4 degrees with its axis at the pixel 2028, f = 3014.2 px. The five lines of mercury
(hg-lines.csv, data/Q1/nist-hg-lines, wavelengths in air) stand at the pixels of the record, 1123.8, 1290.0, 1913.2,
2108.8 and 2123.2 (the model pixels plus reading errors below 0.32 px, asserted). Each line has the shape of the
lab kernel (s = 0.247, z = 0.112, p = 0.1485 nm, kernel of _e3_12) turned into pixels with the local step of the
model, from 0.19 nm per pixel at 404 nm to 0.15 at 579 nm (line_px). Peak heights, a photo and not the NIST
intensities: 0.50 (404.66), 0.85 (435.83), 1.00 (546.07), 0.32 (576.96), 0.30 (579.07). The phosphor of the lamp
adds three broad bands, Gaussians in wavelength: 487 nm (height 0.18, full width at half height 18 nm), 545 nm
(0.30, 12 nm) and 611 nm, the strongest (0.55, 16 nm). The sum, scaled to its largest value, is drawn against
the pixel x from 900 to 3300 (samples every 0.25 px), with the row as a strip of colour above it (strip of _e3_12b,
gain 1.4, every pixel; runs narrower than 0.02 in widened to 0.02 in, the brightest on top, so that the lines show).

The lines carry their wavelengths in air, in nm, rounded to 0.01. The inset, at the upper right, shows the yellow
pair from the pixel 2098 to 2134, 14.4 px apart (asserted), with its labels; the dip between them falls below half of
the lower peak (asserted), so the pair is resolved; the label of 579.07 nm stands a little higher, clear of
the other. A dashed box marks the pair in the main plot. The plot is marked
"simulated".
"""

import math

import numpy as np

from _e3_12b import W, line_px, nist, rec_lam, rec_px, rec_step, strip
from phb.figlib import figure, physics as ph, style

HG = [404.6565, 435.8335, 546.0750, 576.9610, 579.0670]
XREC = [1123.8, 1290.0, 1913.2, 2108.8, 2123.2]
PEAK = [0.50, 0.85, 1.00, 0.32, 0.30]
BANDS = [(487.0, 0.18, 18.0), (545.0, 0.30, 12.0), (611.0, 0.55, 16.0)]
_tab = dict(nist("Q1/nist-hg-lines/extract/hg-lines.csv"))
assert all(lam in _tab for lam in HG)
assert all(abs(rec_px(lam) - x) < 0.32 for lam, x in zip(HG, XREC, strict=True))
assert round(XREC[4] - XREC[3], 1) == 14.4
assert all(0.15 < rec_step(lam) < 0.19 for lam in HG)

X0, X1 = 900.0, 3300.0
XS = np.arange(X0, X1 + 0.125, 0.25)


def light(xs):
    lam = rec_lam(xs)
    y = np.zeros_like(xs)
    for (l0, h, fw) in BANDS:
        y += h * np.exp(-4 * math.log(2) * ((lam - l0) / fw) ** 2)
    for lam0, x0, h in zip(HG, XREC, PEAK, strict=True):
        y += line_px(xs, x0, lam0, h)
    return y


Y = light(XS)
TOP = Y.max()
Y = Y / TOP
# the inset: the yellow pair
IX = np.arange(2098.0, 2134.0 + 0.025, 0.05)
IY = light(IX) / TOP
_a, _b = int(np.argmin(np.abs(IX - XREC[3]))), int(np.argmin(np.abs(IX - XREC[4])))
_pa, _pb = IY[_a - 20:_a + 21].max(), IY[_b - 20:_b + 21].max()
DIP = IY[_a:_b + 1].min()
assert DIP < 0.5 * min(_pa, _pb)
IYMAX = 0.4
assert max(_pa, _pb) < IYMAX

BOX = (0.0, 0.0, 4.6, 1.75)
STRIP = (2.02, 2.17)

ALT = ("A simulated graph of the brightness along one row of the photo of a fluorescent lamp, against the pixel x "
       "from 900 to 3300, with the row as a strip of colour above it. Five sharp lines of mercury stand on three "
       "broad bands of the phosphor: 404.66 nanometres near the pixel 1124, 435.83 near 1290, the tallest at 546.07 "
       "near 1913, and a low yellow pair at 576.96 and 579.07 near 2109 and 2123. The bands peak near 487, 545 and "
       "611 nanometres, the red one the largest. An inset at the upper right shows the yellow pair larger: two "
       "separate peaks 14 pixels apart with a deep dip between them. In the strip the lines show as thin violet, "
       "blue, green and yellow marks on a glow of blue green, green and orange red.")


@figure("e3-12-lab-mercury", size=(W(1.0), 2.75), alt=ALT)
def lab_mercury(c):
    f = ph.Frame(c, (X0, X1), (0.0, 1.0), box=BOX)
    f.axes("", "", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[0, 0.5, 1], grid=False, over=(0.15, 0.1))
    c.label(f(X1, 0.0) + (0.15, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, 1.0) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XS, Y), color="accent", width=style.CTRL)
    names = ["404.66 nm", "435.83 nm", "546.07 nm"]
    for k in range(3):
        c.text(f(XREC[k], Y[int(round((XREC[k] - X0) / 0.25))]), names[k], pos="above", gap=2)
    c.text(f(X0 + 60, 0.93), "simulated", pos="right", gap=2)
    # the strip of colour: the row, one colour per pixel
    xp = np.arange(X0, X1 + 0.5, 1.0)
    strip(c, BOX[0], BOX[2], *STRIP, xp, rec_lam(xp), light(xp) / TOP, gain=1.4, minw=0.02)
    # the pair, marked in the main plot, and the inset
    c.polygon([f(2085, 0.0), f(2147, 0.0), f(2147, 0.42), f(2085, 0.42)], color="muted", width=style.CONSTR,
              dash="dashed")
    g = ph.Frame(c, (2098.0, 2134.0), (0.0, IYMAX), box=(*f(2480, 0.42), *f(3260, 0.95)))
    c.polygon([g(2098, 0), g(2134, 0), g(2134, IYMAX), g(2098, IYMAX)], color="ink", width=style.AXIS, fill="white")
    g.curve((IX, IY), color="accent", width=style.CTRL)
    for x in (2100, 2110, 2120, 2130):
        c.tick(g(x, 0.0), (0, 1))
        c.label(g(x, 0.0), f"{x}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(g(XREC[3], _pa), "576.96 nm", pos="above", gap=2)
    c.text(g(XREC[4], max(_pa, _pb) + 0.075), "579.07 nm", pos="above", gap=2)
    c.segment(f(2147, 0.42), g(2098, 0.0), color="muted", width=style.CONSTR)
