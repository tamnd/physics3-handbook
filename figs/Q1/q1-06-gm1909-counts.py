"""Q1, Chapter 6, fig:rth-gm1909-counts. The counts per minute of alpha particles reflected by thick plates of eight
metals, from the table of Geiger and Marsden (1909), against the atomic weight. The curve is k A^(3/2), Rutherford's
law of 1911 for thick plates, with k the mean of the eight quotients count / A^(3/2)."""

import statistics

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

ALT = ("A plot of the counts per minute, from 0 to 80, against the atomic weight A, from 0 to 220. Eight dots, "
       "labelled Al, Fe, Cu, Ag, Sn, Pt, Au and Pb, rise from 3.4 at A equal to 27 to about 62 to 67 at A near 200. "
       "A curve that rises ever more steeply, labelled proportional to A to the power three halves, passes from the "
       "origin close to all the dots.")

# metal, atomic weight, counts per minute (Geiger and Marsden 1909, the table of their part I)
TABLE = [("Pb", 207, 62), ("Au", 197, 67), ("Pt", 195, 63), ("Sn", 119, 34), ("Ag", 108, 27), ("Cu", 64, 14.5),
         ("Fe", 56, 10.2), ("Al", 27, 3.4)]
Q = [n / a ** 1.5 * 1e4 for _, a, n in TABLE]
K = statistics.mean(Q) * 1e-4
assert [round(q) for q in Q] == [208, 242, 231, 262, 241, 283, 243, 242]
assert f"{statistics.mean(Q):.0f}" == "244" and f"{statistics.stdev(Q):.0f}" == "22" and f"{K:.4f}" == "0.0244"
POS = {"Pb": "right", "Au": "above", "Pt": "below", "Sn": "above left", "Ag": "below right", "Cu": "above left",
       "Fe": "below right", "Al": "above left"}


@figure("q1-06-gm1909-counts", size=(WIDE, 2.5), alt=ALT)
def gm1909_counts(c):
    g = ph.Frame(c, (0, 220), (0, 80), box=(0, 0, 5.0, 2.8))
    g.axes("A", r"\mathrm{counts\ per\ minute}", xticks=[0, 50, 100, 150, 200], yticks=[0, 20, 40, 60, 80])
    g.curve(lambda a: K * a ** 1.5, 0, 220, label=r"\propto A^{3/2}", at=0.75, pos="above left")
    for name, a, n in TABLE:
        g.point(a, n, r=2.0)
        c.text(g(a, n), name, pos=POS[name], gap=4)
