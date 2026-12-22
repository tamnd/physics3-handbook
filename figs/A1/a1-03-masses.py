"""A1, Chapter 3, fig:kep-masses. The masses of Jupiter, Saturn, the Earth and Pluto as fractions of the mass of the
Sun, on a logarithmic scale: Newton's values in the third edition of the Principia (1726, Book 3, Proposition 8),
1/1067, 1/3021 and 1/169 282, and the values of today. Newton's Earth is twice too heavy, mostly because he took the
solar parallax as 10.5 seconds of arc: the mass found from the Moon goes as the cube of the parallax, and
(10.5/8.794)^3 = 1.70.

The values of today: the masses of the planets and of Pluto from the JPL page of planetary physical parameters, the GM
of Charon, 106.1 km3/s2, from the JPL page of satellite physical parameters, and the mass of the Sun from the nominal
GM of IAU 2015, 1.3271244e20 m3/s2, with G = 6.67430e-11 (CODATA 2022).
"""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G = 6.67430e-11
MSUN = 1.3271244e20 / G
KG = {"Jupiter": 1898.125e24, "Saturn": 568.317e24, "Earth": 5.97217e24, "Pluto": 13024.6e18 + 106.1e9 / G}
TODAY = {n: m / MSUN for n, m in KG.items()}
NEWTON = {"Jupiter": 1 / 1067, "Saturn": 1 / 3021, "Earth": 1 / 169282}
# the numbers of the text
assert abs(MSUN - 1.98841e30) < 1e25
assert abs(1 / TODAY["Jupiter"] - 1047.6) < 0.05 and abs(1 / TODAY["Earth"] - 332946) < 1
assert abs(TODAY["Pluto"] - 7.35e-9) < 0.005e-9 and abs(106.1e9 / G / 13024.6e18 - 0.122) < 0.0005
assert abs(NEWTON["Jupiter"] / TODAY["Jupiter"] - 0.98) < 0.005
assert abs(NEWTON["Saturn"] / TODAY["Saturn"] - 1.16) < 0.005
assert abs(NEWTON["Earth"] / TODAY["Earth"] - 1.97) < 0.005 and abs((10.5 / 8.794) ** 3 - 1.70) < 0.005

ALT = ("A chart with four rows, Jupiter, Saturn, the Earth and Pluto, on a logarithmic scale of the mass as a "
       "fraction of the mass of the Sun, from one billionth to one hundredth. Dots give the values of today: "
       "Jupiter near one thousandth, Saturn near three ten-thousandths, the Earth near three millionths and Pluto "
       "near seven billionths. Open circles give Newton's values of 1726: on top of the dots for Jupiter and Saturn, "
       "and at twice the value of today for the Earth. Pluto has no open circle.")

ROWS = ("Jupiter", "Saturn", "Earth", "Pluto")


@figure("a1-03-masses", size=(5.1, 1.9), aspect="auto", alt=ALT)
def masses(c):
    f = ph.Frame(c, (-9.3, -2), (-0.6, 4.2))
    xt = [-9, -8, -7, -6, -5, -4, -3, -2]
    f.axes(r"M/M_\odot", "", "", "", xticks=xt, xticklabels=[f"10^{{{x}}}" for x in xt], yticks=[], grid=False)
    for i, n in enumerate(ROWS):
        y = 3 - i
        c.path([f(-9.3, y), f(-2, y)], color="light", width=0.4)
        c.text(f(math.log10(TODAY[n]), y), n, pos="above", gap=4)
        if n in NEWTON:
            c.point(f(math.log10(NEWTON[n]), y), r=3.2, hollow=True)
        c.point(f(math.log10(TODAY[n]), y), r=2.0)
    c.point(f(-9.0, 3.8), r=2.0)
    c.text(f(-9.0, 3.8), "today", pos="right", gap=4)
    c.point(f(-7.6, 3.8), r=3.2, hollow=True)
    c.text(f(-7.6, 3.8), "Newton, 1726", pos="right", gap=5)
