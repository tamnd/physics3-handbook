"""B2, Chapter 2, fig:ebl-albedo-lat, Section 2 (albedo). The albedo seen from space of each band of 1 degree of
latitude, the outgoing over the incoming sunlight at the top of the air, both averaged over 2001 to 2022 (CERES EBAF
Edition 4.2, data/B2/ceres-ebaf, refs/loeb2018), for all skies and for clear skies (the clouds taken away by the
computation of CERES). The axis of latitude is spaced as its sine, so equal widths hold equal areas. The dashed line
is the albedo of the whole Earth, 0.291, the global outgoing over the global incoming sunlight."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import ALBEDO, GLOBAL, ZONAL  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402


def s(lat: float) -> float:
    return math.sin(math.radians(lat))


ALL = [(s(z["lat"]), z["rsut"] / z["rsdt"]) for z in ZONAL]
CLEAR = [(s(z["lat"]), z["rsutcs"] / z["rsdt"]) for z in ZONAL]
EQ = (ZONAL[89]["rsut"] + ZONAL[90]["rsut"]) / (ZONAL[89]["rsdt"] + ZONAL[90]["rsdt"])
assert round(ALBEDO, 3) == 0.291 and round(EQ, 2) == 0.22
assert round(GLOBAL["rsutcs"] / GLOBAL["rsdt"], 3) == 0.157 and round(GLOBAL["rsut"] - GLOBAL["rsutcs"], 1) == 45.7
assert max(a for _, a in ALL) < 0.8 and min(a for _, a in CLEAR) > 0.05
BUMP = max(z["rsut"] / z["rsdt"] for z in ZONAL if 0 < z["lat"] < 15)
TROPICS = [z["rsutcs"] / z["rsdt"] for z in ZONAL if abs(z["lat"]) < 10]
assert round(BUMP, 2) == 0.27 and all(round(v, 2) in (0.11, 0.12) for v in TROPICS)

ALT = ("A graph of the albedo, with an axis from 0 to 0.8, against the latitude from 90 degrees south to 90 "
       "degrees north, with the latitudes spaced closer together towards the poles. The line for all skies stays "
       "near 0.22 between 30 degrees south and 20 degrees north, with a bump to 0.27 just north of the equator, "
       "and rises past 0.6 near both poles. The line for clear skies lies below it, near 0.12 close to the equator, "
       "and rises to meet it over the ice near the poles. A dashed level line marks 0.291.")


@figure("b2-02-albedo-lat", size=(4.6, 2.6), aspect="auto", alt=ALT)
def albedo_lat(c):
    lats = [-90, -60, -30, 0, 30, 60, 90]
    ph.plot_frame(c, -1, 1, 0, 0.8, x="\\varphi", y="\\alpha", xunit="°", yunit="",
                  xticks=[s(v) for v in lats], xticklabels=[str(v) for v in lats],
                  yticks=[0, 0.2, 0.4, 0.6, 0.8], yticklabels=["0", "0.2", "0.4", "0.6", "0.8"], grid=False)
    c.segment((-1, ALBEDO), (1, ALBEDO), color="ink", dash="dashed", width=0.5)
    c.curve(CLEAR, color="series2", width=1.0)
    c.curve(ALL, color="series1", width=1.6)
    c.text((-0.25, 0.36), "all skies", pos="center", color="series1")
    c.text((-0.25, 0.05), "clear skies", pos="center", color="series2")
    c.text((0.55, ALBEDO + 0.015), "0.291", pos="above")
