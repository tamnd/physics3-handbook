"""F4, Chapter 2, fig:ctr-water-nk. The optical constants of liquid water.

The table of data/F4/water-optical (Segelstein 1981, through refractiveindex.info): the 1067 rows from 0.034 um to
10 cm (1e5 um) of its 1247, against log10 of the wavelength in vacuum, with the visible, 0.38 um to 0.75 um, shaded.
(a) log10 kappa, with a grid at the powers of 10: kappa is smallest, 7.0e-10, at 0.475 um, reaches 0.66 near 0.09 um
in the ultraviolet, and has its largest value in the range, 2.84, at 9.2 mm (asserted). (b) log10 n: n falls to its
smallest value, 0.797, at 0.046 um in the far ultraviolet, dips to 1.125 near 2.8 um on the short-wave side of the
band at 3 um, and climbs to 8.74 at 10 cm (asserted).
"""

import csv
import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "..", "data", "F4", "water-optical", "extract", "water-nk.csv")
with open(SRC, encoding="utf-8") as fh:
    rows = list(csv.reader(line for line in fh if not line.startswith("#")))
assert rows[0] == ["wavelength_um", "n", "kappa"]
DATA = np.array([[float(v) for v in r] for r in rows[1:]])
assert len(DATA) == 1247
DATA = DATA[DATA[:, 0] <= 1e5]
LAM, N, K = DATA.T
assert len(LAM) == 1067
assert round(K.min(), 11) == 7.0e-10 and round(float(LAM[K.argmin()]), 3) == 0.475
assert round(float(K.max()), 2) == 2.84 and round(float(LAM[K.argmax()])) == 9200
UV = LAM < 0.2
assert round(float(K[UV].max()), 2) == 0.66 and 0.08 < LAM[UV][K[UV].argmax()] < 0.1
assert round(float(N.min()), 3) == 0.797 and round(float(LAM[N.argmin()]), 3) == 0.046
IR = (LAM > 2) & (LAM < 3)
assert round(float(N[IR].min()), 3) == 1.125 and abs(LAM[IR][N[IR].argmin()] - 2.8) < 0.05
assert round(float(N[-1]), 2) == 8.74

X = np.log10(LAM)
VIS = (math.log10(0.38), math.log10(0.75))
XT = [-1, 0, 1, 2, 3, 4, 5]
XL = ["0.1", "1", "10", "10^{2}", "10^{3}", "10^{4}", "10^{5}"]

ALT = ("Two graphs against the wavelength on a logarithmic scale from 0.03 micrometres to 10 centimetres, with the "
       "visible shaded. (a) The extinction index on a logarithmic scale: near 0.1 to 1 in the far ultraviolet, it "
       "falls by nine powers of ten to a minimum in the visible, then climbs with jagged bands through the "
       "infrared to about 1 and above at millimetre wavelengths. (b) The refractive index on a logarithmic scale: "
       "about 0.8 to 1.5 in the ultraviolet, near 1.33 in the visible, with dips on the short-wave side of the "
       "infrared bands, and a climb to almost 9 at the longest wavelengths.")


@figure("f4-02-water-nk", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def water_nk(a, b):
    f = ph.Frame(a, (-1.5, 5), (-10, 1), box=(0, 0, 2.5, 1.9))
    a.region([f(VIS[0], -10), f(VIS[1], -10), f(VIS[1], 1), f(VIS[0], 1)], color="muted", k=0.8)
    f.axes("\\lambda\\;(\\mu\\mathrm{m})", "\\kappa", "", "",
           xticks=XT, yticks=[-10, -8, -6, -4, -2, 0], xticklabels=XL,
           yticklabels=["10^{-10}", "10^{-8}", "10^{-6}", "10^{-4}", "10^{-2}", "1"], grid=True)
    f.curve((X, np.log10(K)), color="ink", width=style.CURVE)
    a.caption = "extinction index"

    g = ph.Frame(b, (-1.5, 5), (math.log10(0.7), 1), box=(0, 0, 2.5, 1.9))
    lo, hi = math.log10(0.7), 1.0
    b.region([g(VIS[0], lo), g(VIS[1], lo), g(VIS[1], hi), g(VIS[0], hi)], color="muted", k=0.8)
    g.axes("\\lambda\\;(\\mu\\mathrm{m})", "n", "", "",
           xticks=XT, yticks=[0, math.log10(2), math.log10(4), math.log10(8)],
           xticklabels=XL, yticklabels=["1", "2", "4", "8"], grid=False)
    b.path([g(-1.5, 0), g(5, 0)], color="light", width=style.GRID)
    g.curve((X, np.log10(N)), color="ink", width=style.CURVE)
    b.caption = "refractive index"
