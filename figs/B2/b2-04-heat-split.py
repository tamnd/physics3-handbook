"""B2, Chapter 4, fig:pwp-heat-split, Section 2. The temperature of the water in the boiler of ex:pwp-rankine against
the heat that each kilogram has taken in since it left the pump, h - h_2, along the isobar of 10 MPa (feed.csv, then
isobars.csv, from _b2_04.py). The three parts are warming the liquid from 46 °C to the boiling point at 311 °C, 1206
kJ, boiling, 1317 kJ, and superheating to 500 °C, 650 kJ, of 3173 kJ in all: 38, 42 and 20 percent. The asserts
check these numbers."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_04 import ISO, K0, SAT, cycle, liquid_10mpa  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

C = cycle()
H2, H3 = C["2"][0], C["3"][0]
HL, HV, TB = SAT["10"]["h_l"], SAT["10"]["h_v"], SAT["10"]["T_K"] - K0
PARTS = [HL - H2, HV - HL, H3 - HV]
assert [round(q) for q in PARTS] == [1206, 1317, 650] and round(H3 - H2) == 3173
assert [round(100 * q / (H3 - H2)) for q in PARTS] == [38, 42, 20] and round(TB) == 311

LIQ = ([(h - H2, t - K0) for s, t, h in liquid_10mpa() if h >= H2 and t < 398]
       + [(h - H2, t - K0) for t, h, s, ph_ in ISO["10"] if ph_ == "liquid"])
VAP = [(h - H2, t - K0) for t, h, s, ph_ in ISO["10"] if ph_ == "vapor" and t <= C["3"][2] + 1e-6]
CURVE = [(0, C["2"][2] - K0)] + LIQ + [(HL - H2, TB), (HV - H2, TB)] + VAP
assert all(b[0] >= a[0] and b[1] >= a[1] - 1e-9 for a, b in zip(CURVE, CURVE[1:]))

ALT = ("A graph of the temperature of the water in degrees Celsius, from 0 to 550, against the heat taken in, in "
       "kilojoules per kilogram, from 0 to 3200. The curve starts at 46 °C and climbs, bending over, to 311 °C at "
       "about 1200. It stays flat at 311 °C until about 2500, then climbs again to 500 °C at about 3200. The areas "
       "under the three parts are shaded in three tints and marked warming the liquid, 38 percent, boiling, 42 "
       "percent, and superheating, 20 percent.")


@figure("b2-04-heat-split", size=(4.5, 2.8), aspect="auto", alt=ALT)
def heat_split(c):
    ph.plot_frame(c, 0, 3300, 0, 550, x=r"h - h_2", xunit="kJ/kg", y="t", yunit="°C",
                  xticks=[0, 500, 1000, 1500, 2000, 2500, 3000], yticks=[0, 100, 200, 300, 400, 500], grid=False)
    q1, q2 = HL - H2, HV - H2
    parts = ([p for p in CURVE if p[0] <= q1 + 1e-9], [(q1, TB), (q2, TB)],
             [p for p in CURVE if p[0] >= q2 - 1e-9])
    for pts, col in zip(parts, ("series1", "series2", "series3")):
        c.region([(pts[0][0], 0)] + pts + [(pts[-1][0], 0)], color=col, k=0.8)
    c.curve(CURVE, color="ink", width=style.CURVE)
    for q in (q1, q2):
        c.segment((q, 0), (q, TB), color="muted", width=style.CONSTR)
    c.text((0.6 * q1, 115), "warming", pos="center")
    c.text((0.6 * q1, 72), "the liquid", pos="center")
    c.text((0.6 * q1, 30), r"38\,\%", pos="center")
    c.text(((q1 + q2) / 2, 120), "boiling", pos="center")
    c.text(((q1 + q2) / 2, 30), r"42\,\%", pos="center")
    c.text(((q2 + H3 - H2) / 2, 120), "superheat", pos="center")
    c.text(((q2 + H3 - H2) / 2, 30), r"20\,\%", pos="center")
    c.label((H3 - H2, C["3"][2] - K0), "3", pos="above left", gap=2.5)
    c.label((0, C["2"][2] - K0), "2", pos="right", gap=4)
