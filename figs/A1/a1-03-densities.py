"""A1, Chapter 3, fig:kep-densities. The mean density of the planets, three dwarf planets and the Moon against their
mean radius, on a logarithmic scale of the radius. The values are those of the JPL pages of planetary physical
parameters (planets and dwarf planets) and of satellite physical parameters (the Moon), read on 22 December 2026:
the mean radius in km and the bulk density in g/cm3, here in kg/m3.

The rocky planets have 3900 to 5500 kg/m3, the giants 690 to 1640 kg/m3, and the dwarf planets of ice and rock
1850 to 2300 kg/m3. Saturn is less dense than water. Earth is the densest body of the Solar System.
"""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

# name: (mean radius km, density kg/m3, kind)
BODIES = {
    "Mercury": (2439.4, 5428.9, "planet"), "Venus": (6051.8, 5243, "planet"), "Earth": (6371.0084, 5513.4, "planet"),
    "Mars": (3389.50, 3934.0, "planet"), "Jupiter": (69911, 1326.2, "planet"), "Saturn": (58232, 687.1, "planet"),
    "Uranus": (25362, 1270, "planet"), "Neptune": (24622, 1638, "planet"),
    "Ceres": (469.7, 2162, "dwarf"), "Pluto": (1188.3, 1853, "dwarf"), "Eris": (1200, 2300, "dwarf"),
    "Moon": (1737.4, 3344, "moon"),
}
# the numbers of the text
assert max(BODIES, key=lambda n: BODIES[n][1]) == "Earth"
assert min(BODIES, key=lambda n: BODIES[n][1]) == "Saturn" and BODIES["Saturn"][1] < 1000
# the density from the mass and the radius, for the Earth: 5.97217e24 kg in a ball of 6371.0084 km
assert abs(5.97217e24 / (4 / 3 * math.pi * 6371.0084e3 ** 3) - 5513.4) < 0.5
# Jupiter: 1898.125e24 kg in a ball of 69911 km
assert abs(1898.125e24 / (4 / 3 * math.pi * 69911e3 ** 3) - 1326.2) < 0.5

POS = {"Mercury": "left", "Venus": "below", "Earth": "above", "Mars": "right", "Jupiter": "above",
       "Saturn": "below left", "Uranus": "left", "Neptune": "above left", "Ceres": "above", "Pluto": "below",
       "Eris": "above", "Moon": "right"}

ALT = ("A graph of the mean density, in kilograms per cubic metre, against the mean radius on a logarithmic scale "
       "from 300 to 100 000 kilometres. The four rocky planets sit high, between 3900 and 5500, with the Earth the "
       "highest. The Moon is at 3300. The four giant planets sit low on the right, between 700 for Saturn and 1600 "
       "for Neptune, with a dotted line for water at 1000 that only Saturn falls below. The dwarf planets Ceres, "
       "Pluto and Eris, drawn as open circles, sit at the left between 1800 and 2300.")

X0, X1 = math.log10(300), math.log10(100000)


@figure("a1-03-densities", size=(4.1, 2.4), aspect="auto", alt=ALT)
def densities(c):
    f = ph.Frame(c, (X0, X1), (0, 6500), box=(0, 0, 3.7, 1.9))
    xt = [500, 1000, 5000, 10000, 50000]
    f.axes("R", r"\rho", "km", "kg/m^3", xticks=[math.log10(x) for x in xt],
           xticklabels=["500", "1000", "5000", "10\\,000", "50\\,000"], yticks=[0, 2000, 4000, 6000], grid=False)
    c.path([f(X0, 1000), f(X1, 1000)], color="muted", width=0.5, dash="dotted")
    c.text(f(math.log10(330), 1000), "water", pos="above right", gap=1, color="mutedtext")
    for n, (r, rho, kind) in BODIES.items():
        p = f(math.log10(r), rho)
        if kind == "dwarf":
            c.point(p, r=2.4, hollow=True)
        else:
            c.point(p, r=2.2, color="accent" if kind == "planet" else "ink")
        c.text(p, n, pos=POS[n], gap=3)
