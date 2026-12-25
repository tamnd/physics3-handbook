"""A1, Chapter 13, fig:exo-jwst. The transmission spectrum of WASP-39 b from JWST (NIRSpec PRISM): the transit depth
against the wavelength, with error bars, from data/A1/wasp39b-jwst (rustamkulov2023, the FIREFLY reduction).

The depth is plotted in percent. The features are marked at the local peaks of the data: sodium near 0.59 um,
water near 1.4, 1.9 and 2.8 um, and carbon dioxide near 4.35 um.

Numbers checked below: the depth runs from 2.05 to 2.28 percent; the largest peak is the one of carbon dioxide,
between 4.2 and 4.5 um; the largest error bar is under 0.022 percent.
"""

import numpy as np
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

import _a1_13 as s

W = s.wasp39()
LAM, DEP, ERR = W["lam"], 100 * W["depth"], 100 * W["err"]
assert 2.05 < DEP.min() and DEP.max() < 2.28, (DEP.min(), DEP.max())
assert 4.2 < LAM[np.argmax(DEP)] < 4.5
assert ERR.max() < 0.022, ERR.max()


def peak(lo: float, hi: float) -> tuple[float, float]:
    """The wavelength and the depth of the highest point between lo and hi."""
    m = (LAM >= lo) & (LAM <= hi)
    j = int(np.argmax(DEP[m]))
    return float(LAM[m][j]), float(DEP[m][j])


WATER = r"\mathrm{H_2O}"
FEATURES = [(r"\mathrm{Na}", peak(0.5, 0.7)), (WATER, peak(1.2, 1.6)), (WATER, peak(1.7, 2.1)),
            (WATER, peak(2.6, 3.0)), (r"\mathrm{CO_2}", peak(4.1, 4.6))]
assert abs(FEATURES[0][1][0] - 0.59) < 0.02 and abs(FEATURES[4][1][0] - 4.35) < 0.05

ALT = ("A graph of the transit depth of WASP-39 b, from 2.04 to 2.30 percent, against the wavelength from 0.5 to "
       "5.5 micrometres, as dots with error bars. The depth rises and falls in bumps: a small one marked Na near "
       "0.59 micrometres, three marked water near 1.4, 1.9 and 2.8 micrometres, and the tallest, marked carbon "
       "dioxide, near 4.35 micrometres, where the depth reaches about 2.28 percent.")


@figure("a1-13-jwst", size=(FULL, 2.5), aspect="auto", alt=ALT)
def jwst(c):
    f = ph.Frame(c, (0.5, 5.5), (2.04, 2.32), box=(0, 0, 10.0, 3.6))
    f.axes(r"\lambda\;(\mu\mathrm{m})", r"\delta\;(\%)", "", "", xticks=[1, 2, 3, 4, 5],
           yticks=[2.05, 2.10, 2.15, 2.20, 2.25, 2.30], yticklabels=["2.05", "2.10", "2.15", "2.20", "2.25", "2.30"],
           grid=True)
    f.errorbars(LAM, DEP, yerr=ERR, color="ink", r=0.9, cap=0.0)
    for name, (x, y) in FEATURES:
        near = np.abs(LAM - x) < 0.08
        top = float(np.max(DEP[near] + ERR[near])) + 0.008
        c.label(f(x, top), name, pos="above", size="footnotesize")
