"""F7, Chapter 1, fig:rdp-readings, Section 3 (two readings). The mean error of the longitudes of the 15 stars near
the ecliptic, -1.164 degrees with a standard error of 0.044 degrees, beside the errors that the two readings
predict: (a) the catalogue of Hipparchus of 128 BCE moved by 2 degrees 40 minutes, -1.003 degrees; (b) an error that
came from Ptolemy's Sun or Moon, which on the evening of 23 February 139 were 0.72 and 1.02 degrees behind their
true places (Meeus 1998, chapters 25 and 47)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_01 import MEAN_ERR, MOON_ERR, PRED_A, SE_ERR, SUN_ERR  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

BARS = [(MEAN_ERR, "found, 15 stars", "accent"), (PRED_A, "reading a, Hipparchus + 2°40′", "ink"),
        (SUN_ERR, "reading b, Ptolemy's Sun", "ink"), (MOON_ERR, "reading b, Ptolemy's Moon", "ink")]
H = 0.5

ALT = ("A horizontal bar chart of the mean error of longitude in degrees, from minus 1.4 to 0. The top bar, "
       "labelled found, 15 stars, ends at minus 1.16 with a short error bar. The next bar, labelled reading a, "
       "Hipparchus plus 2 degrees 40 minutes, ends at minus 1.00. The next, labelled reading b, Ptolemy's Sun, ends "
       "at minus 0.72. The last, labelled reading b, Ptolemy's Moon, ends at minus 1.02.")


@figure("f7-01-readings", size=(4.3, 1.9), aspect="auto", alt=ALT)
def readings(c):
    ph.plot_frame(c, -1.4, 0.0, 0.0, 4.0, x=r"\Delta\lambda", y="", xunit=r"^\circ",
                  xticks=[-1.4, -1.2, -1.0, -0.8, -0.6, -0.4, -0.2, 0.0],
                  xticklabels=["−1.4", "−1.2", "−1.0", "−0.8", "−0.6", "−0.4", "−0.2", "0"], yticks=[], grid=False)
    for k, (v, words, col) in enumerate(BARS):
        y = 3.5 - k
        c.region([(v, y - H / 2), (0, y - H / 2), (0, y + H / 2), (v, y + H / 2)], color=col, edge=col, width=0.5)
        c.text((0.02, y), words, pos="right", gap=1.5)
    y = 3.5
    c.segment((MEAN_ERR - SE_ERR, y), (MEAN_ERR + SE_ERR, y), color="ink", width=0.8)
    for x in (MEAN_ERR - SE_ERR, MEAN_ERR + SE_ERR):
        c.segment((x, y - 0.15), (x, y + 0.15), color="ink", width=0.8)
