"""B2, Chapter 2, fig:ebl-planets, Section 4 (planets). The emission temperature T_e = [S (1 - alpha)/(4 sigma)]^(1/4)
and the mean temperature of the surface of the four inner planets, as pairs of bars. The flux S, the Bond albedo and
the surface temperature come from the NASA fact sheets (refs/williams2024mercury, williams2024venus, williams2024earth,
williams2025mars); for the Earth the albedo is the CERES value 0.291 (refs/loeb2018). The gaps, surface less T_e, are
0.5 K for Mercury, 510 K for Venus, 33 K for the Earth and 4 K for Mars, the numbers of tbl:ebl-planets."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import t_emission  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

# name, flux (W/m^2), albedo, mean surface temperature (K)
PLANETS = [("Mercury", 9082.7, 0.068, 440.0), ("Venus", 2601.3, 0.77, 737.0), ("Earth", 1361.0, 0.291, 288.0),
           ("Mars", 586.2, 0.250, 214.0)]
TE = {n: t_emission(s, a) for n, s, a, _ in PLANETS}
GAP = {n: t - TE[n] for n, _, _, t in PLANETS}
assert [round(TE[n], 1) for n, _, _, _ in PLANETS] == [439.5, 226.6, 255.4, 209.8]
assert [round(GAP[n], 1) for n, _, _, _ in PLANETS] == [0.5, 510.4, 32.6, 4.2]
GAPTEXT = {"Mercury": "0.5 K", "Venus": "510 K", "Earth": "33 K", "Mars": "4 K"}

ALT = ("A bar chart of temperature in kelvin, from 0 to 800, with a pair of bars for each of Mercury, Venus, "
       "Earth and Mars. The left bar of each pair is the emission temperature and the right bar the mean "
       "temperature of the surface. Mercury has 440 and 440, with 0.5 K above the pair. Venus has 227 and 737, "
       "with 510 K above. Earth has 255 and 288, with 33 K above. Mars has 210 and 214, with 4 K above.")


@figure("b2-02-planets", size=(4.6, 2.6), aspect="auto", alt=ALT)
def planets(c):
    ph.plot_frame(c, 0, 4.1, 0, 850, x="", y="T", xunit="", yunit="K", xticks=[], yticks=[0, 200, 400, 600, 800],
                  grid=False)
    for i, (name, _, _, ts) in enumerate(PLANETS):
        x = 0.6 + i
        for dx, v, col in ((-0.17, TE[name], "series1"), (0.17, ts, "series2")):
            c.region([(x + dx - 0.15, 0), (x + dx + 0.15, 0), (x + dx + 0.15, v), (x + dx - 0.15, v)], color=col,
                     k=0.45, edge=col, width=0.3)
        c.text((x, 0), name, pos="below")
        c.text((x, max(TE[name], ts) + 15), GAPTEXT[name], pos="above")
    c.region([(2.6, 760), (2.7, 760), (2.7, 800), (2.6, 800)], color="series1", k=0.45, edge="series1", width=0.3)
    c.label((2.75, 780), "T_\\mathrm{e}", pos="right")
    c.region([(2.6, 680), (2.7, 680), (2.7, 720), (2.6, 720)], color="series2", k=0.45, edge="series2", width=0.3)
    c.text((2.75, 700), "surface", pos="right")
