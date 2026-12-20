"""M1, Chapter 11, fig:escape-speed-bodies. The escape speed from the surface of the planets, the Moon and Pluto, on
a log scale, from the Planetary Fact Sheet of NASA (refs/williams2026.yaml, updated 13 November 2026). The program
checks each printed value against sqrt(2 G M / R) for the mass and the radius at the equator of the same sheet."""

import math

from _m1_11 import G, Frame

from phb.figlib import WIDE, figure, style, tint

# name, mass (1e24 kg), diameter at the equator (km), escape speed (km/s), all from the fact sheet
BODIES = [
    ("Mercury", 0.330, 4879, 4.3), ("Venus", 4.87, 12104, 10.4), ("Earth", 5.97, 12756, 11.2),
    ("Moon", 0.073, 3475, 2.4), ("Mars", 0.642, 6792, 5.0), ("Jupiter", 1898, 142984, 59.5),
    ("Saturn", 568, 120536, 35.5), ("Uranus", 86.8, 51118, 21.3), ("Neptune", 102, 49528, 23.5),
    ("Pluto", 0.0130, 2376, 1.2),
]
for _n, _m, _d, _v in BODIES:
    _calc = math.sqrt(2 * G * _m * 1e24 / (_d * 500)) / 1e3
    assert abs(_calc / _v - 1) < 0.015, (_n, _calc, _v)     # the sheet rounds the masses to 3 digits

ALT = ("A bar chart of the escape speed from the surface, in kilometres per second, on a log scale from 1 to 100: "
       "Mercury 4.3, Venus 10.4, Earth 11.2, Moon 2.4, Mars 5.0, Jupiter 59.5, Saturn 35.5, Uranus 21.3, Neptune "
       "23.5 and Pluto 1.2. The bar of the Earth is in the accent colour.")


@figure("m1-11-escape-speed-bodies", size=(WIDE, 2.6), alt=ALT)
def bodies(c):
    n = len(BODIES)
    F = Frame(c, (1, 100), (n + 0.6, 0.3), (0, 0, 3.0, 2.2), logx=True)
    F.axes(xlabel="", xticks=[1, 10, 100], xticklabels=["1", "10", "100"], yticks=[], over=0.2)
    c.label((1.5, -0.24), r"v_\text{esc} / (\mathrm{km/s})", pos="below", gap=2)     # closer to the ticks than xlabelpos="below"
    for x in (2, 3, 5, 20, 30, 50):
        X = F(x, 1)[0]
        c.path([(X, 0), (X, 2.2)], color="light", width=style.GRID, layer=0)
    for i, (name, _m, _d, v) in enumerate(BODIES):
        y = i + 1
        col = "accent" if name == "Earth" else "muted"
        c.polygon([F(1, y - 0.32), F(v, y - 0.32), F(v, y + 0.32), F(1, y + 0.32)], fill=tint(col, 0.55),
                  color=col, width=style.CONSTR)
        c.text(F(1, y), name, pos="left", size="small", color="accent" if name == "Earth" else "ink")
        c.label(F(v, y), f"{v:.1f}", pos="right", size="small", gap=4, color="accent" if name == "Earth" else "ink")
