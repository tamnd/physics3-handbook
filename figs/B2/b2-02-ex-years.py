"""B2, Chapter 2, fig:ebl-ex-years, the exercises. The net flux into the Earth at the top of the air, incoming sunlight
less outgoing sunlight less outgoing infrared, for each year from 2001 to 2022 (CERES EBAF Edition 4.2,
data/B2/ceres-ebaf, refs/loeb2018). The lowest year is 2010 with 0.24 W/m^2, the highest 2021 with 1.73 W/m^2; the
mean of the 22 years is 1.05 W/m^2 (dashed). The data for a problem of the chapter."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import YEARS  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

NET = {y: v["rsdt"] - v["rsut"] - v["rlut"] for y, v in YEARS.items()}
MEAN = sum(NET.values()) / len(NET)
LOW, HIGH = min(NET, key=NET.get), max(NET, key=NET.get)
assert (LOW, round(NET[LOW], 2), HIGH, round(NET[HIGH], 2)) == (2010, 0.24, 2021, 1.73)
assert round(MEAN, 2) == 1.05

ALT = ("A bar graph of the net flux into the Earth in watts per square metre, from 0 to 2, for each year from "
       "2001 to 2022. Every bar is above zero. The bars stay between about 0.3 and 1.3 until 2019, with the "
       "lowest, 0.24, in 2010, and are higher after 2019, with the highest, 1.73, in 2021. A dashed line marks "
       "the mean, 1.05.")


@figure("b2-02-ex-years", size=(4.6, 2.3), aspect="auto", alt=ALT)
def ex_years(c):
    ph.plot_frame(c, 2000, 2023, 0, 2, x="t", y="N", xunit="", yunit="W/m^2",
                  xticks=[2001, 2006, 2011, 2016, 2021], yticks=[0, 0.5, 1.0, 1.5, 2.0],
                  yticklabels=["0", "0.5", "1.0", "1.5", "2.0"], grid=False)
    for y, v in NET.items():
        c.region([(y - 0.35, 0), (y + 0.35, 0), (y + 0.35, v), (y - 0.35, v)], color="series1", k=0.4,
                 edge="series1", width=0.3)
    c.segment((2000, MEAN), (2023, MEAN), color="ink", width=0.8, dash="dashed")
    c.text((2000.3, 1.9), "mean of 22 years, 1.05", pos="right")
