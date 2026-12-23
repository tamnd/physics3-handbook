"""Q1, Chapter 6, fig:rth-gm1913-tests. The three other tests of Geiger and Marsden (1913): (a) Table III, the count
against the thickness of the gold foil, with the least-squares line through the origin; (b) Table VI, the count
against the atomic weight on logarithmic axes, with a line of slope 3/2 through the mean of the six metals; (c) Table
VII, the count against 1/v^4 on logarithmic axes, with a line of slope 1 through the mean of N v^4."""

import math
import statistics
import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import fit_line, fit_origin, rows  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Three panels. Panel a: counts per minute, from 0 to 160, against the thickness of the gold foil in "
       "centimetres of air, from 0 to 1. Five dots lie close to a straight line from the origin. Panel b: on "
       "logarithmic axes, counts from 30 to 4000 against the atomic weight from 10 to 300. Seven dots labelled C, Al, "
       "Cu, Ag, Sn, Pt and Au rise close to a dashed line of slope three halves. Panel c: on logarithmic axes, counts "
       "from 20 to 400 against one over the speed to the fourth, relative, from 1 to 10. Seven dots rise close to a "
       "dashed line of slope one.")

T3 = rows("geiger-marsden1913", "table3-gold-thickness")
TX = [float(r["T_cm_air"]) for r in T3]
TN = [float(r["N_per_min"]) for r in T3]
K3 = fit_origin(TX, TN)

ATW = {"Au": 197, "Pt": 195, "Sn": 119, "Ag": 107.9, "Cu": 63.6, "Al": 27.1, "C": 12}
T6 = rows("geiger-marsden1913", "table6-weight-emanation")
WA = [(r["symbol"], ATW[r["symbol"]], float(r["N"])) for r in T6]
C6 = statistics.mean(math.log10(n) - 1.5 * math.log10(a) for s, a, n in WA if s != "C")
P6 = fit_line([math.log(a) for _, a, _ in WA], [math.log(n) for _, _, n in WA])[1]

T7 = rows("geiger-marsden1913", "table7-velocity")
VX = [float(r["inv_v4_rel"]) for r in T7]
VN = [float(r["N_per_min"]) for r in T7]
NV4 = statistics.mean(n / x for x, n in zip(VX, VN, strict=True))
P7 = fit_line([math.log(x) for x in VX], [math.log(n) for n in VN])[1]

assert f"{K3:.2f}" == "158.26" and f"{P6:.3f}" == "1.386" and f"{P7:.3f}" == "1.062" and f"{NV4:.2f}" == "24.79"
POS = {"Au": "below right", "Pt": "above left", "Sn": "above left", "Ag": "below right", "Cu": "below right",
       "Al": "above left", "C": "below right"}


@figure("q1-06-gm1913-tests", size=(FULL, 2.2), alt=ALT)
def gm1913_tests(c):
    g = ph.Frame(c, (0, 1), (0, 160), box=(0, 0, 1.45, 2.4))
    g.axes("", "N", xticks=[0, 0.5, 1], yticks=[0, 40, 80, 120, 160], xticklabels=["0", "0.5", "1"])
    c.label(g(0.5, 0) + (0, -0.3), r"t\;(\mathrm{cm\ air})", pos="below", gap=0)
    g.curve(lambda x: K3 * x, 0, 1, color="muted")
    for x, n in zip(TX, TN, strict=True):
        g.point(x, n, r=1.8)
    c.text(g(0, 160) + (0.1, -0.05), "(a)", pos="below right")
    h = ph.Frame(c, (1, math.log10(300)), (math.log10(30), math.log10(4000)), box=(3.1, 0, 5.0, 2.4))
    h.axes("A", "N", xticks=[1, math.log10(30), 2], yticks=[2, 3],
           xticklabels=["10", "30", "100"], yticklabels=["100", "1000"])
    h.curve(lambda x: C6 + 1.5 * x, 1, math.log10(300), color="muted", dash="dashed")
    for s, a, n in WA:
        h.point(math.log10(a), math.log10(n), r=1.8)
        c.text(h(math.log10(a), math.log10(n)), s, pos=POS[s], gap=3)
    c.text(h(1, math.log10(4000)) + (0.1, -0.05), "(b)", pos="below right")
    k = ph.Frame(c, (0, 1), (math.log10(20), math.log10(400)), box=(6.3, 0, 8.2, 2.4))
    k.axes(r"1/v^4", "N", xticks=[0, math.log10(2), math.log10(5), 1], yticks=[math.log10(50), 2, math.log10(200)],
           xticklabels=["1", "2", "5", "10"], yticklabels=["50", "100", "200"])
    k.curve(lambda x: math.log10(NV4) + x, 0, 1, color="muted", dash="dashed")
    for x, n in zip(VX, VN, strict=True):
        k.point(math.log10(x), math.log10(n), r=1.8)
    c.text(k(0, math.log10(400)) + (0.1, -0.05), "(c)", pos="below right")
