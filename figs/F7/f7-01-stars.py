"""F7, Chapter 1, fig:rdp-stars, Section 3 (two readings). The error of each longitude of Ptolemy's catalogue at
its epoch, A.D. 137.5: Ptolemy's longitude minus the true longitude of the mean equinox of the epoch, from
data/F7/almagest-stars (Peters and Knobel 1915, Catalogue I; the Bright Star Catalogue; the precession of Capitaine
and others 2003). Filled dots: the 15 stars within 15 degrees of the ecliptic of Section 3. Hollow dots: the six
others. Lines: the mean of the 15, -1.164 degrees; the error that the catalogue of Hipparchus moved by 2 degrees 40
minutes predicts, -1.003; the error of Ptolemy's Sun on 23 February 139, -0.72; and zero."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_01 import HIGH, LOW, MEAN_ERR, PRED_A, SUN_ERR, err, star  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

LON = {n: float(star(n)["lon_ptolemy"]) for n in LOW + HIGH}
assert -1.6 < min(err(n) for n in LOW) and max(err(n) for n in LOW) < -0.9
assert -2.0 < min(err(n) for n in HIGH) and max(err(n) for n in HIGH) < -0.6
assert min(HIGH, key=err) == "Vega" and max(HIGH, key=err) == "Deneb"

ALT = ("A graph of the error of longitude in degrees, from minus 2.2 to 0, against Ptolemy's longitude from 0 to 360 "
       "degrees. Fifteen filled dots lie between minus 0.9 and minus 1.6. Six hollow dots for stars more than 15 "
       "degrees from the ecliptic lie between minus 0.6 and minus 2.0, with Vega lowest and Deneb highest. A solid "
       "horizontal line at minus 1.16 is labelled mean of 15. A dashed line at minus 1.00 is labelled Hipparchus "
       "plus 2 degrees 40 minutes. A dotted line at minus 0.72 is labelled Ptolemy's Sun. A line at 0 is labelled "
       "true at AD 137.5.")
LINES = [(0.0, "muted", "solid", "true at AD 137.5"), (SUN_ERR, "ink", "dotted", "Ptolemy's Sun"),
         (PRED_A, "ink", "dashed", "Hipparchus + 2°40′"), (MEAN_ERR, "accent", "solid", "mean of 15")]


@figure("f7-01-stars", size=(5.3, 2.7), aspect="auto", alt=ALT)
def stars(c):
    ph.plot_frame(c, 0, 360, -2.2, 0.2, x=r"\lambda_\mathrm{P}", y=r"\Delta\lambda", xunit=r"^\circ",
                  yunit=r"^\circ", xticks=[0, 90, 180, 270, 360], xticklabels=["0", "90", "180", "270", "360"],
                  yticks=[-2.0, -1.5, -1.0, -0.5, 0.0], yticklabels=["−2.0", "−1.5", "−1.0", "−0.5", "0"],
                  grid=False)
    for y, col, dash, words in LINES:
        c.segment((0, y), (360, y), color=col, dash=dash, width=1.0 if col == "accent" else 0.6)
        c.text((362, y), words, pos="right", gap=1.5, color=col)
    for n in LOW:
        c.point((LON[n], err(n)), color="ink", r=2.0)
    for n in HIGH:
        c.point((LON[n], err(n)), hollow=True, r=2.0)
    c.text((LON["Vega"], err("Vega")), "Vega", pos="right", gap=3)
    c.text((LON["Deneb"], err("Deneb")), "Deneb", pos="above", gap=3)
    c.text((LON["Regulus"], err("Regulus")), "Regulus", pos="below", gap=3)
