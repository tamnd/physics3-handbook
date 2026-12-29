"""F7, Chapter 2, fig:nas-scale, Section 3 (Galileo's scale). Galileo's distances of the outer moon (Favaro, Opere
III.1, 1892, pp. 82 to 93) against Callisto's distances from JPL Horizons at the same hours (data/A1/horizons-sky,
linear between the nights at 16 h UT), both in minutes of arc without sign. Dashed: equal distances. Accent: the
mean ratio Galileo over Horizons, 1.342 (outer-moon-fit.csv)."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import PAIRS, SCALE  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert len(PAIRS) == 27 and round(SCALE, 3) == 1.342
assert 5.5 <= min(h for h, _ in PAIRS) and max(h for h, _ in PAIRS) <= 10
assert 9 <= min(g for _, g in PAIRS) and max(g for _, g in PAIRS) <= 14

ALT = ("A graph of Galileo's distance in minutes of arc, from 0 to 15, against the distance of Callisto from "
       "Horizons in minutes of arc, from 0 to 12, both taken without sign. Twenty-seven hollow marks lie between "
       "about 5.5 and 10 minutes on the horizontal axis and between 9 and 14 on the vertical axis. A dashed line "
       "through the origin with slope 1 is labelled equal. A solid accent line through the origin with slope 1.342 "
       "is labelled mean ratio 1.342. The marks lie around the accent line and above the dashed line.")


@figure("f7-02-scale", size=(3.7, 3.0), aspect="auto", alt=ALT)
def scale(c):
    ph.plot_frame(c, 0, 12, 0, 15, x=r"\text{Horizons}", y=r"\text{Galileo}", xunit="arcmin", yunit="arcmin",
                  xticks=[0, 3, 6, 9, 12], xticklabels=["0", "3", "6", "9", "12"],
                  yticks=[0, 5, 10, 15], yticklabels=["0", "5", "10", "15"], grid=False)
    c.segment((0, 0), (12, 12), color="ink", width=0.7, dash="dashed")
    c.text((11.5, 11.5), "equal", pos="below right", gap=3)
    c.segment((0, 0), (15 / SCALE, 15), color="accent", width=1.1)
    c.text((5.3, 5.3 * SCALE), "mean ratio 1.342", pos="above left", gap=3, color="accent")
    for h, g in PAIRS:
        c.point((h, g), hollow=True, r=2.3)
