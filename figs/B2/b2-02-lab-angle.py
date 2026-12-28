"""B2, Chapter 2, fig:ebl-lab-angle, Section 6 (lab:ebl-black-can). The flux of direct sunlight of the five simulated
runs (_b2_02lab.result, tbl:ebl-lab-runs) against the air mass 1/sin e, on a scale of logarithms. No reading was
measured. The least-squares line of ln S against the air mass (_b2_02lab.langley) meets no air at S_top = 1270 W/m^2,
with the share k = 0.72 let through by each air mass. The dashed line marks the 1361 W/m^2 of the satellites."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_02lab import HOURS, langley, result  # noqa: E402

from phb.figlib import figure  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

RUNS = [result(h) for h in HOURS]
TOP, K = langley()
assert [round(r["S"]) for r in RUNS] == [421, 660, 781, 861, 931]
assert [round(r["m"], 2) for r in RUNS] == [3.36, 1.92, 1.41, 1.17, 1.02]
assert round(TOP) == 1270 and round(K, 2) == 0.72 and round(100 * (1 - 1270 / 1361)) == 7
SCALE = [300, 400, 600, 800, 1000, 1500]

ALT = ("A graph of the flux of direct sunlight in watts per square metre, on a scale of logarithms from 300 to "
       "1500, against the air mass from 0 to 3.6. Five dots fall from 931 at an air mass of 1.02 to 421 at 3.36. "
       "A straight line through them, extended to an air mass of 0, meets a hollow dot at 1270. A dashed level "
       "line marks 1361, labelled from space.")


@figure("b2-02-lab-angle", size=(4.4, 2.6), aspect="auto", alt=ALT)
def lab_angle(c):
    ln = math.log
    ph.plot_frame(c, 0, 3.6, ln(300), ln(1700), x="m_\\text{air}", y="S", xunit="", yunit="W/m^2",
                  xticks=[0, 1, 2, 3], yticks=[ln(v) for v in SCALE], yticklabels=[str(v) for v in SCALE],
                  grid=False)
    c.segment((0, ln(1361)), (3.6, ln(1361)), color="ink", dash="dashed", width=0.6)
    c.text((3.6, ln(1361)), "1361, from space", pos="above left")
    c.segment((0, ln(TOP)), (3.6, ln(TOP) + 3.6 * ln(K)), color="series1", width=0.8)
    for r in RUNS:
        c.point((r["m"], ln(r["S"])), color="series1", r=2.0)
    c.point((0, ln(TOP)), color="series1", hollow=True, r=2.2)
    c.label((-0.06, ln(TOP)), "S_\\text{top} = 1270", pos="left")
