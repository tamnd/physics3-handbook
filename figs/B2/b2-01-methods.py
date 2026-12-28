"""B2, Chapter 1, fig:enu-methods, Section 3 (primary, final, useful). The primary energy that 1 TW h of electricity
counts for, by the substitution method (the Statistical Review of 2025, with the factor 0.410 of 2024) and by the
method of physical energy content (the Review of 2026), for a wind farm, a coal power station of 38 percent and a
nuclear power station. Wind: 1/0.410 = 2.44 and 1.00. Coal: its fuel in both methods, 1/0.38 = 2.63. Nuclear: 2.44
and the heat of the reactor, 8531/2777 = 3.07 for the world in 2024, from data/B2/owid-energy."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_01 import SUB, num, row  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

VN = SUB["Vietnam"]
ETA_S = num(VN["hydro_elec_twh"]) / num(VN["hydro_energy_twh"])
W24 = row("World", 2024)
NUC = num(W24["nuclear_energy_twh"]) / num(W24["nuclear_elec_twh"])
assert abs(ETA_S - 0.410) < 0.0005 and abs(NUC - 3.07) < 0.005
BARS = [("wind", 1 / ETA_S, 1.0), ("coal, 38\\,\\%", 1 / 0.38, 1 / 0.38), ("nuclear", 1 / ETA_S, NUC)]
assert [f"{a:.2f} {b:.2f}" for _, a, b in BARS] == ["2.44 1.00", "2.63 2.63", "2.44 3.07"]

ALT = ("A bar chart of the primary energy in terawatt-hours counted for 1 TW h of electricity, with ticks "
       "from 0 to 3 and two bars for each of three sources and a legend above them. The left bar of each "
       "pair is the substitution method, the right bar the physical energy content. Wind: 2.44 and 1.00. "
       "Coal at 38 percent: 2.63 and 2.63. Nuclear: 2.44 and 3.07. A dashed level line at 1 marks the "
       "electricity itself.")


@figure("b2-01-methods", size=(4.4, 2.5), aspect="auto", alt=ALT)
def methods(c):
    ph.plot_frame(c, 0, 3.3, 0, 4.2, x="", y="E_\\mathrm{p}", xunit="", yunit="TW\\,h", xticks=[],
                  yticks=[0, 1, 2, 3], grid=False)
    for k, (name, sub, phys) in enumerate(BARS):
        x = 0.6 + k * 1.05
        for dx, v, col, kk in ((-0.17, sub, "series2", 0.45), (0.17, phys, "series1", 0.45)):
            c.region([(x + dx - 0.15, 0), (x + dx + 0.15, 0), (x + dx + 0.15, v), (x + dx - 0.15, v)], color=col,
                     k=kk, edge=col, width=0.4)
            c.text((x + dx, v), f"{v:.2f}", pos="above")
        c.text((x, 0), name, pos="below")
    c.segment((0, 1), (3.3, 1), color="ink", dash="dashed", width=0.5)
    c.region([(0.15, 3.85), (0.35, 3.85), (0.35, 4.0), (0.15, 4.0)], color="series2", k=0.45, edge="series2",
             width=0.4)
    c.text((0.4, 3.92), "substitution", pos="right")
    c.region([(1.4, 3.85), (1.6, 3.85), (1.6, 4.0), (1.4, 4.0)], color="series1", k=0.45, edge="series1", width=0.4)
    c.text((1.65, 3.92), "physical energy content", pos="right")
