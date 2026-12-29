"""F7, Chapter 2, fig:nas-lab-record, Section 6 (Lab: the outer moon in binoculars). The simulated record of
lab:nas-moons (_f7_02.LAB): the farthest point from Jupiter on each of 28 clear nights from 21 January to 4 March
2027 at 15 h UT, in diameters of Jupiter, east positive, against the time t in days from 1 February 2027 at 0 h UT.
Filled accent marks: the 16 points at 8 diameters or more, taken as the outer moon. Hollow marks: the other points.
Accent: the sine of eq:nas-elongation fitted to the 16, T = 16.594 d. Dashed: Callisto from JPL Horizons at 15 h UT
(data/A1/horizons-sky), a Catmull-Rom spline through the daily positions. Dotted: the cut at 8 diameters on either side."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import CAL27, FIT_RULE, LAB, LAB_CUT, LAB_HOUR  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

import math  # noqa: E402

T0, T1 = -13, 33            # 19 January and 6 March 2027
assert all(T0 < d < T1 for d, _, _ in LAB) and all(abs(u) < 14 for _, u, _ in LAB)
assert round(FIT_RULE["T"], 3) == 16.594 and max(abs(u) for _, u in CAL27) < 14


def smooth(pts: list[tuple[float, float]], n: int = 12) -> list[tuple[float, float]]:
    """A Catmull-Rom spline through the points, n steps between neighbours; it passes through every point."""
    out = []
    for i in range(len(pts) - 1):
        p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, len(pts) - 1)]
        for k in range(n):
            s = k / n
            out.append(tuple(0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * s + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * s * s
                                + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * s ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def model(t: float) -> float:
    w = 2 * math.pi * t / FIT_RULE["T"]
    return FIT_RULE["A"] * math.sin(w) + FIT_RULE["B"] * math.cos(w)


XT = [(-12, "20 Jan"), (-1, "31 Jan"), (9, "10 Feb"), (19, "20 Feb"), (28, "1 Mar")]

ALT = ("A graph of the distance east of Jupiter in diameters of Jupiter, from minus 15 to plus 15, against the date, "
       "with ticks from 20 January to 1 March. Two dotted horizontal lines lie at plus and minus 8, the lower one labelled 8 "
       "diameters. Twenty-eight marks stand for the farthest point on each clear night. Sixteen of them, filled in the"
       " accent colour, lie beyond the dotted lines, at 8.9 to 12.1 diameters, alternately east and west. Twelve "
       "hollow marks lie between the dotted lines. A solid accent sine curve with a period of about 16.6 days passes "
       "through the filled marks. A dashed curve of slightly larger swing, labelled Callisto, runs in step with it.")


@figure("f7-02-lab-record", size=(5.3, 2.6), aspect="auto", alt=ALT)
def lab_record(c):
    ph.plot_frame(c, T0, T1, -15, 15, x="t", y="u", yunit=r"\text{diameters}",
                  xticks=[t for t, _ in XT], xticklabels=[rf"\text{{{s}}}" for _, s in XT],
                  yticks=[-15, -10, -5, 0, 5, 10, 15], yticklabels=["-15", "-10", "-5", "0", "5", "10", "15"],
                  grid=False)
    c.segment((T0, 0), (T1, 0), color="muted", width=0.4)
    for y in (LAB_CUT, -LAB_CUT):
        c.segment((T0, y), (T1, y), color="muted", width=0.6, dash="dotted")
    c.text((T1 - 0.5, -LAB_CUT), "8 diameters", pos="above left", gap=2)
    c.curve(smooth(CAL27), color="ink", width=0.7, dash="dashed")
    c.curve([(T0 + k * (T1 - T0) / 400, model(T0 + k * (T1 - T0) / 400)) for k in range(401)], color="accent",
            width=1.1)
    for d, u, _ in LAB:
        if abs(u) >= LAB_CUT:
            c.point((d + LAB_HOUR, u), color="accent", r=2.3)
        else:
            c.point((d + LAB_HOUR, u), hollow=True, r=2.3)
    k = max(range(len(CAL27)), key=lambda i: CAL27[i][1] if 20 < CAL27[i][0] < 31 else -99)
    c.text((CAL27[k][0], CAL27[k][1] + 0.4), "Callisto", pos="above", gap=0)
