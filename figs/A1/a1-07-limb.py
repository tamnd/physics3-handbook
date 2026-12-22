"""A1, Chapter 7, fig:str-limb. The darkening of the Sun towards its edge. a, the Sun on 8 May 2024 at 00:00 TAI in
visible light by the HMI of SDO, with the darkening kept (data/A1/hmi-jsoc, ic-disk.csv: means of 16 x 16 pixels of the
4096 image), drawn in eight grey levels. b, the brightness across the disk by the Eddington approximation,
I/I_centre = (2 + 3 mu)/5 with mu = sqrt(1 - (r/R)^2) (carroll2007). Courtesy of NASA/SDO and the AIA, EVE, and HMI
science teams.

The grey values of the image are not a calibrated intensity (the JSOC page gives no scale), so panel a is drawn in
levels only, and the numbers of the text come from the law of panel b. The program checks what the caption and the
text say: the image is darker towards the edge in every ring; the law gives 1 at the centre, 0.76 at r = 0.8 R and
0.4 at the edge; half the radius of the disk loses only 7 percent.
"""

import math
import os

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib.physics import Frame

from _a1_07 import JSOC, eddington, fill_levels, hex_image, jsoc_info

INFO = jsoc_info()
IMG = hex_image(os.path.join(JSOC, "ic-disk.csv"), (256, 256))
R = INFO["r_4096"] / 16                       # the radius of the disk in pixels of the 256 image
CX = (INFO["x_c_4096"] - 7.5) / 16            # the centre, as the column and the row of the 256 image
CY = (INFO["y_c_4096"] - 7.5) / 16
yy, xx = np.mgrid[0:256, 0:256]
RR = np.hypot(xx - CX, yy - CY) / R

EDGES = (20, 44, 64, 82, 98, 112, 124, 134)   # grey values: the lower edge of each of the eight levels
LEV = np.searchsorted(EDGES, IMG, side="right") - 1
LEV[RR > 1.0] = -1
SHADES = tuple(tint("ink", k) for k in (0.05, 0.2, 0.35, 0.48, 0.6, 0.72, 0.84, 0.95))

# the image darkens outward in every ring
med = [float(np.median(IMG[(RR >= a) & (RR < a + 0.1)])) for a in np.arange(0, 1.0, 0.1)]
assert all(b < a for a, b in zip(med, med[1:])), med
assert 140 <= med[0] <= 150


def law(rho):
    return float(eddington(math.sqrt(max(0.0, 1 - rho * rho))))


assert abs(law(0) - 1) < 1e-12 and abs(law(1) - 0.4) < 1e-12
assert abs(law(0.8) - 0.76) < 1e-12
assert abs(law(0.5) - 0.92) < 0.01           # half the radius: 7 or 8 percent fainter

ALT = ("Two panels. a, the Sun in visible light in eight shades of grey: the centre of the disk is the palest, and "
       "the shades darken in rings towards the edge, which is a dark grey rim. A few small dark spots lie on the "
       "disk, the largest group below and right of the centre. b, a graph of the brightness, as a fraction of the "
       "centre, against the distance from the centre as a fraction of the radius. The curve starts flat at 1, "
       "falls slowly to 0.92 at half the radius and 0.76 at 0.8, then drops steeply to 0.4 at the edge.")


@figure("a1-07-limb", size=(FULL, 2.45), panels=2, alt=ALT)
def limb(a, b):
    a.view(-1.12, 1.12, -1.12, 1.12)
    t = np.linspace(0, 2 * np.pi, 241)
    a.polygon(np.stack([np.cos(t), np.sin(t)], axis=1), fill=SHADES[0], color="muted", width=style.CONSTR)
    fill_levels(a, LEV, -CX / R - 0.5 / R, CY / R + 0.5 / R, 1 / R, 1 / R, SHADES)
    a.caption = "the Sun, 8 May 2024"

    f = Frame(b, (0, 1.0), (0, 1.1), box=(0, 0, 2.6, 2.0))
    f.axes("r/R", "I/I_\\mathrm{c}", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0))
    f.curve(lambda r: law(r), 0, 1, n=400)
    for r in (0.5, 0.8, 1.0):
        f.point(r, law(r), color="accent")
    b.label(f(0.5, law(0.5)), "0.92", pos="below left")
    b.label(f(0.8, law(0.8)), "0.76", pos="below left")
    b.label(f(1.0, law(1.0)), "0.4", pos="right")
    b.text(f(0.42, 0.5), "Eddington law", pos="center")
    b.caption = "brightness across the disk"
