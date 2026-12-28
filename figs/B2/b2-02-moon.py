"""B2, Chapter 2, fig:ebl-moon, Section 3 (balance). The temperature of the ground of the Moon within 5 degrees of the
equator against the local time, from Diviner (data/B2/diviner-equator, refs/williams2017moon), as a thick line: 390.9
K at noon, 95.0 K before dawn. Its mean over the day and night is 217.0 K, and the fourth root of the mean of T^4 is
290.3 K (two dashed level lines). The thin line is a model of a ball with no heat capacity and the Bond albedo 0.11
(refs/williams2024): T = T_ss cos(h)^(1/4) by day with T_ss = [S0 (1 - 0.11)/sigma]^(1/4) = 382.3 K, and 0 K at
night. Its mean is 164.3 K and its fourth root of the mean of T^4 is T_ss pi^(-1/4) = 287.2 K."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02 import S0, SIGMA, moon  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

DATA = moon()
T = [t for _, t in DATA]
MEAN = sum(T) / len(T)
ROOT = (sum(t ** 4 for t in T) / len(T)) ** 0.25
TSS = (S0 * (1 - 0.11) / SIGMA) ** 0.25
N = 100000
MODEL = [TSS * max(0.0, math.cos(2 * math.pi * (k + 0.5) / N - math.pi)) ** 0.25 for k in range(N)]
assert (round(max(T), 1), round(min(T), 1), round(MEAN, 1), round(ROOT, 1)) == (390.9, 95.0, 217.0, 290.3)
assert round(TSS, 1) == 382.3 and round(sum(MODEL) / N, 1) == 164.3
assert round((sum(m ** 4 for m in MODEL) / N) ** 0.25, 1) == round(TSS * math.pi ** -0.25, 1) == 287.2


def model(h: float) -> float:
    a = 2 * math.pi * (h - 12) / 24
    return TSS * math.cos(a) ** 0.25 if math.cos(a) > 0 else 0.0


ALT = ("A graph of the temperature in kelvin, from 0 to 400, against the local time from 0 to 24 hours, with "
       "noon at 12. The thick line of the Diviner data stays near 100 K through the night, rises steeply after 6 "
       "hours to about 390 K at noon and falls again to about 130 K at 18 hours. A thin line of a model with no "
       "heat capacity is 0 K through the night and rises at 6 hours to 382 K at noon. Two dashed level lines "
       "mark 217 K, the mean, and 290 K, the fourth root of the mean of T to the fourth.")


@figure("b2-02-moon", size=(5.0, 2.8), aspect="auto", alt=ALT)
def moon_fig(c):
    ph.plot_frame(c, 0, 24, 0, 420, x="t", y="T", xunit="h", yunit="K", xticks=[0, 3, 6, 9, 12, 15, 18, 21, 24],
                  yticks=[0, 100, 200, 300, 400], grid=False)
    c.curve([(h / 20, model(h / 20)) for h in range(0, 481)], color="series1", width=0.6)
    c.curve(DATA, color="series2", width=1.6)
    for v in (MEAN, ROOT):
        c.segment((0, v), (24, v), color="ink", dash="dashed", width=0.5)
    c.label((0.3, MEAN + 8), "\\bar T = 217\\ \\mathrm{K}", pos="above right")
    c.label((0.3, ROOT + 8), "\\left(\\overline{T^4}\\right)^{1/4} = 290\\ \\mathrm{K}", pos="above right")
    c.text((15.2, 360), "Diviner", pos="right", color="series2")
    c.text((5.8, 40), "model", pos="left", color="series1")
