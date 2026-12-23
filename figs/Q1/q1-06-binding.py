"""Q1, Chapter 6, fig:rth-binding. The binding energy per nucleon B/A of the 2548 nuclides with A >= 2 whose masses
AME2020 gives from measurements (data/Q1/ame2020), against A."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import rows  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the binding energy per nucleon in MeV, from 0 to 9, against the mass number A, from 0 to 270. "
       "About 2500 small dots form a curve that rises steeply from about 1 at A equal to 2, with a high point "
       "labelled helium 4 near 7.1 at A equal to 4. The curve reaches its top near 8.8 at A between 56 and 62, where "
       "iron 56 and nickel 62 are labelled, and falls slowly to about 7.6 at A equal to 238, where uranium 238 is "
       "labelled. Below the top of the curve the light nuclei spread down by several MeV, and those above A equal to "
       "60 by less than 1 MeV.")

ROWS = [r for r in rows("ame2020", "ame2020") if int(r["A"]) >= 2]
PTS = [(int(r["A"]), int(r["Z"]), float(r["BA_keV"]) / 1000) for r in ROWS]
BA = {(a, z): b for a, z, b in PTS}
NAMED = {(4, 2): (r"^{4}\mathrm{He}", "above"), (56, 26): (r"^{56}\mathrm{Fe}", "above left"),
         (62, 28): (r"^{62}\mathrm{Ni}", "above right"), (238, 92): (r"^{238}\mathrm{U}", "above")}
assert len(PTS) == 2548 and max(PTS, key=lambda p: p[2])[:2] == (62, 28)
assert [f"{BA[k]:.4f}" for k in NAMED] == ["7.0739", "8.7904", "8.7946", "7.5701"]
assert f"{BA[(2, 1)]:.3f}" == "1.112"


@figure("q1-06-binding", size=(FULL, 2.7), alt=ALT)
def binding(c):
    g = ph.Frame(c, (0, 270), (0, 9), box=(0, 0, 6.0, 3.0))
    g.axes("A", "B/A", "", r"\mathrm{MeV}", xticks=[0, 50, 100, 150, 200, 250], yticks=[0, 2, 4, 6, 8])
    for a, _, b in PTS:
        g.point(a, b, r=0.6, color="muted")
    for (a, z), (name, pos) in NAMED.items():
        g.point(a, BA[(a, z)], r=1.8)
        at = g(a, BA[(a, z)])
        if a == 4:              # helium 4 stands among other dots: its label sits in free space above them
            c.segment(at, g(14, 8.5), color="ink", width=0.4)
            at = g(14, 8.5)
        c.label(at, name, pos=pos, gap=1.5 if a == 4 else 4)
