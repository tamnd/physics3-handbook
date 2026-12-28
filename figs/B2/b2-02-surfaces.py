"""B2, Chapter 2, fig:ebl-surfaces, Section 2 (albedo). The albedo of the surface in nine regions: the sunlight going
up from the surface over the sunlight coming down, both averaged over a box and over 2001 to 2022, from the CERES EBAF
Edition 4.2 surface fluxes (data/B2/ceres-ebaf, refs/kato2018) through surface_albedo() of _b2_02.py. The boxes are in
data/B2/ceres-ebaf/fetch.py. Ice in light grey, land in dark grey, ocean in blue."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import surface_albedo  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

# region of the data, its label, its kind
BARS = [("Greenland ice sheet", "Greenland ice sheet", "ice"), ("Antarctic plateau", "Antarctic plateau", "ice"),
        ("Arctic Ocean", "Arctic sea ice", "ice"), ("Sahara", "Sahara", "land"),
        ("Sahel", "Sahel", "land"), ("Australian desert", "Australian desert", "land"),
        ("Amazon forest", "Amazon forest", "land"), ("North Vietnam", "North Vietnam", "land"),
        ("Tropical Pacific", "tropical Pacific", "ocean")]
FILL = {"ice": ("ink", 0.85), "land": ("ink", 0.45), "ocean": ("series1", 0.6)}
A = {name: surface_albedo(name) for name, _, _ in BARS}
assert [round(A[n], 2) for n, _, _ in BARS] == [0.81, 0.78, 0.68, 0.36, 0.24, 0.19, 0.13, 0.12, 0.05]
assert round(surface_albedo("Southeast Pacific"), 2) == 0.06

ALT = ("A bar chart of the albedo of the surface, with an axis from 0 to 1, for nine regions from the top: "
       "Greenland ice sheet 0.81, Antarctic plateau 0.78, Arctic sea ice 0.68, Sahara 0.36, Sahel 0.24, "
       "Australian desert 0.19, Amazon forest 0.13, North Vietnam 0.12 and tropical Pacific 0.05. The three "
       "bars of ice are light grey, the five bars of land dark grey and the bar of ocean blue.")


@figure("b2-02-surfaces", size=(4.6, 2.9), aspect="auto", alt=ALT)
def surfaces(c):
    n = len(BARS)
    ph.plot_frame(c, 0, 1, 0, n + 0.2, x="\\alpha", y="", xunit="", yunit="",
                  xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1"],
                  yticks=[], grid=False)
    for i, (name, label, kind) in enumerate(BARS):
        y, a = n - 0.4 - i, A[name]
        col, k = FILL[kind]
        c.region([(0, y - 0.32), (a, y - 0.32), (a, y + 0.32), (0, y + 0.32)], color=col, k=k, edge=col, width=0.3)
        c.text((-0.02, y), label, pos="left")
        c.text((a + 0.015, y), f"{a:.2f}", pos="right")
