"""Q1, Chapter 6, fig:rth-nuclide-chart. The chart of the nuclides: N against Z for the 2550 nuclides whose masses
AME2020 gives from measurements (data/Q1/ame2020), with the line N = Z."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_06b import rows  # noqa: E402

from phb.figlib import FULL, figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A chart of the neutron number N, from 0 to 160, against the proton number Z, from 0 to 110. About 2500 small "
       "dots form a band that starts at the origin, follows a dashed line labelled N = Z up to about Z equal to 20, "
       "and then bends above it. At Z equal to 82 the band spans N from 96 to 133, and it ends near Z equal to 110 "
       "and N equal to 160. Larger dots labelled helium 4, iron 56, lead 208 and uranium 238 lie in the band.")

ROWS = rows("ame2020", "ame2020")
ZN = [(int(r["Z"]), int(r["N"])) for r in ROWS]
# Each named nuclide: its label, the free point where the label stands, and the side of that point.
NAMED = {(2, 2): (r"^{4}\mathrm{He}", (5, 26), "above"), (26, 30): (r"^{56}\mathrm{Fe}", (14, 48), "above left"),
         (82, 126): (r"^{208}\mathrm{Pb}", (66, 136), "above left"),
         (92, 146): (r"^{238}\mathrm{U}", (102, 128), "below right")}
assert len(ZN) == 2550 and max(z for z, _ in ZN) == 110 and max(n for _, n in ZN) == 160
assert all(k in ZN for k in NAMED) and f"{126 / 82:.2f}" == "1.54"
PB = [n for z, n in ZN if z == 82]
assert (min(PB), max(PB)) == (96, 133)


@figure("q1-06-nuclide-chart", size=(FULL, 3.2), alt=ALT)
def nuclide_chart(c):
    g = ph.Frame(c, (0, 110), (0, 160), box=(0, 0, 4.4, 6.4 * 0.55))
    g.axes("Z", "N", xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 40, 80, 120, 160])
    for z, n in ZN:
        g.point(z, n, r=0.6, color="muted")
    g.curve(lambda z: z, 0, 105, color="ink", dash="dashed", width=0.6, label="N = Z", at=0.95, pos="below right")
    for (z, n), (name, at, pos) in NAMED.items():
        g.point(z, n, r=1.8)
        c.segment(g(z, n), g(*at), color="ink", width=0.4)
        c.label(g(*at), name, pos=pos, gap=1.5)
