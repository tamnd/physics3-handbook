"""B2, Chapter 3, fig:ghg-lab-sky, Section 6 (lab:ghg-clear-sky). The six simulated runs of tbl:ghg-lab-runs
against the vapour pressure e = p_s(T_d) of the air (eq:wth-magnus). Left: the readings straight up and at 30
degrees, nights filled and mornings open. Right: the share eps_z = L_z/M_b(T_air) of the window that the air
straight up takes in, with L_z by eq:ghg-sky-signal from tbl:ghg-lab-band (emissivity setting 0.95), and the straight
line through the three nights, which rises by 0.019 per hPa and meets e = 0 near 0.19. The readings are simulated,
not measured."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_03b import ICPT, LAB, NIGHT, RUNS, SLOPE  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

assert all(-40 < r[2] < 20 and -40 < r[3] < 20 for r in RUNS)

ALT = ("Two graphs against the vapour pressure of the air in hectopascals, from 8 to 26. Left: the reading of the "
       "thermometer in degrees Celsius, from -40 to 20. Three pairs of dots for the readings straight up rise from "
       "about -35 at 10.7 to about 0 at 24.8, and three pairs for the readings at 30 degrees rise from about -12 to "
       "about 16. In each pair a filled dot for the night sits inside or just below an open dot for the morning. "
       "Right: the share epsilon z, from 0.3 to 0.7, rises from about 0.39 to about 0.66, with a straight line "
       "through the filled dots. Simulated readings.")


@figure("b2-03-lab-sky", size=(5.3, 2.6), aspect="auto", alt=ALT)
def lab_sky(c):
    xt = [10, 15, 20, 25]
    es = [e for e, _ in LAB]
    left = ph.Frame(c, (8, 26), (-40, 20), box=(0, 0, 3.9, 3.4))
    left.axes("e", r"T_\text{r}", "hPa", "°C", xticks=xt, yticks=[-40, -20, 0, 20], grid=False, over=(0.25, 0.25))
    for k, col in ((2, "series1"), (3, "series2")):
        for e, r, night in sorted(zip(es, RUNS, NIGHT), key=lambda q: q[2]):
            if night:
                left.point(e, r[k], None, color=col, r=1.8)
            else:
                left.point(e, r[k], None, color=col, r=3.0, hollow=True)
    c.text(tuple(left(9, -20)), "straight up", pos="right", color="series1")
    c.text(tuple(left(13.5, 8)), "at 30°", pos="left", color="series2")
    right = ph.Frame(c, (8, 26), (0.3, 0.7), box=(5.7, 0, 9.6, 3.4))
    right.axes("e", r"\varepsilon_\text{z}", "hPa", "", xticks=xt, yticks=[0.3, 0.4, 0.5, 0.6, 0.7],
               yticklabels=["0.3", "0.4", "0.5", "0.6", "0.7"], grid=False, over=(0.25, 0.25))
    right.curve(([8, 26], [ICPT + SLOPE * 8, ICPT + SLOPE * 26]), color="muted", width=0.8, dash="dashed")
    for (e, z), night in sorted(zip(LAB, NIGHT), key=lambda q: q[1]):
        if night:
            right.point(e, z, None, color="series1", r=1.8)
        else:
            right.point(e, z, None, color="series1", r=3.0, hollow=True)
    c.text(tuple(right(8.5, 0.68)), "simulated", pos="right", color="muted")
    c.text(tuple(left(8.5, 17)), "simulated", pos="right", color="muted")
