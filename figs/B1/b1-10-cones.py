"""B1, Chapter 10, fig:col-cones, Section 1 (three kinds of cone). The CIE 2006 LMS cone fundamentals for 2 degrees
from data/B1/cone-fundamentals through _b1_10, each scaled to a peak of 1, from 390 to 750 nm. L (accent), M (ink),
S (ink, dashed); S is 0 where the data set gives none (above 615 nm). Peaks at 570, 545 and 445 nm."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import CONES

ALT = ("A graph of relative sensitivity, from 0 to 1, against the wavelength from 380 to 750 nanometres. Three "
       "hump-shaped curves. The dashed curve labelled S peaks at 1 near 445 and falls to almost zero by 550. The "
       "curve labelled M peaks near 545, and the curve labelled L peaks near 570. The M and L curves are broad and "
       "overlap over most of the range; L stays higher toward the red end, and at 700 nanometres L is still a little "
       "above zero while M is near zero.")

LAMS = [k for k in sorted(CONES) if k <= 750]


@figure("b1-10-cones", size=(4.6, 2.7), aspect="auto", alt=ALT)
def cones(c):
    ph.plot_frame(c, 380, 760, 0, 1.15, x=r"\lambda", xunit="nm", y=r"\text{sensitivity}",
                  xticks=[400, 450, 500, 550, 600, 650, 700, 750], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"],
                  grid=True)
    c.curve([(k, CONES[k][2]) for k in LAMS if k <= 615], color="ink", width=1.0, dash="dashed")
    c.curve([(k, CONES[k][1]) for k in LAMS], color="ink", width=1.0)
    c.curve([(k, CONES[k][0]) for k in LAMS], color="accent", width=1.3)
    c.label((445, 1.0), "S", pos="above")
    c.label((540, 1.0), "M", pos="above left")
    c.label((578, 1.0), "L", pos="above right")
