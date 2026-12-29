"""F7, Chapter 2, fig:nas-outer-moon, Section 3 (The outer moon). Galileo's 27 distances of 9 minutes or more, from 10
January to 2 March 1610 (Favaro, Opere III.1, 1892, pp. 82 to 93, via data/F7/sidereus-1610), in minutes east of
Jupiter, against the time t in days from 1 February 1610 at 0 h UT. Accent: the sine of eq:nas-elongation fitted to
them (outer-moon-fit.csv), T = 16.613 d. Dashed: Callisto from JPL Horizons at 16 h UT on each night
(data/A1/horizons-sky), joined by straight lines."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import CALLISTO, OUTER, S_FIT, T_FIT, model  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

T0, T1 = -22, 31            # 10 January and 4 March 1610
assert all(T0 < t < T1 for t, _, _ in OUTER) and len(OUTER) == 27
assert all(9 <= abs(x) <= 14 for _, x, _ in OUTER) and round(S_FIT, 2) == 1.35 and round(T_FIT, 1) == 16.6
CAL = [(t, x) for t, x in CALLISTO if T0 <= t <= T1]
assert max(abs(x) for _, x in CAL) < 10

XT = [(-22, "10 Jan"), (-12, "20 Jan"), (0, "1 Feb"), (9, "10 Feb"), (19, "20 Feb"), (28, "1 Mar")]

ALT = ("A graph of the distance east of Jupiter in minutes of arc, from minus 15 to plus 15, against the date from 10 "
       "January to 4 March 1610. Twenty-seven hollow marks lie at distances of 9 to 14 minutes, alternately east and "
       "west. A solid accent sine curve with a period of about 16.6 days passes through them. A dashed curve of "
       "smaller swing, labelled Callisto, runs in step with it. The scatter is labelled s equals 1.35 minutes.")


@figure("f7-02-outer-moon", size=(5.3, 2.6), aspect="auto", alt=ALT)
def outer_moon(c):
    ph.plot_frame(c, T0, T1, -15, 15, x="t", y="x", yunit="arcmin",
                  xticks=[t for t, _ in XT], xticklabels=[rf"\text{{{s}}}" for _, s in XT],
                  yticks=[-15, -10, -5, 0, 5, 10, 15], yticklabels=["-15", "-10", "-5", "0", "5", "10", "15"],
                  grid=False)
    c.segment((T0, 0), (T1, 0), color="muted", width=0.4)
    c.polyline(CAL, color="ink", width=0.7, dash="dashed")
    c.curve([(T0 + k * (T1 - T0) / 400, model(T0 + k * (T1 - T0) / 400)) for k in range(401)], color="accent",
            width=1.1)
    for t, x, _ in OUTER:
        c.point((t, x), hollow=True, r=2.3)
    k = max(range(len(CAL)), key=lambda i: CAL[i][1] if 5 < CAL[i][0] < 15 else -99)
    k = max(range(len(CAL)), key=lambda i: CAL[i][1] if CAL[i][0] > CAL[k][0] + 10 else -99)
    c.text((CAL[k][0], 2.0), "Callisto", pos="above", gap=0)
    c.text((T1 - 1, -15), "$s = 1.35'$", pos="above left", gap=3)
