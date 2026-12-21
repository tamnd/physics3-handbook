"""A1, Chapter 1, fig:sky-star-distances. The distances of twenty bright stars on a log scale in light-years.

The distances are rounded from the tables of the brightest and the nearest stars of OpenStax Astronomy 2e
(fraknoi2022), which rest on the parallaxes of Hipparcos: Alpha Centauri 4.4, Sirius 8.6, Procyon 11.4, Altair 17,
Vega 25, Pollux 34, Arcturus 37, Capella 43, Aldebaran 65, Regulus 79, Achernar 140, Spica 250, Bellatrix 250, Canopus
310, Acrux 320, Hadar 390, Antares 550, Betelgeuse 640, Rigel 860 and Deneb 2600. The distances of Betelgeuse, Antares
and Deneb are uncertain by 20 percent or more; a grey bar marks 20 percent either way of them, the least that the
caption gives. The size of each dot is the V magnitude of the Bright Star Catalogue, through star() of _a1_01.
"""

import math

import _a1_01 as k

from phb.figlib import FULL, figure, style

# (name, distance in light-years, uncertain)
DIST = [
    ("Alpha Centauri", 4.4, False), ("Sirius", 8.6, False), ("Procyon", 11.4, False), ("Altair", 17, False),
    ("Vega", 25, False), ("Pollux", 34, False), ("Arcturus", 37, False), ("Capella", 43, False),
    ("Aldebaran", 65, False), ("Regulus", 79, False), ("Achernar", 140, False), ("Spica", 250, False),
    ("Bellatrix", 250, False), ("Canopus", 310, False), ("Acrux", 320, False), ("Hadar", 390, False),
    ("Antares", 550, True), ("Betelgeuse", 640, True), ("Rigel", 860, False), ("Deneb", 2600, True),
]
MAG = {n: k.star_by_name(n)["vmag"] for n, _, _ in DIST}
assert len(DIST) == 20 and [d for _, d, _ in DIST] == sorted(d for _, d, _ in DIST)
assert DIST[0][1] == 4.4 and DIST[-1][1] == 2600 and 550 < DIST[-1][1] / DIST[0][1] < 650   # a factor of about 600
assert dict((n, d) for n, d, _ in DIST)["Bellatrix"] == 250 and dict((n, d) for n, d, _ in DIST)["Rigel"] == 860
assert {n for n, _, u in DIST if u} == {"Betelgeuse", "Antares", "Deneb"}
U = math.log10(1.2)
X1 = 4.0

ALT = ("Twenty bright stars, one to a row, on a horizontal axis of distance in light-years with a log scale from 1 to "
       "10 000. From the top: Alpha Centauri 4.4, Sirius 8.6, Procyon 11.4, Altair 17, Vega 25, Pollux 34, Arcturus "
       "37, Capella 43, Aldebaran 65, Regulus 79, Achernar 140, Spica 250, Bellatrix 250, Canopus 310, Acrux 320, "
       "Hadar 390, Antares 550, Betelgeuse 640, Rigel 860 and Deneb 2600. Grey bars on Antares, Betelgeuse and "
       "Deneb mark their uncertain distances. The dots are larger for the brighter stars.")


@figure("a1-01-star-distances", size=(FULL, 3.4), aspect="auto", alt=ALT)
def star_distances(c):
    n = len(DIST)
    y0 = 0.0
    c.view(-0.12, X1 + 0.62, y0 - 1.9, n + 0.6)
    for e in range(0, 5):
        c.path([(e, y0), (e, n + 0.5)], color="light", width=style.GRID, layer=0)
    c.path([(0, y0), (X1 + 0.25, y0)], color="ink", width=style.AXIS, arrow="->")
    for e in range(0, 5):
        c.tick((e, y0), (0, 1))
        c.label((e, y0), "10\\,000" if e == 4 else str(10 ** e), pos="below", gap=2.6, tick=True)
        if e < 4:
            for m in (2, 3, 4, 5, 6, 7, 8, 9):
                c.tick((e + math.log10(m), y0), (0, 1), length=1.6)
    c.label((X1 + 0.25, y0), r"d\ (\mathrm{ly})", pos="right", gap=2)
    c.path([(2.6, 16), (2.6 + 2 * U, 16)], color="muted", width=1.6)
    c.text((2.6 + 2 * U, 16), "uncertain by 20 percent or more", pos="right", gap=3, color="muted")
    for i, (name, d, unc) in enumerate(DIST):
        y = n - i
        x = math.log10(d)
        c.path([(0, y), (x, y)], color="light", width=style.GRID, dash="dotted")
        if unc:
            c.path([(x - U, y), (x + U, y)], color="muted", width=1.6)
        k.star(c, (x, y), MAG[name])
        c.text((x + (U if unc else 0.0), y), f"{name} {d:g}", pos="right", gap=k.star_r(MAG[name]) + 2.0)
