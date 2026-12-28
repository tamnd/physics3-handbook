"""R1, Chapter 2, fig:pst-gamma and the table of sec:pst-light-clock. The Lorentz factor of eq:pst-gamma.

(a) gamma against beta from 0 to 0.995, with dots at beta = 0.6, 0.8, 0.9 and 0.99 (gamma = 1.25, 1.67, 2.29 and
7.09) and the line beta = 1 dashed.
(b) gamma - 1 against beta on log scales, from 1e-8 to 1 (gamma_m1 of _r1_02, which keeps its digits at small beta),
with the bodies of the table: a car at 30 m/s, an airliner at 250 m/s, a GPS satellite at 3.87 km/s and a muon at
0.998c. The dashed black line is beta^2/2 (eq:pst-gamma-small), drawn on top of the curve up to beta = 1; it is within
one percent of the curve below beta = 0.1 and leaves it near beta = 1. The car, the airliner and GPS are labelled
below right of their dots; the vertical axis starts at 10^-17,
one unit below its lowest tick, so that the label of the car clears the x axis.
"""

import math

from _r1_02 import C, gamma, gamma_m1

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DOTS = ((0.6, "1.25"), (0.8, "1.67"), (0.9, "2.29"), (0.99, "7.09"))
for b, s in DOTS:
    assert f"{gamma(b):.2f}" == s
BODIES = (("car", 30 / C), ("airliner", 250 / C), ("GPS", 3870 / C), ("muon", 0.998))
assert f"{gamma_m1(30 / C):.1e}" == "5.0e-15" and f"{gamma_m1(250 / C):.1e}" == "3.5e-13"
assert f"{gamma_m1(3870 / C):.1e}" == "8.3e-11" and f"{gamma(0.998):.1f}" == "15.8"
assert abs(gamma_m1(0.1) / 0.005 - 1) < 0.01

ALT = ("Two graphs side by side. The first shows the Lorentz factor gamma against beta from 0 to 1. The curve starts "
       "at 1, is 1.25 at beta 0.6, 1.67 at 0.8 and 2.29 at 0.9, where dots mark it, and rises steeply to 7.09 at "
       "0.99, beside a dashed vertical line at beta equal to 1. The second shows gamma minus 1 against beta on log "
       "scales, from 10 to the minus 8 to 1 across and from 10 to the minus 16 to 100 up. The curve is a straight "
       "line of slope 2 that bends up near beta equal to 1. A dashed black line, beta squared over 2, lies on it at "
       "small beta and runs straight on to beta equal to 1, where the curve leaves it. Dots mark a car at 5 times 10 to the minus 15, an airliner at 3.5 times 10 to the minus 13, a GPS "
       "satellite at 8.3 times 10 to the minus 11 and a muon at 0.998 c, at 14.8.")


@figure("r1-02-gamma", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def gamma_plot(a, b):
    f = ph.Frame(a, (0, 1), (0, 8), box=(0, 0, 2.2, 1.8))
    f.axes(r"\beta", r"\gamma", "", "", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 2, 4, 6, 8])
    a.path([f(1.0, 0.0), f(1.0, 8.0)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(gamma, 0, 0.995, color="accent", n=400)
    for x, s in DOTS:
        f.point(x, gamma(x), color="accent", r=2.2)
        a.label(f(x, gamma(x)), s, pos="above left" if x < 0.95 else "left", gap=3)
    a.caption = "the Lorentz factor"
    g = ph.Frame(b, (-8, 0), (-17, 2), box=(0, 0, 2.2, 1.8))
    g.axes(r"\beta", r"\gamma - 1", "", "", xticks=[-8, -6, -4, -2, 0],
           xticklabels=[r"10^{-8}", r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"],
           yticks=[-16, -12, -8, -4, 0], yticklabels=[r"10^{-16}", r"10^{-12}", r"10^{-8}", r"10^{-4}", "1"])
    g.curve(lambda x: math.log10(gamma_m1(10 ** x)), -8, math.log10(0.998), color="accent", n=300)
    g.curve(lambda x: 2 * x - math.log10(2), -8, 0, color="ink", width=style.VECTOR, dash="dashed")
    b.label(g(-2.0, -4.0 - math.log10(2)), r"\beta^2/2", pos="below right", color="ink", gap=3)
    for name, beta in BODIES:
        x, y = math.log10(beta), math.log10(gamma_m1(beta))
        g.point(x, y, color="accent", r=2.2)
        b.text(g(x, y), name, pos="left" if name == "muon" else "below right", gap=4)
    b.caption = "its excess over 1"
