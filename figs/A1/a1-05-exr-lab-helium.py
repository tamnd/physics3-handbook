"""A1, Chapter 5, fig:spc-exr-lab-helium. A SIMULATED row of the photo of a helium discharge tube through the DVD
spectroscope of the sample record of lab:spc-dvd-spectroscope, not a measurement: the brightness against the pixel
x, with the four brightest peaks marked by their readings HE_READ.

The peaks are the He I lines of the NIST ASD between 440 and 680 nm (data/A1/nist-lines: 447.1, 501.6, 587.6 and
667.8 nm), each LAB_FWHM = 4 px wide at its simulated reading, with the height of the NIST intensity times the camera
response of the model. The program checks the readings and the order of the heights that the alt text gives.
"""

import math

import numpy as np

import _a1_05 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

INT = {447.14802: 200, 501.56783: 100, 587.5621: 500, 667.8151: 100}
H = [INT[w] * float(k.camera_response(w)) for w in k.LAB_HE]
H = [h / max(H) for h in H]
assert k.HE_READ == (1690, 1912, 2262, 2598)
assert [round(h, 2) for h in H] == [0.39, 0.2, 1.0, 0.04]


def row(x):
    x = np.asarray(x, float)
    return sum(h * np.exp(-4 * math.log(2) * ((x - xr) / k.LAB_FWHM) ** 2) for xr, h in zip(k.HE_READ, H))


ALT = ("A simulated row of a photo, not a measurement: brightness against the pixel x from 1400 to 2800, dark "
       "except for four narrow peaks, marked with their pixels: 1690, of medium height; 1912, low; 2262, the "
       "highest; and 2598, the lowest.")


@figure("a1-05-exr-lab-helium", size=(FULL, 1.9), aspect="auto", alt=ALT)
def helium(c):
    g = ph.Frame(c, (1400, 2800), (0, 1.0), box=(0, 0, 10.0, 2.2))
    g.axes("x", "", "px", "", xticks=[1400, 1600, 1800, 2000, 2200, 2400, 2600, 2800], yticks=[], grid=False)
    c.text(g(1400, 1.0) + (0, 0.25), "brightness", pos="right", gap=4)
    xs = np.arange(1400, 2800.1, 0.5)
    g.curve((xs, row(xs) * 0.85), color="ink", width=style.CTRL)
    for x, h in zip(k.HE_READ, H):
        c.label(g(x, h * 0.85), str(x), pos="above", size="footnotesize", color="accent")
