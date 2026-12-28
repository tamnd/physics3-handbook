"""B2, Chapter 2, fig:ebl-zonal, Section 3 (balance). The absorbed sunlight (incoming minus outgoing sunlight) and the
outgoing infrared of each band of 1 degree of latitude at the top of the air, averaged over 2001 to 2022 (CERES EBAF
Edition 4.2, data/B2/ceres-ebaf, refs/loeb2018), against the sine of the latitude, so that equal widths hold equal
areas. The tropics take in more than they send out, the high latitudes less; the curves cross near 37 degrees S and
36 degrees N. The surplus north of the south pole, less the global mean net flux, summed over the area, gives the heat
that the air and the ocean carry towards the poles: at most 5.8 PW northwards near 36 degrees N, and 5.7 PW
southwards near 37 degrees S."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import GLOBAL, R_EARTH, ZONAL  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402


def s(lat: float) -> float:
    return math.sin(math.radians(lat))


ASR = [z["rsdt"] - z["rsut"] for z in ZONAL]
OLR = [z["rlut"] for z in ZONAL]
LAT = [z["lat"] for z in ZONAL]
X = [s(v) for v in LAT]
CROSS = [LAT[i] for i in range(179) if (ASR[i] - OLR[i]) * (ASR[i + 1] - OLR[i + 1]) < 0]
NET = GLOBAL["rsdt"] - GLOBAL["rsut"] - GLOBAL["rlut"]
AREA = [2 * math.pi * R_EARTH ** 2 * (s(v + 0.5) - s(v - 0.5)) for v in LAT]
FLOW, run = [], 0.0
for a, o, w in zip(ASR, OLR, AREA):
    run += (a - o - NET) * w
    FLOW.append(run)
assert CROSS == [-37.5, 35.5] and abs(FLOW[-1]) < 1e13
assert round(max(FLOW) / 1e15, 1) == 5.8 and round(min(FLOW) / 1e15, 1) == -5.7
EQ_ASR, EQ_OLR = (ASR[89] + ASR[90]) / 2, (OLR[89] + OLR[90]) / 2
assert round(EQ_ASR, 1) == 323.2 and round(EQ_OLR, 1) == 251.6

ALT = ("A graph of the flux in watts per square metre, from 0 to 400, against the latitude from 90 degrees south "
       "to 90 degrees north, spaced closer towards the poles. The absorbed sunlight rises from under 100 near the "
       "poles to about 320 near the equator. The outgoing infrared changes less, from about 150 to 260. The "
       "curves cross near 37 degrees south and 36 degrees north. The surplus between them in the tropics is "
       "shaded, and two arrows point from the tropics towards the poles, labelled carried by air and ocean.")


@figure("b2-02-zonal", size=(5.0, 2.8), aspect="auto", alt=ALT)
def zonal(c):
    lats = [-90, -60, -30, 0, 30, 60, 90]
    ph.plot_frame(c, -1, 1, 0, 400, x="\\varphi", y="F", xunit="°", yunit="W/m^2",
                  xticks=[s(v) for v in lats], xticklabels=[str(v) for v in lats],
                  yticks=[0, 100, 200, 300, 400], grid=False)
    mid = [i for i in range(180) if ASR[i] > OLR[i]]
    top = [(X[i], ASR[i]) for i in mid]
    bot = [(X[i], OLR[i]) for i in reversed(mid)]
    c.region(top + bot, color="series2", k=0.65)
    c.curve(list(zip(X, ASR)), color="series2", width=1.6)
    c.curve(list(zip(X, OLR)), color="series1", width=1.6)
    c.text((-0.98, 372), "absorbed sunlight", pos="right", color="series2")
    c.text((-0.98, 342), "outgoing infrared", pos="right", color="series1")
    c.arrow((-0.25, 60), (-0.8, 60), color="ink", width=0.8)
    c.arrow((0.25, 60), (0.8, 60), color="ink", width=0.8)
    c.text((0, 75), "carried by air and ocean", pos="above")
