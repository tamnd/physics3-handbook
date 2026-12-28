"""Q2, Chapter 3, fig:tnl-opening. The half-life for alpha decay against the energy of the decay, for the nuclei with
even numbers of protons and of neutrons from polonium on, from the masses of AME2020 and the half-lives of NUBASE2020
(data/Q1). The half-life is divided by the share of alpha decay.
"""

import csv
import math
import os
import re

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(path):
    with open(os.path.join(HERE, "../../data/Q1", path), encoding="utf8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


MASS = {(int(r["Z"]), int(r["A"])): float(r["mass_excess_keV"]) for r in rows("ame2020/extract/ame2020.csv")}
PTS = {}
for r in rows("nubase2020/extract/nubase2020.csv"):
    z, a = int(r["Z"]), int(r["A"])
    share = re.search(r"(?:^|;)A=([0-9.]+)", r["decay_modes"])
    if z >= 84 and z % 2 == 0 and a % 2 == 0 and share and (z, a) in MASS and (z - 2, a - 4) in MASS:
        q = (MASS[z, a] - MASS[z - 2, a - 4] - MASS[2, 4]) / 1000
        PTS[z, a] = (q, float(r["half_life_s"]) / (float(share[1]) / 100))
TH, PO = PTS[90, 232], PTS[84, 212]
assert len(PTS) == 82
assert (f"{TH[0]:.2f}", f"{TH[1]:.2g}", f"{PO[0]:.2f}", f"{PO[1]:.2g}") == ("4.08", "4.4e+17", "8.95", "2.9e-07")
assert f"{PO[0] / TH[0]:.1f} {math.log10(TH[1] / PO[1]):.1f}" == "2.2 24.2"
ALT = ("A graph with the energy of the decay from 4 to 12 megaelectronvolts and the half-life on a logarithmic "
       "scale from ten to the minus 8 to ten to the 20 seconds. The dots fall from the upper left to the lower "
       "right, in a band that bends. Thorium 232 lies at the top left, at 4.1 and 4 times ten to the 17. Polonium "
       "212 lies far below, at 9.0 and 3 times ten to the minus 7.")


@figure("q2-03-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    g = ph.Frame(c, (4, 12), (-10, 20), box=(0, 0, 9.4, 5.2))
    ticks = [-6, 0, 6, 12, 18]
    g.axes("Q", r"t_{1/2}", "MeV", "s", xticks=[4, 5, 6, 7, 8, 9, 10, 11, 12], yticks=ticks,
           yticklabels=[f"10^{{{t}}}" if t else "1" for t in ticks], over=(0.2, 0.8))
    for key, (q, t) in PTS.items():
        if key not in ((90, 232), (84, 212)):
            c.point(g(q, math.log10(t)), color="muted", r=1.8)
    for (q, t), name in ((TH, r"^{232}\mathrm{Th}"), (PO, r"^{212}\mathrm{Po}")):
        c.point(g(q, math.log10(t)), color="accent", r=2.8)
        c.label(g(q, math.log10(t)), name, pos="above right" if t > 1 else "below left", gap=6)
