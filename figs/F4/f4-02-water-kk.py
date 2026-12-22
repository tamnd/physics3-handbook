"""F4, Chapter 2, fig:ctr-water-kk. The index of water computed from its absorption.

The table of data/F4/water-optical, all 1247 rows, in the wave number x = 1/lambda; ln kappa is interpolated against
ln x on 400000 points evenly spaced in ln x over the table. The direct relation eq:ctr-kk-index is computed as in
step 3 of lab:ctr-water-index: the trapezoid rule on (x' kappa(x') - x kappa(x))/(x'^2 - x^2), plus x kappa(x) times
the principal value ln|(b - x)(a + x)/((b + x)(a - x))|/(2x). The subtracted relation eq:ctr-kk-subtracted is the
table index at the anchor 1.000 um plus the difference of the direct integrals at x and at the anchor.
(a) n against log10 lambda from 0.2 um to 2 um: the table (ink, interpolated against ln x), the direct relation
(dashed) and the subtracted one (accent), at 61 wavelengths; the anchor is a hollow dot on the accent curve. At
0.590 um (dots) the table has 1.3336, the direct relation gives 1.3791 and the subtracted one 1.3303; at 0.400 um
and 0.700 um the subtracted relation gives 1.3422 and 1.3271 (all asserted). (b) The share of the integral at
0.590 um that comes from the wave numbers above 1/lambda', the wavelengths below lambda', against log10 lambda'
from 0.03 um to 1 mm: for the direct relation (dashed), which is 1.004 from 0.2 um to 2 um, and for the subtracted
one (accent), which is 0.675 there and 0.931 at 10 um (asserted).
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
LAM, NT, KT = np.array([[float(v) for v in r] for r in rows[1:]]).T
WN = 1 / LAM
ORDER = np.argsort(WN)
WN, NT, KT = WN[ORDER], NT[ORDER], KT[ORDER]
GRID = np.exp(np.linspace(math.log(WN[0]), math.log(WN[-1]), 400000))
KG = np.exp(np.interp(np.log(GRID), np.log(WN), np.log(KT)))
ANCHOR = 1.0


def table(lam):
    return float(np.interp(math.log(1 / lam), np.log(WN), NT))


def parts(lam):
    """The integrand with the pole taken out, and the principal-value term, at the wavelength lam."""
    x = 1 / lam
    k0 = float(np.interp(math.log(x), np.log(GRID), KG))
    f = (GRID * KG - x * k0) / (GRID * GRID - x * x)
    f[~np.isfinite(f)] = 0.0
    a, b = GRID[0], GRID[-1]
    return f, x * k0 * math.log(abs((b - x) * (a + x) / ((b + x) * (a - x)))) / (2 * x)


def integral(lam):
    f, c = parts(lam)
    return np.trapezoid(f, GRID) + c


I1 = integral(ANCHOR)


def direct(lam):
    return 1 + 2 / math.pi * integral(lam)


def subtracted(lam):
    return table(ANCHOR) + 2 / math.pi * (integral(lam) - I1)


L59 = 0.59020108
assert round(table(L59), 4) == 1.3336 and round(direct(L59), 4) == 1.3791 and round(subtracted(L59), 4) == 1.3303
assert round(subtracted(0.4), 4) == 1.3422 and round(subtracted(0.7), 4) == 1.3271
assert round(table(ANCHOR), 4) == 1.3217

LS = np.logspace(math.log10(0.2), math.log10(2.0), 61)
ND = np.array([direct(v) for v in LS])
NS = np.array([subtracted(v) for v in LS])
NTAB = np.array([table(v) for v in LS])


def from_short(f):
    """The integral of f from each grid point to the top of the grid."""
    seg = (f[1:] + f[:-1]) / 2 * np.diff(GRID)
    return np.concatenate([np.cumsum(seg[::-1])[::-1], [0.0]])


FA, CA = parts(L59)
F1, C1 = parts(ANCHOR)
CD = from_short(FA)
CS = from_short(FA - F1)
SD = CD / (CD[0] + CA)
SS = CS / (CS[0] + CA - C1)


def share(s, lam):
    return float(s[np.searchsorted(GRID, 1 / lam)])


assert round(share(SD, 0.2), 3) == 1.004 and round(share(SD, 2.0), 3) == 1.004
assert round(share(SS, 0.2), 3) == 0.675 and round(share(SS, 10.0), 3) == 0.931
KEEP = np.flatnonzero((GRID > 1 / 1000) & (GRID < 1 / 0.03))[::100]       # every 100th point, for the drawing
XB = np.log10(1 / GRID[KEEP])

ALT = ("(a) The refractive index of water against the wavelength from 0.2 to 2 micrometres. The table falls from "
       "about 1.45 to 1.30. The dashed direct result lies above it by about 0.03 to 0.05 everywhere. The coloured "
       "subtracted result meets the table at 1 micrometre, marked by a hollow dot, and stays close to it, a little "
       "below it at short wavelengths. Dots mark the three values at 0.59 micrometres. (b) The share of the result "
       "at 0.59 micrometres from the wavelengths below a cut, against the cut from 0.03 micrometres to 1 "
       "millimetre. The dashed direct share climbs to 1 by 0.2 micrometres and stays there. The coloured "
       "subtracted share climbs to about two thirds by 0.2 micrometres, stays flat across the visible and near "
       "infrared, then climbs in steps at the infrared bands to 1.")


@figure("f4-02-water-kk", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def water_kk(a, b):
    lo, hi = math.log10(0.2), math.log10(2.0)
    f = ph.Frame(a, (lo, hi), (1.28, 1.5), box=(0, 0, 2.4, 1.9))
    f.axes("\\lambda\\;(\\mu\\mathrm{m})", "n", "", "",
           xticks=[lo, math.log10(0.5), 0, hi], xticklabels=["0.2", "0.5", "1", "2"],
           yticks=[1.3, 1.4, 1.5], grid=False)
    x = np.log10(LS)
    f.curve((x, NTAB), color="ink", width=style.CURVE)
    f.curve((x, ND), color="ink", width=style.CTRL, dash="dashed")
    f.curve((x, NS), color="accent", width=style.CURVE)
    for v in (table(L59), direct(L59), subtracted(L59)):
        f.point(math.log10(L59), v, r=1.8)
    f.point(0.0, table(ANCHOR), r=2.0, hollow=True)
    a.caption = "the index"

    g = ph.Frame(b, (-1.5, 3), (0, 1.1), box=(0, 0, 2.4, 1.9))
    g.axes("\\lambda'\\;(\\mu\\mathrm{m})", "", "", "",
           xticks=[-1, 0, 1, 2, 3], xticklabels=["0.1", "1", "10", "10^{2}", "10^{3}"],
           yticks=[0, 0.5, 1], grid=False)
    b.path([g(-1.5, 1), g(3, 1)], color="light", width=style.GRID)
    g.curve((XB, SD[KEEP]), color="ink", width=style.CTRL, dash="dashed")
    g.curve((XB, SS[KEEP]), color="accent", width=style.CURVE)
    b.caption = "where it comes from"
