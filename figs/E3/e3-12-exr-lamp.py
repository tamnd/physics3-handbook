"""E3, Chapter 12, fig:grt-exr-lamp (exercise exr:grt-unknown-lamp). A simulated row of the photo of an unknown lamp
through the spectrometer of the sample record.

The row is the helium row of the sample record of calc12c.py (record of _e3_12b, rebuilt with its seed; the model as
in fig:grt-lab-mercury, with the collimator of 333 mm). The lamp is helium (He I, lines.csv of data/A1/nist-lines,
wavelengths in air, 447.148, 501.568, 587.562 and 667.815 nm), but the figure prints no wavelength and no name of an
element. The four lines, of equal strength, have the shape of the kernel of the record on an even glow (0.3 of the
strength of a line), scaled so that the highest point is 200, with the noise of the record, rounded to whole values
from 0 to 255. Drawn: the values of the pixels from 1000 to 3200, joined by straight lines, with the row as a strip
of colour above it (brightness value/220, gain 1.4; a run narrower than 0.02 in is widened to 0.02 in so that the
lines show), the read pixel of each line printed above it, and the mark "simulated". The tops read by
eq:grt-lab-top are asserted: 1351.1, 1651.9, 2180.0 and 2841.2, within 0.25 px of the model pixels 1351.28,
1651.67, 2180.10 and 2841.29; through the fit of the record (cal_lam of _e3_12b) they give 447.11, 501.60, 587.56 and
668.00 nm (asserted), the last 0.19 nm from 667.815 (asserted, the line the exercise asks about).
"""

import numpy as np

from _e3_12b import HE, W, cal_lam, nist, rec_lam, rec_px, record, strip, top
from phb.figlib import figure, physics as ph, style

ROW = record()["he"][0]
_tab = dict(nist("A1/nist-lines/extract/lines.csv", "He I"))
assert all(any(abs(lam - t) < 6e-4 for t in _tab) for lam in HE)
XREC = [round(top(ROW, rec_px(lam)), 1) for lam in HE]
assert XREC == [1351.1, 1651.9, 2180.0, 2841.2]
assert all(abs(rec_px(lam) - x) < 0.25 for lam, x in zip(HE, XREC, strict=True))
assert [round(float(cal_lam(x)), 2) for x in XREC] == [447.11, 501.60, 587.56, 668.00]
assert round(float(cal_lam(XREC[3])) - HE[3], 2) == 0.19
assert max(abs(float(cal_lam(x)) - lam) for x, lam in zip(XREC[:3], HE[:3], strict=True)) < 0.05

X0, X1 = 1000, 3200
XP = np.arange(X0, X1 + 1, dtype=float)
YP = ROW[X0:X1 + 1]
YMAX = 255.0
assert YP.max() < 230
TOPS = [ROW[int(round(x)) - 1:int(round(x)) + 2].max() for x in XREC]
BOX = (0.0, 0.0, 4.1, 1.5)
STRIP = (1.74, 1.89)
LABELS = [f"{x:.1f}" for x in XREC]

ALT = ("A simulated graph of the brightness of the pixels, from 0 to 255, along one row of the photo of an unknown "
       "lamp, against the pixel x from 1000 to 3200, with the row as a strip of colour above it. Four sharp lines "
       "stand on a faint, even, slightly noisy glow near 65, at the pixels 1351.1, 1651.9, 2180.0 and 2841.2; they "
       "reach about 210, 200, 180 and 160. In the strip they show as thin blue, green, yellow and red marks on a dim "
       "band of all colours.")


@figure("e3-12-exr-lamp", size=(W(0.88), 2.35), alt=ALT)
def exr_lamp(c):
    f = ph.Frame(c, (X0, X1), (0.0, YMAX), box=BOX)
    f.axes("", "", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[0, 100, 200], grid=False, over=(0.15, 0.1))
    c.label(f(X1, 0.0) + (0.15, 0.0), r"\text{pixel } x", pos="right", gap=3)
    c.text(f(X0, YMAX) + (0.0, 0.1), "brightness", pos="right", gap=4)
    f.curve((XP, YP), color="accent", width=style.CONSTR)
    for x, h, lab in zip(XREC, TOPS, LABELS, strict=True):
        c.text(f(x, h), lab, pos="above", gap=2)
    c.text(f(X1, 0.93 * YMAX), "simulated", pos="left", gap=2)
    strip(c, BOX[0], BOX[2], *STRIP, XP, rec_lam(XP), YP / 220.0, gain=1.4, minw=0.02)
