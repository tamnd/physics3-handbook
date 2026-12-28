"""E3, Chapter 12, fig:grt-exr-lamp (exercise exr:grt-unknown-lamp). A simulated row of the photo of an unknown lamp
through the spectrometer of the sample record.

The model of the sample record (calc10.py, rec_px and rec_lam of _e3_12b), as in fig:grt-lab-mercury, without the
bands of a phosphor. The lamp is helium (He I, lines.csv of data/A1/nist-lines, wavelengths in air), but the figure
prints no wavelength and no name of an element: four lines at the pixels 1351.3, 1651.7, 2180.1 and 2841.3, the model
pixels of 447.148, 501.568, 587.562 and 667.815 nm (calc11.py, asserted within 0.06 px). Each line has the shape of
the lab kernel (kernel of _e3_12) in pixels for the local step of the model (line_px). The peak heights follow the
NIST intensities 200, 100, 500 and 100 (the "*" dropped), divided by 500: 0.4, 0.2, 1 and 0.2 (asserted). The light
is drawn against the pixel x from 1000 to 3200 (samples every 0.25 px), with the row as a strip of colour above it
(gain 1.4; a run narrower than 0.02 in is widened to 0.02 in so that the lines show), the pixel of each line
printed above it, and the mark "simulated".
"""

import numpy as np

from _e3_12b import W, line_px, nist, rec_lam, rec_px, strip
from phb.figlib import figure, physics as ph, style

HE = [447.14802, 501.56783, 587.5621, 667.8151]
XP = [1351.3, 1651.7, 2180.1, 2841.3]
_tab = dict(nist("A1/nist-lines/extract/lines.csv", "He I"))
PEAK = [_tab[lam] / 500.0 for lam in HE]
assert PEAK == [0.4, 0.2, 1.0, 0.2]
assert all(abs(rec_px(lam) - x) < 0.06 for lam, x in zip(HE, XP, strict=True))

X0, X1 = 1000.0, 3200.0
XS = np.arange(X0, X1 + 0.125, 0.25)


def light(xs):
    y = np.zeros_like(np.asarray(xs, float))
    for lam, x0, h in zip(HE, XP, PEAK, strict=True):
        y += line_px(xs, x0, lam, h)
    return y


Y = light(XS)
assert abs(Y.max() - 1.0) < 0.02
BOX = (0.0, 0.0, 4.1, 1.5)
STRIP = (1.74, 1.89)
LABELS = ["1351.3", "1651.7", "2180.1", "2841.3"]

ALT = ("A simulated graph of the brightness along one row of the photo of an unknown lamp, against the pixel x from "
       "1000 to 3200, with the row as a strip of colour above it. Four sharp lines stand on a dark background, at "
       "the pixels 1351.3, 1651.7, 2180.1 and 2841.3; the third is the tallest, the first reaches about 0.4 of it, "
       "and the second and the fourth about 0.2. In the strip they show as thin blue, green, yellow and red marks.")


@figure("e3-12-exr-lamp", size=(W(0.9), 2.35), alt=ALT)
def exr_lamp(c):
    f = ph.Frame(c, (X0, X1), (0.0, 1.0), box=BOX)
    f.axes("", "", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[0, 0.5, 1], grid=False, over=(0.15, 0.1))
    c.label(f(X1, 0.0) + (0.15, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, 1.0) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XS, Y), color="accent", width=style.CTRL)
    for x, h, lab in zip(XP, PEAK, LABELS, strict=True):
        c.text(f(x, h), lab, pos="above", gap=2)
    c.text(f(X1, 0.93), "simulated", pos="left", gap=2)
    xp = np.arange(X0, X1 + 0.5, 1.0)
    strip(c, BOX[0], BOX[2], *STRIP, xp, rec_lam(xp), light(xp), gain=1.4, minw=0.02)
