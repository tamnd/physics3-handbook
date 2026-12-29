"""R1, Chapter 9, fig:cld-opening. The invariant mass of the two muons in each of the 100 000 events of the CMS file
Dimuon_DoubleMu.csv [mccauley2017], from data/R1/cms-dimuons/extract/masses.csv, in bins of 0.01 in log10(M), so
that each bin is 10^0.01 = 1.023 times as wide as the one before it. Both axes are logarithmic.

The 300 bins start at log10(0.3) and end at log10(300), the range of mass that CERN kept. The tallest bin is that of the
J/psi near 3.10 GeV. The labels stand over the tallest bin in a window around each particle: omega (0.70 to 0.86),
phi (0.95 to 1.10), J/psi (2.9 to 3.3), psi(2S) (3.55 to 3.8), Upsilon (9.2 to 9.7) and Z (80 to 100 GeV). A bin
with no event is drawn at the bottom, like a bin with one event. The broad hump from 10 to 20 GeV comes from the
triggers that filled the file, not from a particle.
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/R1/cms-dimuons", "extract", "masses.csv")

with open(DATA, newline="", encoding="utf-8") as fh:
    M = [float(r["M_GeV"]) for r in csv.DictReader(fh)]
assert len(M) == 100000 and min(M) >= 0.3 and max(M) <= 300.0

L0, STEP, NB = math.log10(0.3), 0.01, 300
COUNT = [0] * NB
for m in M:
    COUNT[min(NB - 1, int((math.log10(m) - L0) / STEP))] += 1
assert sum(COUNT) == 100000
EDGE = [L0 + STEP * k for k in range(NB + 1)]
TOP = max(range(NB), key=lambda k: COUNT[k])
assert 3.0 < 10 ** EDGE[TOP] < 3.15 and COUNT[TOP] > 4000

PEAKS = [("\\omega", 0.70, 0.86, "above"), ("\\phi", 0.95, 1.10, "above"),
         ("\\mathrm{J}/\\psi", 2.9, 3.3, "above left"), ("\\psi(2\\mathrm{S})", 3.55, 3.8, "above right"),
         ("\\Upsilon", 9.2, 9.7, "above"), ("\\mathrm{Z}", 80.0, 100.0, "above")]


def tallest(lo, hi):
    """The bin with the most events among those whose middle lies between lo and hi GeV."""
    ks = [k for k in range(NB) if lo <= 10 ** (EDGE[k] + STEP / 2) <= hi]
    return max(ks, key=lambda k: COUNT[k])


X0, X1, Y0, Y1 = L0, math.log10(300.0), 0.0, 4.0
ALT = ("A histogram of the mass of a pair of muons, from 0.3 to 300 GeV across, on a logarithmic scale, with the "
       "number of events in each bin up, also on a logarithmic scale from 1 to 10 thousand. From 0.3 to 8 GeV the "
       "bins hold between about 60 and 300 events. They rise to a broad hump of about 1400 events between 10 and "
       "17 GeV, then fall to a few events above 120 GeV. Sharp peaks stand out at the omega near 0.78 GeV, the phi "
       "near 1.02 GeV, the J slash psi near 3.10 GeV, the tallest with about 5000 events, the psi 2S near 3.69 GeV, "
       "the Upsilon near 9.46 GeV, and a broader peak of the Z near 91 GeV.")


@figure("r1-09-opening", size=(FULL, 2.9), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 4.4, 2.2))
    xt = [0.5, 1, 2, 5, 10, 20, 50, 100, 200]
    f.axes(r"Mc^2", r"N", xunit="GeV", xticks=[math.log10(v) for v in xt], xticklabels=[f"{v:g}" for v in xt],
           yticks=[0, 1, 2, 3, 4], yticklabels=["1", "10", "10^2", "10^3", "10^4"], grid=False)
    pts = [f(X0, Y0)]
    for k in range(NB):
        y = math.log10(COUNT[k]) if COUNT[k] > 1 else Y0
        pts += [f(EDGE[k], y), f(EDGE[k + 1], y)]
    pts.append(f(EDGE[NB], Y0))
    c.polygon(pts, color="accent", width=style.CONSTR, fill=tint("accent", 0.35))
    for name, lo, hi, pos in PEAKS:
        k = tallest(lo, hi)
        c.label(f(EDGE[k] + STEP / 2, math.log10(COUNT[k])), name, pos=pos, gap=3, size="footnotesize")
