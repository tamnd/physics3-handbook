"""A1, Chapter 6, fig:dst-gaia-precision. The median uncertainty of the parallaxes of Gaia DR3 against the magnitude
G, on a log axis, with the model in which only the photons of the star count, and the median of Hipparcos.

The dots are the medians of parallax_error in bins of G 0.5 mag wide, from data/A1/gaia-dr3-hyades
(parallax-error-by-g.csv, counts over a random subset of DR3), drawn at the middle of each bin. The dashed line is the
model sigma proportional to 10^(0.2 G): the number of photons falls by 100 for 5 magnitudes, and the uncertainty grows
as one over the square root of the number; it goes through the bin of G = 15.0 to 15.5. The dotted line is the median
uncertainty of the Hipparcos Catalogue, about 1 mas (ESA 1997, the median of e_Plx). The program checks the numbers of
the text.
"""

import math

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

B = k.sigma_by_g()
G = [r["G_lo"] + 0.25 for r in B]
S = [r["median_parallax_error_mas"] for r in B]
BY = {r["G_lo"]: r["median_parallax_error_mas"] for r in B}
assert len(B) == 32 and BY[12.0] == 0.0145 and BY[15.0] == 0.0309 and BY[18.0] == 0.151 and BY[20.0] == 0.6811
assert round(BY[20.0] / BY[15.0]) == 22
HIP = 1.0

ALT = ("A graph of the median uncertainty of the parallax in Gaia DR3, in milliarcseconds on a log axis from 0.01 to "
       "3, against the magnitude G from 5 to 21. The dots fall from 0.07 mas at G = 5 to about 0.025 mas at G = 6.5 to "
       "8, stay near 0.02 mas up to G = 14, with a dip to 0.015 mas near G = 12 and 13, then rise ever faster: 0.03 mas at G = 15, 0.15 mas at G = 18, 0.7 mas at G = 20 and "
       "1.2 mas at G = 20.5. A dashed line for the photons of the star only rises more slowly, by a factor of 10 over "
       "5 magnitudes from the dot at G = 15. A dotted line at 1 mas marks the median of Hipparcos.")


@figure("a1-06-gaia-precision", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def gaia_precision(c):
    x0, x1, y0, y1 = 4.5, 21.5, -2.1, 0.6
    ph.plot_frame(c, x0, x1, y0, y1, x="G", y=r"\sigma_\varpi", yunit="mas", xticks=[5, 7, 9, 11, 13, 15, 17, 19, 21],
                  yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"])
    g15 = 15.25
    model = [(g, math.log10(BY[15.0]) + 0.2 * (g - g15)) for g in (13.0, 21.0)]
    c.path(model, color="muted", width=0.9, dash="dashed")
    c.path([(x0, math.log10(HIP)), (x1, math.log10(HIP))], color="muted", width=0.7, dash="dotted")
    c.text((6.0, math.log10(HIP)), "Hipparcos, median", pos="above right", gap=2, color="mutedtext")
    g = 18.2
    c.text((g, math.log10(BY[15.0]) + 0.2 * (g - g15)), "photons of the star only", pos="below right", gap=9,
           color="mutedtext")
    for g, s in zip(G, S):
        c.point((g, math.log10(s)), color="accent", r=1.8)
