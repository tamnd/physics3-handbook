"""F7, Chapter 2, fig:nas-eight-minutes, Section 2 (The eight minutes). Two circle models of Mars against Kepler's
ellipse, computed from Kepler's numbers by figs/F7/_f7_02.py: the vicarious circle, with the Sun 0.11332 and the
equant 0.07232 from the centre (Frisch, Opera omnia III, 1860, p. 250); the bisected circle, with both 0.09282
(p. 258); the ellipse with eccentricity 0.09264 (p. 328), a = 1. Left: the longitude seen from the Sun, circle minus
ellipse, in minutes of arc. Right: the distance from the Sun, circle minus ellipse, in units of the radius. Both
against the mean anomaly from the aphelion, which is the angle about the equant in the circle models."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _f7_02 import BIS, VIC, against_ellipse  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

M = [k * 1.0 for k in range(361)]
LB = [against_ellipse(m, BIS) for m in M]
LV = [against_ellipse(m, VIC) for m in M]
assert 7.7 < max(abs(v[0]) for v in LB) < 8.0 and max(abs(v[0]) for v in LV) < 1.2
assert max(abs(v[1]) for v in LB) < 0.0045 and 0.020 < max(abs(v[1]) for v in LV) < 0.021
PEAKS = sorted(m for m in M[1:-1] if abs(LB[int(m)][0]) >= max(abs(LB[int(m) - 1][0]), abs(LB[int(m) + 1][0])))
assert len(PEAKS) == 4 and all(abs(p - q) < 15 for p, q in zip(PEAKS, (45, 135, 225, 315))), PEAKS

ALT = ("Two graphs side by side, both against the mean anomaly from 0 to 360 degrees. The left graph shows the "
       "longitude of a circle model minus the longitude of the ellipse, in minutes of arc from minus 10 to plus 10. A "
       "solid accent curve for the bisected circle swings between about minus 8 and plus 8, with extremes near 45, "
       "135, 225 and 315 degrees. A dashed accent curve for the vicarious circle stays within about 1 minute of zero. "
       "Dotted horizontal lines at plus and minus 8 minutes are labelled 8 minutes. The right graph shows the "
       "distance from the Sun of each circle model minus that of the ellipse, from minus 0.025 to plus 0.025. The "
       "dashed vicarious curve swings between about minus 0.021 and plus 0.021, and the solid bisected curve stays "
       "within about 0.004 of zero. The curves are labelled bisected and vicarious.")

XT = [0, 90, 180, 270, 360]


@figure("f7-02-eight-minutes", size=(5.3, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def eight_minutes(a, b):
    ph.plot_frame(a, 0, 360, -10, 10, x="M", y=r"\text{circle} - \text{ellipse}", xunit=r"^\circ", yunit="arcmin",
                  xticks=XT, xticklabels=[str(v) for v in XT],
                  yticks=[-10, -5, 0, 5, 10], yticklabels=["-10", "-5", "0", "5", "10"], grid=False)
    for y in (-8, 8):
        a.segment((0, y), (360, y), color="ink", width=0.6, dash="dotted")
    a.text((180, 8), "8 minutes", pos="above", gap=2)
    a.curve([(m, v[0]) for m, v in zip(M, LB)], color="accent", width=1.2)
    a.curve([(m, v[0]) for m, v in zip(M, LV)], color="accent", width=1.0, dash="dashed")
    a.text((225, LB[225][0]), "bisected", pos="below left", gap=4, color="accent")
    a.text((314, -1.6), "vicarious", pos="below", gap=2, color="accent")
    ph.plot_frame(b, 0, 360, -0.025, 0.025, x="M", y=r"\text{circle} - \text{ellipse}", xunit=r"^\circ",
                  xticks=XT, xticklabels=[str(v) for v in XT],
                  yticks=[-0.02, 0, 0.02], yticklabels=["-0.02", "0", "0.02"], grid=False)
    b.curve([(m, v[1]) for m, v in zip(M, LB)], color="accent", width=1.2)
    b.curve([(m, v[1]) for m, v in zip(M, LV)], color="accent", width=1.0, dash="dashed")
    b.text((135, LV[135][1]), "vicarious", pos="below left", gap=4, color="accent")
    b.text((180, LB[180][1]), "bisected", pos="above", gap=6, color="accent")
