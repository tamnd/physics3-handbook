"""Q1, Chapter 3, fig:bbr-isochromat. The residual rays of rock salt, 51.2 micrometres: the deflections that
Rubens and Kurlbaum observed for a black body at temperatures from 85 K to 1773 K (data/Q1/rubens-kurlbaum1901,
Table II), with the Rayleigh-Jeans law (a straight line through zero at 293 K, the temperature of the detector) and
Wien's law of 1896 with today's constant c2, both on the scale of the paper: 0 at 293 K and 132 at 1273 K.

The program checks the numbers of the text and the alt text: the Rayleigh-Jeans values 31.0, 64.7, 98.3, 165.7 and
199.3 against the observed 31.0, 64.5, 98.1, 164.5 and 196.8; the Rayleigh-Jeans value -28.0 at 85 K against the
observed -20.6; Wien's 148.2 at 1773 K and its limit 194.5 at high temperature.
"""

import math

from _q1_03 import C2, isochromat, rubens

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = rubens("rocksalt")
TH = C2 / 51.2e-6
assert round(TH) == 281


def rj(t: float) -> float:
    return isochromat(lambda x: x, t)


def wien(t: float) -> float:
    return isochromat(lambda x: math.exp(-TH / x), t)


OBS = {p["T_K"]: p["E_obs"] for p in PTS}
assert [f"{rj(t):.1f}" for t in (523, 773, 1023, 1523, 1773)] == ["31.0", "64.7", "98.3", "165.7", "199.3"]
assert [OBS[t] for t in (523, 773, 1023, 1523, 1773)] == [31.0, 64.5, 98.1, 164.5, 196.8]
assert f"{rj(85):.1f}" == "-28.0" and OBS[85] == -20.6
assert f"{wien(1773):.1f}" == "148.2"
LO, HI = 100.0, 293.0
for _ in range(60):
    MID = (LO + HI) / 2
    LO, HI = (MID, HI) if wien(MID) < -40 else (LO, MID)
T_LOW = HI
assert 193 < T_LOW < 210 and abs(wien(T_LOW) + 40) < 1e-6
W_INF = 132 * (1 - math.exp(-TH / 293)) / (math.exp(-TH / 1273) - math.exp(-TH / 293))
assert f"{W_INF:.1f}" == "194.5"

ALT = ("A plot of the deflection, from minus 40 to 210, against the temperature of the black body from 0 to 1800 K. "
       "Nine points: minus 20.6 at 85 K, minus 11.8 at 193 K, 0 at 293 K, then 31, 64.5, 98.1, 132, 164.5 and "
       "196.8 at 523 to 1773 K. A straight line labelled Rayleigh-Jeans passes through 0 at 293 K and through the "
       "points above 500 K, and falls a little below the point at 85 K. A dashed curve labelled Wien passes "
       "through the same points at 293 K and 1273 K but bends over: it is above the points at 523 to 1023 K and "
       "reaches only 148 at 1773 K. Below 293 K the dashed curve falls fast and leaves the plot at minus 40 near "
       "200 K.")


@figure("q1-03-isochromat", size=(WIDE, 2.6), alt=ALT)
def isochromat_fig(c):
    g = ph.Frame(c, (0, 1800), (-40, 210), box=(0, 0, 6.0, 3.6))
    g.axes("T", "E", "K", "", xticks=[0, 300, 600, 900, 1200, 1500, 1800], yticks=[-40, 0, 40, 80, 120, 160, 200])
    c.segment(g(0, 0), g(1800, 0), color="muted", width=style.CTRL)
    g.curve(rj, 0, 1800, color="series1", width=style.VECTOR)
    c.text(g(1350, 195), "Rayleigh-Jeans", pos="left", size="footnotesize", color="series1")
    g.curve(wien, T_LOW, 1800, color="series2", width=style.VECTOR, dash="dashed")
    c.text(g(1500, 135), "Wien", pos="below right", size="footnotesize", color="series2")
    for t, e in OBS.items():
        g.point(t, e, color="ink", r=2.0)
