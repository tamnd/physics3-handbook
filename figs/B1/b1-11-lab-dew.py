"""B1, Chapter 11, fig:wth-lab-dew, Section 6 (lab). The sample readings of lab:wth-home-station: the reports of Noi
Bai at 13:00 local time on 12-18 October 2024 (T, Td and the base of the lowest cloud, all few or scattered and with
no rain; _b1_11.REPORTS), and the dew point of the cup, which is simulated, not measured: the airport dew point, a
cup that reads 0.5 K low, and a random error of about 0.5 K. (a) The cup against the airport dew point. (b) The cloud
base 125 m/K x (T - cup) (eq:wth-cloud-base) against the reported base. The dashed lines are y = x. The cup reads
0.57 K low on average; the base from the cup is 17 m above the reported base on average, with an RMS gap of 143 m."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_11 import cloud_base, local_span

CUP = [20.5, 20.0, 22.5, 23.0, 21.0, 22.5, 23.5]
ROWS = [local_span(f"2024-10-{d}T13:00", f"2024-10-{d}T13:00")[0] for d in range(12, 19)]
assert all(r["cover"] in ("FEW", "SCT") and r["wx"] == "" for r in ROWS)
TD = [r["Td"] for r in ROWS]
BASE = [r["base"] for r in ROWS]
MINE = [cloud_base(r["T"], c) for r, c in zip(ROWS, CUP)]
assert TD == [21, 21, 23, 23, 22, 23, 24] and BASE == [1372, 1372, 1189, 1036, 1067, 1463, 1006]
assert [round(m) for m in MINE] == [1438, 1500, 1188, 1125, 1250, 1188, 938]
GAP = [m - b for m, b in zip(MINE, BASE)]
assert round(sum(c - t for c, t in zip(CUP, TD)) / 7, 2) == -0.57
assert round(sum(GAP) / 7) == 17 and round(math.sqrt(sum(g * g for g in GAP) / 7)) == 143

ALT = ("Two scatter plots with seven dots each and a dashed diagonal line where the two values are equal. Left: "
       "the dew point from the cup against the dew point of the airport, both from 19 to 25 degrees Celsius; the "
       "dots lie a little below the line. Right: the cloud base from the cup against the reported base, both from "
       "800 to 1600 metres; the dots scatter on both sides of the line, the farthest one below it at a reported "
       "1463 metres.")


@figure("b1-11-lab-dew", size=(5.2, 2.6), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def lab_dew(a, b):
    ph.plot_frame(a, 19, 25, 19, 25, x="", y="", xticks=[19, 21, 23, 25], yticks=[19, 21, 23, 25], grid=False)
    a.segment((19, 19), (25, 25), color="ink", width=0.6, dash="dashed")
    for t, c in zip(TD, CUP):
        a.point((t, c), r=1.6, color="accent")
    a.text((25, 18.2), "airport, °C", pos="below left")
    a.text((19.1, 25), "cup, °C", pos="right")
    a.caption = "dew point"
    ph.plot_frame(b, 800, 1600, 800, 1600, x="", y="", xticks=[800, 1000, 1200, 1400, 1600],
                  yticks=[800, 1000, 1200, 1400, 1600], grid=False)
    b.segment((800, 800), (1600, 1600), color="ink", width=0.6, dash="dashed")
    for m, r in zip(MINE, BASE):
        b.point((r, m), r=1.6, color="accent")
    b.text((1600, 690), "reported, m", pos="below left")
    b.text((815, 1600), "from the cup, m", pos="right")
    b.caption = "cloud base"
