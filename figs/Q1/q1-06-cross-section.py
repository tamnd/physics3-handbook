"""Q1, Chapter 6, fig:rth-cross-section. The Rutherford formula eq:rth-rutherford for alpha particles of 7.7 MeV on
gold, (d/4)^2 / sin^4(theta/2) with d = 29.55 fm, on a logarithmic scale from 0.1 to 1e5 b/sr. The curve leaves the
top of the plot near 5.5 degrees. The moving figure rutherford-beam builds a histogram of the angles of a random beam
against this curve."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06 import closest  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the differential cross section in barns per steradian on a logarithmic scale, from 0.1 to 100 000, "
       "against the angle theta from 0 to 180 degrees. A curve falls steeply from the top of the plot near 5.5 "
       "degrees, through about 9500 at 10 degrees, 120 at 30 degrees and 2.2 at 90 degrees, and flattens to about "
       "0.55 at 180 degrees. Dots on the curve mark 10, 30 and 90 degrees.")

A0 = (closest(7.7) / 4) ** 2 / 100          # b, (d/4)^2


def dsdo(t: float) -> float:
    return A0 / math.sin(math.radians(t) / 2) ** 4


T0 = 2 * math.degrees(math.asin((A0 / 1e5) ** 0.25))
assert f"{A0:.4f}" == "0.5457" and f"{T0:.1f}" == "5.5"
assert [f"{dsdo(t):.4g}" for t in (10, 30, 90, 180)] == ["9457", "121.6", "2.183", "0.5457"]


@figure("q1-06-cross-section", size=(FULL, 2.6), alt=ALT)
def cross_section(c):
    g = ph.Frame(c, (0, 180), (-1, 5), box=(0, 0, 6.4, 3.0))
    g.axes(r"\theta\;(^\circ)", r"\mathrm{d}\sigma/\mathrm{d}\Omega", "", r"b/sr",
           xticks=[0, 30, 60, 90, 120, 150, 180], yticks=range(-1, 6),
           yticklabels=["0.1", "1", "10", "100", "10^{3}", "10^{4}", "10^{5}"])
    g.curve(lambda t: math.log10(dsdo(t)), T0, 180, n=400)
    for t in (10, 30, 90):
        g.point(t, math.log10(dsdo(t)), r=1.8)
