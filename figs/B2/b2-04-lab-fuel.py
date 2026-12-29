"""B2, Chapter 4, fig:pwp-lab-fuel, Section 6. The heat of the fuel of each hour against the gross load, for the two
units of fig:pwp-lab-load (data/B2/campd-arizona, refs/epa2026campd), with the lines H = H0 + b P of
tbl:pwp-lab-fits, solid over the loads of the data and dashed down to zero load, where they give H0. The open dots
are the five hours of CC5B under 150 MW, left out of its line."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04lab import CC, COAL  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Two scatter plots of the heat of the fuel of each hour, in gigajoules, against the gross load in megawatts, "
       "both from zero. Left, the coal unit: dots from about 150 to 420 megawatts and 1500 to 4000 gigajoules, close "
       "to a straight line; dashed, the line runs down to 212 gigajoules at zero load, marked H0. Right, the combined "
       "cycle: dots from about 160 to 265 megawatts and 1300 to 2050 gigajoules, on a straight line that meets zero "
       "load at 165 gigajoules; five open dots at low load lie above the line.")


@figure("b2-04-lab-fuel", size=(5.3, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def lab_fuel(a, b):
    for c, u, x1, y1, xt, yt, color, name in (
            (a, COAL, 450, 4000, [0, 100, 200, 300, 400], [0, 1000, 2000, 3000, 4000], "series1", "coal unit"),
            (b, CC, 280, 2200, [0, 100, 200], [0, 500, 1000, 1500, 2000], "series2", "combined cycle")):
        ph.plot_frame(c, 0, x1, 0, y1, x="P", xunit="MW", y="H", yunit="GJ", xticks=xt, yticks=yt, grid=False)
        for p, h, k in zip(u["P"], u["H"], u["keep"]):
            c.point((p, h), r=0.9, color=color, hollow=not k)
        lo, hi = (150, 410) if u is COAL else (150, 262)
        c.curve([(0, u["H0"]), (lo, u["H0"] + u["b"] * lo)], color="ink", width=style.CURVE, dash="dashed")
        c.curve([(lo, u["H0"] + u["b"] * lo), (hi, u["H0"] + u["b"] * hi)], color="ink", width=style.CURVE)
        c.point((0, u["H0"]), r=1.6)
        c.label((0, u["H0"]), "H_0", pos="below right")
        c.text((x1 * 0.62, y1 * 0.2), name, pos="center")
