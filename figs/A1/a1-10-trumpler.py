"""A1, Chapter 10, fig:mwy-trumpler. Trumpler's test redone with the open clusters of Gaia: (a) the extinction A_V of
each cluster against its distance, (b) the distance that the cluster would seem to have if the dust were left out,
against its distance.

The clusters are data/A1/open-clusters (Cantat-Gaudin et al. 2020, cantatgaudin2020): the 990 clusters nearer than
3 kpc and within 5 degrees of the plane. Their distances come from the Gaia parallaxes and the photometry of their
members, with the extinction fitted at the same time. The line of (a) is the median of A_V / d over the 990 clusters,
0.68 mag/kpc. In (b) the distance without dust is 10^((m - M) / 5 + 1) pc with the apparent distance modulus
m - M = DM + A_V (column d_noext_pc); the dashed line is the line of no dust, where the two distances agree. The
window of (b) goes up to 9 kpc and leaves out 48 clusters above it. Every cluster lies above the line, and the gap
grows with the distance: the median ratio is 1.27 for the clusters nearer than 1 kpc and 2.05 between 2 and 3 kpc.
"""

import os

import numpy as np

from _a1_10 import DATA, rows
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OC = [r for r in rows(os.path.join(DATA, "open-clusters", "extract", "open-clusters.csv"))
      if r["dist_pc"] < 3000 and abs(r["b_deg"]) < 5]
D = np.array([r["dist_pc"] for r in OC]) / 1e3
AV = np.array([r["av_mag"] for r in OC])
DN = np.array([r["d_noext_pc"] for r in OC]) / 1e3
SLOPE = float(np.median(AV / D))
IN_B = DN < 9.0
NEAR, FAR = D < 1, (D >= 2) & (D < 3)
assert len(OC) == 990 and abs(SLOPE - 0.679) < 0.001 and AV.max() < 5 and int((~IN_B).sum()) == 48
assert np.all(DN >= D * 0.99)
assert abs(np.median(DN[NEAR] / D[NEAR]) - 1.27) < 0.005 and abs(np.median(DN[FAR] / D[FAR]) - 2.05) < 0.005

ALT = ("Two graphs of 990 open clusters near the plane of the Milky Way, with the distance on the horizontal axis "
       "from 0 to 3 kiloparsecs. Left: the extinction A V, from 0 to 5 magnitudes. The dots rise with the distance "
       "in a wide band, around a line of 0.68 magnitudes per kiloparsec. Right: the distance that each cluster would "
       "seem to have if the dust were left out, from 0 to 9 kiloparsecs. All the dots lie above a dashed line where "
       "the two distances agree, and they move away from it as the distance grows, to about twice the true "
       "distance at 2 to 3 kiloparsecs.")

BOX_A = (0.0, 0.0, 2.0, 2.0)
BOX_B = (3.4, 0.0, 5.4, 2.0)


@figure("a1-10-trumpler", size=(FULL, 2.45), aspect="auto", alt=ALT)
def trumpler(c):
    fa = ph.Frame(c, (0, 3), (0, 5), box=BOX_A)
    fa.axes("d", "A_V", r"\mathrm{kpc}", r"\mathrm{mag}", xticks=[0, 1, 2, 3], yticks=[0, 1, 2, 3, 4, 5],
            over=(0.15, 0.12))
    for x, y in zip(D, AV):
        c.point(fa(x, y), color="ink", r=0.75)
    fa.curve(lambda x: SLOPE * x, 0, 3, color="accent", width=style.CURVE)
    c.text(fa(3, SLOPE * 3) + (0.02, 0.0), "0.68 mag/kpc", pos="right", gap=2, color="accent", size="small")
    c.text((BOX_A[0] - 0.35, BOX_A[3] + 0.25), "(a)", pos="left")

    fb = ph.Frame(c, (0, 3), (0, 9), box=BOX_B)
    fb.axes("d", r"d_{\mathrm{no\,dust}}", r"\mathrm{kpc}", r"\mathrm{kpc}", xticks=[0, 1, 2, 3],
            yticks=[0, 3, 6, 9], over=(0.15, 0.12))
    for x, y in zip(D[IN_B], DN[IN_B]):
        c.point(fb(x, y), color="ink", r=0.75)
    fb.curve(lambda x: x, 0, 3, color="accent", width=style.CURVE, dash="dashed")
    c.text(fb(3, 3), "no dust", pos="right", gap=3, color="accent", size="small")
    c.text((BOX_B[0] - 0.35, BOX_B[3] + 0.25), "(b)", pos="left")
