"""A1, Chapter 13, fig:exo-valley. The radius valley: the number of planets in bins of radius, for the 900 planets of
the California-Kepler Survey with well measured stars (fulton2017, Table 2; data/A1/cks-radii).

The bins are 0.06 wide in log10 of the radius, with edges at 0.5 x 10^(0.06 n) Earth radii, from 0.87 to 20.8 (the
bins of data/A1/cks-radii/fetch.py). The counts are raw, not corrected for the chance of a transit or the limits of
detection. The few planets outside the range are left out.

Numbers checked below: 900 planets; 82, 49 and 90 planets in the bins from 1.51 to 1.73, 1.73 to 1.99 and 1.99 to
2.29 Earth radii (the caption: few between 1.5 and 2), so the bin in the valley holds less than two thirds of
either neighbour; the two peaks are in the bins centred near 1.2 and 2.1 Earth radii.
"""

import math
import os

import numpy as np
from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

import _a1_13 as s

R = np.array([r["radius_re"] for r in s.rows(os.path.join(s.DATA, "cks-radii", "extract", "cks-radii.csv"))],
             float)
assert len(R) == 900
EDGES = math.log10(0.5) + 0.06 * np.arange(4, 28)
N, _ = np.histogram(np.log10(R), bins=EDGES)
I = [int(np.argmin(abs(EDGES - math.log10(x)))) for x in (1.51, 1.73, 1.99)]
assert [int(N[i]) for i in I] == [82, 49, 90], [int(N[i]) for i in I]
assert N[I[1]] < 2 / 3 * min(N[I[0]], N[I[2]])
CEN = 10 ** ((EDGES[:-1] + EDGES[1:]) / 2)
LOW, HIGH = CEN < 1.73, (CEN > 1.99) & (CEN < 4)
assert 1.15 < CEN[LOW][np.argmax(N[LOW])] < 1.3 and 2.0 < CEN[HIGH][np.argmax(N[HIGH])] < 2.2

ALT = ("A histogram of the number of planets, from 0 to about 100, against the radius of the planet from 0.9 to 20 "
       "Earth radii on a logarithmic axis. The bars rise to a peak of about 100 planets near 1.2 Earth radii, fall "
       "to a dip of 49 planets near 1.9 Earth radii, rise again to about 90 between 2 and 2.6 Earth radii and then "
       "fall off, with few planets larger than 4 Earth radii.")


@figure("a1-13-valley", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def valley(c):
    top = 10 * math.ceil(N.max() / 10) + 10
    f = ph.Frame(c, (EDGES[0], EDGES[-1]), (0, top), box=(0, 0, 7.6, 3.4))
    ticks = [1, 2, 4, 10, 20]
    f.axes(r"R_\mathrm{p}/R_\oplus", "N", xticks=[math.log10(x) for x in ticks], xticklabels=[str(x) for x in ticks],
           yticks=list(range(0, top + 1, 20)), grid=True)
    for lo, hi, n in zip(EDGES[:-1], EDGES[1:], N):
        if n:
            c.polygon([f(lo, 0), f(hi, 0), f(hi, n), f(lo, n)], fill=tint("ink", 0.75), color="ink", width=0.5)
