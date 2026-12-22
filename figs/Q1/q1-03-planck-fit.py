"""Q1, Chapter 3, fig:bbr-planck-fit. The readings of Rubens and Kurlbaum for rock salt at 51.2 um
(data/Q1/rubens-kurlbaum1901, Table II) with Planck's law, today's c2, on the scale of the paper (0 at 293 K and 132
at 1273 K), and the Rayleigh-Jeans line.

The program checks the numbers of the text: Planck -22.47 at 85 K, 30.21 at 523 K and 200.33 at 1773 K; the
Rayleigh-Jeans line -28.02 at 85 K; the two laws within 1 of each other from 293 K to 1773 K.
"""

import math

from _q1_03 import C2, isochromat, rubens

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = rubens("rocksalt")
TH = C2 / 51.2e-6


def planck(t: float) -> float:
    return isochromat(lambda x: 1 / math.expm1(TH / x), t)


def rj(t: float) -> float:
    return isochromat(lambda x: x, t)


assert [f"{planck(t):.2f}" for t in (85, 523, 1773)] == ["-22.47", "30.21", "200.33"]
assert f"{rj(85):.2f}" == "-28.02"
assert all(abs(planck(t) - rj(t)) < 1 for t in list(range(293, 1773, 10)) + [1773])

ALT = ("A plot of the deflection, from minus 40 to 210, against the temperature of the black body from 0 to 1800 K. "
       "Nine points: minus 20.6 at 85 K, minus 11.8 at 193 K, 0 at 293 K, then 31, 64.5, 98.1, 132, 164.5 and "
       "196.8 at 523 to 1773 K. A solid curve labelled Planck and a dashed straight line labelled Rayleigh-Jeans lie "
       "on top of each other above 293 K and pass near all the points there. Below 293 K the Planck curve bends "
       "up and passes near the points at 193 K and 85 K, while the dashed line goes on straight, to minus 28 at "
       "85 K and minus 40 at 0 K.")


@figure("q1-03-planck-fit", size=(WIDE, 2.6), alt=ALT)
def planck_fit(c):
    g = ph.Frame(c, (0, 1800), (-40, 210), box=(0, 0, 6.0, 3.6))
    g.axes("T", "E", "K", "", xticks=[0, 300, 600, 900, 1200, 1500, 1800], yticks=[-40, 0, 40, 80, 120, 160, 200])
    c.segment(g(0, 0), g(1800, 0), color="muted", width=style.CTRL)
    g.curve(rj, 0, 1800, color="series2", width=style.VECTOR, dash="dashed")
    c.text(g(1350, 195), "Rayleigh-Jeans", pos="left", size="footnotesize", color="series2")
    g.curve(planck, 40, 1800, color="series1", width=style.VECTOR)
    c.text(g(420, -18), "Planck", pos="right", size="footnotesize", color="series1")
    for p in PTS:
        g.point(p["T_K"], p["E_obs"], color="ink", r=2.0)
