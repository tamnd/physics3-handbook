"""Q1, Chapter 1, fig:cri-lab-lamp. A SIMULATED row of the photo of a fluorescent lamp through the phone
spectrometer of lab:cri-phone-spectrometer, not a measurement: the five mercury lines of the calibration (NIST,
data/Q1/nist-hg-lines) at the model pixels, on the emission of a lamp phosphor of three colours (a broad blue band
near 450 nm, terbium lines near 487, 543.5 and 587 nm, a europium line near 611.6 nm) with widths and heights of a
model. Each mercury line is 6 px wide at half its height, the width of the image of a slit of 0.3 mm.

The program checks the pixels that the alt text and the caption name.
"""

import math

from _q1_01 import HG_LAB, HG_READ, lab_lambda, lab_pixel

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HG_H = (0.35, 0.75, 1.0, 0.22, 0.24)
PHOS = ((450.0, 50.0, 0.10), (487.0, 6.0, 0.22), (543.5, 3.0, 0.55), (587.0, 5.0, 0.12), (611.6, 4.0, 0.85))
assert [round(lab_pixel(w)) for w, _, _ in PHOS] == [1355, 1549, 1861, 2126, 2291]
assert [round(lab_pixel(w)) for w in HG_LAB] == [1122, 1281, 1876, 2062, 2076]
assert round(lab_pixel(546.075) - lab_pixel(543.5)) == 15


def gauss(x, x0, w):
    return math.exp(-4 * math.log(2) * ((x - x0) / w) ** 2)


def row(x: float) -> float:
    lam = lab_lambda(x)
    s = sum(h * gauss(x, xr, 6.0) for xr, h in zip(HG_READ, HG_H))
    return s + sum(h * gauss(lam, w0, fw) for w0, fw, h in PHOS)


ALT = ("A plot of brightness against the pixel position from 1000 to 3000 px. Five narrow peaks are marked with "
       "their wavelengths: 404.7 nm at 1120 px, 435.8 nm at 1282 px, 546.1 nm at 1876 px, the highest, and the "
       "pair 577.0 and 579.1 nm at 2063 and 2074 px. Unmarked peaks of the phosphor stand at about 1549, 1861, "
       "2126 and 2291 px, the last one tall, with a low broad band near 1355 px.")


@figure("q1-01-lab-lamp", size=(FULL, 2.3), alt=ALT)
def lamp(c):
    g = ph.Frame(c, (1000, 3000), (0, 1.25), box=(0, 0, 9.0, 2.8))
    g.axes("X", "", "px", "", xticks=[1000, 1500, 2000, 2500, 3000], yticks=[])
    c.label(g(1000, 1.25) + (0, 0.25), r"\text{brightness}", pos="right", gap=4)
    g.curve(row, 1000, 3000, color="ink", width=style.CTRL, n=4000)
    tags = ("404.7", "435.8", "546.1", "", "")
    for x, h, t in zip(HG_READ, HG_H, tags):
        if t:
            c.label(g(x, row(x)), t, pos="above", size="footnotesize", color="accent")
    xd = (HG_READ[3] + HG_READ[4]) / 2
    c.label(g(xd, row(HG_READ[4]) + 0.02), r"577.0,\ 579.1", pos="above", size="footnotesize", color="accent")
    c.text(g(2291, row(2291)), "phosphor", pos="right", color="muted")
