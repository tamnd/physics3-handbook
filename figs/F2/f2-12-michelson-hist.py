"""F2, Chapter 12, fig:sys-michelson-hist. Michelson's 100 values of 1879 with his corrections, against c.

The 100 values MI_V of the table [@michelson1880, pp. 135-138], in air as printed, each raised by the two corrections
that Michelson added to their mean, 12 km/s for the temperature and 80 km/s for the vacuum (p. 141), as a histogram in
cells of 50 km/s. Under it: the mean, 299944.4 km/s, with +-2 standard uncertainties of the mean, and Michelson's
result 299944 km/s with his limiting error of 51 km/s. A dashed line marks c = 299792.458 km/s. The asserts check the
numbers of the caption.
"""

import numpy as np

from _f2_12 import C_KMS, MI_COR_T, MI_COR_VAC, MI_FINAL, MI_LIMIT, MI_MEAN, MI_U, MI_V, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VV = MI_V + MI_COR_T + MI_COR_VAC
EDGES = np.arange(299700.0, 300201.0, 50.0)
COUNT, _ = np.histogram(VV, bins=EDGES)
MEAN = MI_MEAN + MI_COR_T + MI_COR_VAC
assert COUNT.sum() == 100 and VV.min() > EDGES[0] and VV.max() < EDGES[-1]
assert not np.any(np.isin(VV, EDGES))
assert f"{MEAN:.1f}" == "299944.4" and f"{2 * MI_U:.1f}" == "15.8" and int(COUNT.max()) == 30 and int(np.argmax(COUNT)) == 4
assert int(COUNT[(EDGES[:-1] < C_KMS) & (EDGES[1:] > C_KMS)][0]) == 0
# the values below c
assert int((VV < C_KMS).sum()) == 2
TOP = 32

ALT = ("A histogram of 100 values of the speed of light in km/s from 299700 to 300200 in cells of 50, counts from 0 to "
       "30, with its peak of 30 in the cell from 299900 to 299950. Under it two horizontal bars about 299944: a short "
       "one labelled mean with 2u, and a longer one labelled limiting error, from 299893 to 299995. A dashed vertical "
       "line labelled c stands at 299792.458, in the left tail of the histogram.")


@figure("f2-12-michelson-hist", size=(FULL, 2.6), aspect="auto", alt=ALT)
def hist(c):
    f = ph.Frame(c, (299700, 300200), (0, TOP), box=(0, 0.8, 4.6, 1.9))
    g = ph.Frame(c, (299700, 300200), (0, 1), box=(0, 0, 4.6, 0.55))
    f.axes("V", r"\text{count}", r"\mathrm{km/s}", "", xticks=(299700, 299800, 299900, 300000, 300100, 300200),
           yticks=(0, 10, 20, 30), grid=False, over=0.1)
    for lo, n in zip(EDGES[:-1], COUNT):
        if n:
            c.region([f(lo, 0), f(lo + 50, 0), f(lo + 50, n), f(lo, n)], color="accent", k=0.6, edge="accent")
    hbar(c, g, MEAN - 2 * MI_U, MEAN + 2 * MI_U, 0.75, color="ink", mark=0.05)
    c.label(g(MEAN + 2 * MI_U, 0.75), r"\text{mean} \pm 2u", pos="right")
    hbar(c, g, MI_FINAL - MI_LIMIT, MI_FINAL + MI_LIMIT, 0.2, color="ink", mark=0.05)
    c.label(g(MI_FINAL + MI_LIMIT, 0.2), r"\text{limiting error}", pos="right")
    c.segment(g(C_KMS, 0), f(C_KMS, TOP), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(C_KMS, TOP), "c", pos="above", color="muted")
