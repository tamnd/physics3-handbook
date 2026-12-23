"""B1, Chapter 7, fig:bol-cooker-curve, Section 4 (the pressure cooker). The saturation vapour pressure of water
against the temperature, from data/B1/water-properties through _b1_07. The weight on the vent of the cooker adds
m g / A = 0.072 kg x 9.81 m/s^2 / 7.07e-6 m^2 = 99.9 kPa to the pressure of the air (A = pi (1.5 mm)^2). The four
dotted lines are the pressures of an open pot and of the cooker in Hanoi and on Fansipan (eq:bol-standard); each
meets the curve at the boiling point. The labels stand above their lines, at the left, where the plot is empty."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import P_KPA, T_C, boiling_point, standard

A = round(math.pi * 1.5e-3 ** 2, 8)
assert A == 7.07e-6
DP = 0.072 * 9.81 / A / 1000
assert round(DP, 1) == 99.9
P_HN, P_FS = round(standard(10.0), 2), round(standard(3143.0), 2)
assert (P_HN, P_FS) == (101.20, 68.86)
CASES = [("Fansipan, open pot", P_FS), ("Hanoi, open pot", P_HN), ("Fansipan, cooker", round(P_FS + 99.9, 2)),
         ("Hanoi, cooker", round(P_HN + 99.9, 2))]
assert [p for _, p in CASES] == [68.86, 101.20, 168.76, 201.10]
TB = [boiling_point(p) for _, p in CASES]
assert [round(t, 2) for t in TB] == [89.50, 99.94, 114.92, 120.38]
assert [round(t, 1) for t in TB] == [89.5, 99.9, 114.9, 120.4]

ALT = ("A graph of the saturation vapour pressure of water in kilopascals, from 0 to 280, against the temperature "
       "in degrees Celsius, from 60 to 130. The curve rises more and more steeply, from about 20 kPa at 60 °C to "
       "about 270 kPa at 130 °C. Four dotted horizontal lines run from the left to dots on the curve, each "
       "labelled above its line: Fansipan, open pot at 68.86 kPa; Hanoi, open pot at 101.2 kPa; Fansipan, cooker "
       "at 168.76 kPa; and Hanoi, cooker at 201.1 kPa. From each dot a dotted line drops to the temperature axis: "
       "at 89.5, 99.9, 114.9 and 120.4 °C.")

X0, X1, TOP = 60.0, 130.0, 280.0


@figure("b1-07-cooker-curve", size=(4.4, 2.8), aspect="auto", alt=ALT)
def cooker_curve(c):
    ph.plot_frame(c, X0, X1, 0, TOP, x="T", xunit="°C", y=r"p_\mathrm{s}", yunit="kPa",
                  xticks=[60, 70, 80, 90, 100, 110, 120, 130], yticks=[0, 40, 80, 120, 160, 200, 240, 280],
                  grid=False)
    for (name, p), tb in zip(CASES, TB):
        c.segment((X0, p), (tb, p), color="muted", width=0.6, dash="dotted")
        c.segment((tb, 0), (tb, p), color="muted", width=0.6, dash="dotted")
        c.point((tb, p), color="accent", r=1.8)
        c.text((X0 + 1.0, p), name, pos="above right")
    c.curve([(t, p) for t, p in zip(T_C, P_KPA) if X0 <= t <= X1], color="accent", width=1.4)
