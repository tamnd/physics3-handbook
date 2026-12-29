"""E3, Chapter 12, fig:grt-lab-mercury (lab lab:grt-dvd-spectrometer). A simulated row of the photo of a fluorescent
lamp in the sample record, not a measurement.

The row is the mercury row of the sample record of calc12c.py (record of _e3_12b, rebuilt with its seed): a DVD with
d = 741 nm lit 0.5 degrees from square behind a collimator of 333 mm, the camera turned by 50.4 degrees with its axis
at the pixel 2028, f = 4250/1.41 = 3014.18 px (rec_px, rec_lam). The five lines of mercury (hg-lines.csv,
data/Q1/nist-hg-lines, wavelengths in air) have the shape of the kernel of the record (the slit 0.2225 nm, the slit
of 0.1 mm over 333 mm, the pupil 0.110 nm and one pixel, 0.19 nm at 404 nm down to 0.15 at 579 nm); strengths 0.35,
0.8, 1, 0.25 and 0.27 on the bands of the phosphor of calc12c.py (Gaussians at 450, 487, 545, 590 and 611 nm, the
red one the largest), scaled so that the top of 546 nm is 220, with the noise of the record, rounded to whole values
from 0 to 255. Drawn: the values of the pixels from 900 to 3300, joined by straight lines, with the row as a strip of
colour above it (strip of _e3_12b, brightness value/220, gain 1.4; runs narrower than 0.02 in widened to 0.02 in,
the brightest on top, so that the lines show). The tops read by eq:grt-lab-top are asserted: 1123.7, 1290.2,
1913.0, 2109.1 and 2122.8 (record of _e3_12b), within 0.2 px of the model pixels 1123.61, 1290.32, 1913.08, 2108.97
and 2122.91.

The lines carry their wavelengths in air, in nm, rounded to 0.01. The inset, at the upper right, shows the yellow
pair from the pixel 2098 to 2134, the pixels as dots joined by straight lines: 13.95 px apart in the model and 13.7
px as read (asserted), so about 14 pixels; the darkest pixel between them is below half of the lower top (asserted),
so the pair is resolved. A dashed box marks the pair in the main plot. The plot is marked "simulated".
"""

import numpy as np

from _e3_12b import HG, W, nist, rec_lam, rec_px, record, strip, top
from phb.figlib import figure, physics as ph, style

ROW, ROW0 = record()["hg"]
_tab = dict(nist("Q1/nist-hg-lines/extract/hg-lines.csv"))
assert all(lam in _tab for lam in HG)
XREC = [round(top(ROW, rec_px(lam)), 1) for lam in HG]
assert XREC == [1123.7, 1290.2, 1913.0, 2109.1, 2122.8]
assert all(abs(rec_px(lam) - x) < 0.2 for lam, x in zip(HG, XREC, strict=True))
assert round(rec_px(HG[4]) - rec_px(HG[3]), 2) == 13.95 and round(XREC[4] - XREC[3], 1) == 13.7
assert round(float(ROW0.max())) == 220

X0, X1 = 900, 3300
XP = np.arange(X0, X1 + 1, dtype=float)
YP = ROW[X0:X1 + 1]
assert YP.max() <= 240
YMAX = 255.0
# the inset: the yellow pair
I0, I1 = 2098, 2134
IX = np.arange(I0, I1 + 1, dtype=float)
IY = ROW[I0:I1 + 1]
_a, _b = int(round(XREC[3])), int(round(XREC[4]))
_pa, _pb = ROW[_a - 1:_a + 2].max(), ROW[_b - 1:_b + 2].max()
DIP = ROW[_a:_b + 1].min()
assert DIP < 0.5 * min(_pa, _pb)
IYMAX = 100.0
assert IY.max() < IYMAX - 30

BOX = (0.0, 0.0, 4.6, 1.75)
STRIP = (2.02, 2.17)

ALT = ("A simulated graph of the brightness of the pixels, from 0 to 255, along one row of the photo of a fluorescent "
       "lamp, against the pixel x from 900 to 3300, with the row as a strip of colour above it. The values are a "
       "little noisy. Five sharp lines of mercury stand on broad bands of the phosphor: 404.66 nanometres near the "
       "pixel 1124, 435.83 near 1290, the tallest at 546.07 near 1913, and a low yellow pair at 576.96 and 579.07 "
       "near 2109 and 2123. The bands peak near 450, 487, 545, 590 and 611 nanometres, the red one at 611 the "
       "largest. An inset at the upper right shows the yellow pair larger, pixel by pixel: two separate peaks 14 "
       "pixels apart with a deep dip between them. In the strip the lines show as thin violet, blue, green and "
       "yellow marks on a glow of blue, green and orange red.")


@figure("e3-12-lab-mercury", size=(W(0.98), 2.75), alt=ALT)
def lab_mercury(c):
    f = ph.Frame(c, (X0, X1), (0.0, YMAX), box=BOX)
    f.axes("", "", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[0, 100, 200], grid=False, over=(0.15, 0.1))
    c.label(f(X1, 0.0) + (0.15, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, YMAX) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XP, YP), color="accent", width=style.CONSTR)
    names = ["404.66 nm", "435.83 nm", "546.07 nm"]
    for k in range(3):
        i = int(round(XREC[k]))
        c.text(f(XREC[k], ROW[i - 1:i + 2].max()), names[k], pos="above", gap=2)
    c.text(f(X0 + 60, 0.93 * YMAX), "simulated", pos="right", gap=2)
    # the strip of colour: the row, one colour per pixel
    strip(c, BOX[0], BOX[2], *STRIP, XP, rec_lam(XP), YP / 220.0, gain=1.4, minw=0.02)
    # the pair, marked in the main plot, and the inset
    c.polygon([f(2085, 0.0), f(2147, 0.0), f(2147, 95), f(2085, 95)], color="muted", width=style.CONSTR,
              dash="dashed")
    g = ph.Frame(c, (I0, I1), (0.0, IYMAX), box=(*f(2480, 107), *f(3260, 242)))
    c.polygon([g(I0, 0), g(I1, 0), g(I1, IYMAX), g(I0, IYMAX)], color="ink", width=style.AXIS, fill="white")
    g.curve((IX, IY), color="accent", width=style.CTRL)
    for x, y in zip(IX, IY, strict=True):
        g.point(x, y, r=1.1)
    for x in (2100, 2110, 2120, 2130):
        c.tick(g(x, 0.0), (0, 1))
        c.label(g(x, 0.0), f"{x}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(g(XREC[3], _pa), "576.96 nm", pos="above", gap=2)
    c.text(g(XREC[4], max(_pa, _pb) + 0.14 * IYMAX), "579.07 nm", pos="above", gap=2)
    c.segment(f(2147, 95), g(I0, 0.0), color="muted", width=style.CONSTR)
