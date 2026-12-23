"""Q1, Chapter 6, fig:rth-gm1913-angle. The counts of Geiger and Marsden (1913), Table II, first series, for gold and
silver: (a) against 1/sin^4(theta/2) on logarithmic axes, with lines of slope 1 through the mean of N sin^4(theta/2)
from 45 to 150 degrees; (b) N sin^4(theta/2) over that mean, against the angle."""

import math
import statistics
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import inv_sin4, rows  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two panels. Panel a: a plot on logarithmic axes of the counts per minute, from 10 to 1 000 000, against one "
       "over the sine to the fourth of half the angle, from 1 to 10 000. Eleven dots for gold and eleven open circles "
       "for silver lie close to two parallel straight lines of slope one. The gold dots go from about 33 at the left "
       "to 132 000 at the right, and the silver circles lie a little lower. Panel b: the product of the count and the "
       "sine to the fourth of half the angle, divided by its mean from 45 to 150 degrees, against the angle from 0 to "
       "150 degrees. A dashed horizontal line is at 1. The points lie near 1 from 45 to 150 degrees and rise to about "
       "1.3 for gold and 1.5 for silver at 15 and 22.5 degrees.")

T = [r for r in rows("geiger-marsden1913", "table2-angle") if r["series"] == "1"]
PHI = [float(r["phi_deg"]) for r in T]
N = {m: [float(r[m + "_N"]) for r in T] for m in ("Au", "Ag")}
MEAN = {m: statistics.mean(n / inv_sin4(p) for p, n in zip(PHI, N[m], strict=True) if p >= 45) for m in N}
REL = {m: [n / inv_sin4(p) / MEAN[m] for p, n in zip(PHI, N[m], strict=True)] for m in N}
assert len(PHI) == 11 and min(N["Au"]) == 33.1 and max(N["Au"]) == 132000
assert [f"{x:.2f}" for x in REL["Au"][-2:]] == ["1.34", "1.30"]
assert [f"{x:.2f}" for x in REL["Ag"][-2:]] == ["1.51", "1.57"]


@figure("q1-06-gm1913-angle", size=(FULL, 2.6), alt=ALT)
def gm1913_angle(c):
    g = ph.Frame(c, (0, 4), (1, 6), box=(0, 0, 2.7, 2.8))
    g.axes(r"1/\sin^4(\theta/2)", "N", "", r"\mathrm{min^{-1}}", xticks=range(5), yticks=range(1, 7),
           xticklabels=["1", "10", "100", "10^{3}", "10^{4}"],
           yticklabels=["10", "100", "10^{3}", "10^{4}", "10^{5}", "10^{6}"])
    for m, hollow in (("Au", False), ("Ag", True)):
        g.curve(lambda x, m=m: x + math.log10(MEAN[m]), 0, 4, color="muted", label=r"\mathrm{" + m + "}",
                at=0.92, pos="above left" if m == "Au" else "below right")
        for p, n in zip(PHI, N[m], strict=True):
            g.point(math.log10(inv_sin4(p)), math.log10(n), r=1.8, hollow=hollow)
    c.text(g(0, 6) + (0.1, -0.05), "(a)", pos="below right")
    h = ph.Frame(c, (0, 150), (0.8, 1.7), box=(4.7, 0, 7.5, 2.8))
    h.axes(r"\theta\;(^\circ)", r"N\sin^4(\theta/2)/\mathrm{mean}", xticks=[0, 30, 60, 90, 120, 150],
           yticks=[0.8, 1.0, 1.2, 1.4, 1.6])
    c.segment(h(0, 1), h(150, 1), color="muted", dash="dashed")
    for m, hollow in (("Au", False), ("Ag", True)):
        for p, q in zip(PHI, REL[m], strict=True):
            h.point(p, q, r=1.8, hollow=hollow)
    c.text(h(150, 1.7) + (-0.1, -0.05), "(b)", pos="below left")
