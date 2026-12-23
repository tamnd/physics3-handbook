"""B1, Chapter 7, fig:bol-lab-boil, lab:bol-boil. The sample record of the boiling lab: the boiling point of water
against the pressure of the air. The curve is the boiling point of the data (data/B1/water-properties through
_b1_07). The dots are SIMULATED readings: eight pairs of a barometer reading and a thermometer reading, four in Hanoi,
two in Đà Lạt and two on Fansipan, made up for the sample record (no kit measured them). The asserts check the
numbers that the text prints: the mean and the sample standard deviation of T - T_b(p), and the latent heat of a
least-squares line of ln p against 1/T, L_v = -slope R / M_w, with its standard error."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_07 import M_W, R, boiling_point

READ = {"Hanoi": [(100.66, 99.9), (100.95, 99.9), (101.51, 100.1), (101.88, 100.0)],
        "Đà Lạt": [(84.31, 94.7), (84.94, 94.9)],
        "Fansipan": [(68.55, 89.2), (69.20, 89.8)]}
PTS = [pt for v in READ.values() for pt in v]
D = [t - boiling_point(p) for p, t in PTS]
N = len(D)
MEAN = sum(D) / N
SD = math.sqrt(sum((d - MEAN) ** 2 for d in D) / (N - 1))
assert N == 8 and round(MEAN, 2) == -0.04 and round(SD, 2) == 0.15

X = [1 / (t + 273.15) for _, t in PTS]
Y = [math.log(p) for p, _ in PTS]
XM, YM = sum(X) / N, sum(Y) / N
SXX = sum((x - XM) ** 2 for x in X)
SLOPE = sum((x - XM) * (y - YM) for x, y in zip(X, Y)) / SXX
RES = [y - YM - SLOPE * (x - XM) for x, y in zip(X, Y)]
SE = math.sqrt(sum(r * r for r in RES) / (N - 2) / SXX)
LV, LV_SE = -SLOPE * R / M_W / 1000, SE * R / M_W / 1000
assert round(LV) == 2287 and round(LV_SE) == 31

ALT = ("A graph of the boiling point of water in degrees Celsius, from 88 to 102, against the pressure of the air "
       "in kilopascals, from 65 to 105. A solid curve rises from about 88 °C at 65 kPa to about 101 °C at "
       "105 kPa, bending down a little. Three groups of dots lie on or close to the curve: four labelled Hanoi "
       "near 101 kPa and 100 °C, two labelled Đà Lạt near 84.6 kPa and 94.8 °C, and two labelled Fansipan near "
       "68.9 kPa and 89.5 °C. A dot at the top left explains the dots: simulated readings.")

LABEL = {"Hanoi": ((101.0, 99.45), "below right"), "Đà Lạt": ((85.3, 94.6), "below right"),
         "Fansipan": ((69.7, 89.0), "right")}


@figure("b1-07-lab-boil", size=(4.4, 2.8), aspect="auto", alt=ALT)
def lab_boil(c):
    ph.plot_frame(c, 65, 105, 88, 102, x="p", xunit="kPa", y=r"T_\mathrm{b}", yunit="°C",
                  xticks=[65, 70, 75, 80, 85, 90, 95, 100, 105], yticks=[88, 90, 92, 94, 96, 98, 100, 102],
                  grid=False)
    c.curve([(p / 4, boiling_point(p / 4)) for p in range(260, 421)], color="accent", width=1.4)
    for name, pts in READ.items():
        for pt in pts:
            c.point(pt, color="ink", r=1.6)
        at, pos = LABEL[name]
        c.text(at, name, pos=pos)
    c.point((66.5, 101.0), color="ink", r=1.6)
    c.text((67.0, 101.0), "simulated readings", pos="right")
