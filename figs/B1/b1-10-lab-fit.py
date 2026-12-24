"""B1, Chapter 10, fig:col-lab-fit, Section 6 (the lab). Simulated readings of the lab, not measurements: the red
edge (700 nm, phi = 42.4 degrees from _b1_10.bow) of a glass 7 cm across, s_0 = 4.09 cm, plus a random error of
about 2 mm, rounded to 1 mm; the rows are typed here as printed in the table of the lab. The line is the least
squares line, slope 0.920(12), intercept 4.02 cm; arctan 0.920 = 42.6 degrees, uncertainty 0.4 degrees."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the distance s in centimetres, from 0 to 21, against the distance d in centimetres, from 0 to "
       "18. A note at the top left says simulated readings. Five dots with short error bars, at d equal to 8, 10, "
       "12, 14 and 16 and y from 11.4 to 18.7, lie close to a straight line. The line is labelled slope 0.920 and "
       "meets the vertical axis at 4.0 centimetres, labelled s zero.")

ROWS = [(8, 11.4), (10, 13.2), (12, 15.0), (14, 17.0), (16, 18.7)]
N = len(ROWS)
MX = sum(d for d, _ in ROWS) / N
MY = sum(y for _, y in ROWS) / N
SXX = sum((d - MX) ** 2 for d, _ in ROWS)
S = sum((d - MX) * (y - MY) for d, y in ROWS) / SXX
C = MY - S * MX
VAR = sum((y - S * d - C) ** 2 for d, y in ROWS) / (N - 2)
DS = math.sqrt(VAR / SXX)
PHI = math.degrees(math.atan(S))
DPHI = math.degrees(DS / (1 + S * S))
assert round(S, 3) == 0.920 and round(DS, 3) == 0.012 and round(C, 1) == 4.0
assert round(PHI, 1) == 42.6 and round(DPHI, 1) == 0.4


@figure("b1-10-lab-fit", size=(4.4, 2.8), aspect="auto", alt=ALT)
def lab_fit(c):
    ph.plot_frame(c, 0, 18.5, 0, 21.5, x="d", xunit="cm", y="s", yunit="cm", xticks=[0, 4, 8, 12, 16],
                  yticks=[0, 5, 10, 15, 20], grid=True)
    c.segment((0, C), (17.5, C + 17.5 * S), color="accent", width=1.0)
    ph.errorbars(c, [d for d, _ in ROWS], [y for _, y in ROWS], yerr=0.2)
    c.label((13, C + 13 * S), r"\text{slope } 0.920", pos="below right", halo=True)
    c.point((0, C), r=2.0, color="accent")
    c.label((0, C), r"s_0 = 4.0\,\mathrm{cm}", pos="below right", halo=True)
    c.text((0.6, 20.8), "simulated readings", pos="below right", halo=True)
