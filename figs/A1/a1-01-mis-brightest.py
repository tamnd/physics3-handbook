"""A1, Chapter 1, fig:sky-mis-brightest. The 20 brightest stars of the night sky and Polaris by their V magnitude, with
the brightness relative to Polaris on a second scale.

The magnitudes are those of the Bright Star Catalogue (hoffleit1991) in data/A1/bright-stars, read with stars() of
_a1_01. The brightness relative to Polaris is 10^(0.4 (2.02 - V)): Sirius, at -1.46, is 24.7 times as bright, about
25. The rank is the place of each star in the catalogue of the 60 brightest, in order of V; Polaris comes 48th, about
the fiftieth, as the text says.
"""

import math

import _a1_01 as k

from phb.figlib import WIDE, figure, style

ALL = sorted((s for s in k.stars() if s["name"]), key=lambda s: s["vmag"])
TOP = ALL[:20]
POLARIS = k.star_by_name("Polaris")
RANK = 1 + sum(1 for s in k.stars() if s["vmag"] < POLARIS["vmag"])
VP = POLARIS["vmag"]


def ratio(v: float) -> float:
    return 10 ** (0.4 * (VP - v))


def mag(r: float) -> float:
    return VP - 2.5 * math.log10(r)


assert TOP[0]["name"] == "Sirius" and abs(TOP[0]["vmag"] + 1.46) < 1e-9 and abs(VP - 2.02) < 1e-9
assert round(ratio(TOP[0]["vmag"])) == 25
assert 45 <= RANK <= 52
assert {s["name"] for s in TOP[-2:]} == {"Mimosa", "Deneb"} and TOP[-1]["vmag"] < VP

ALT = ("The 20 brightest stars of the night sky and Polaris, one to a row, on a horizontal axis of V magnitude from "
       "minus 2 to 2.5, brighter to the left; a second axis along the top gives the brightness relative to Polaris, "
       "1, 2, 5, 10 and 25. From the top: Sirius at minus 1.46, Canopus, Alpha Centauri, Arcturus, Vega, Capella, "
       "Rigel, Procyon, Achernar, Betelgeuse, Hadar, Acrux, Altair, Aldebaran, Antares, Spica, Pollux, Fomalhaut, "
       "Mimosa and Deneb at 1.25. After a gap, Polaris, the 48th, at 2.02. Sirius is 25 times as bright as Polaris.")

X0, X1 = -2.0, 2.5


@figure("a1-01-mis-brightest", size=(WIDE, 3.6), aspect="auto", alt=ALT)
def mis_brightest(c):
    rows = [(i + 1, s) for i, s in enumerate(TOP)] + [(RANK, POLARIS)]
    n = len(TOP) + 2
    ybot, ytop = -0.6, n + 0.2
    c.view(X0 - 2.0, X1 + 0.3, ybot - 1.6, ytop + 1.9)
    for v in (-2, -1, 0, 1, 2):
        c.path([(v, ybot), (v, ytop)], color="light", width=style.GRID, layer=0)
    # the axis of the magnitude along the bottom, the brightness relative to Polaris along the top
    c.path([(X0, ybot), (X1, ybot)], color="ink", width=style.AXIS)
    c.path([(X0, ytop), (X1, ytop)], color="ink", width=style.AXIS)
    for v in (-2, -1, 0, 1, 2):
        c.tick((v, ybot), (0, 1))
        c.label((v, ybot), f"{v}" if v >= 0 else f"-{-v}", pos="below", gap=2.6, tick=True)
    for v in (-1.5, -0.5, 0.5, 1.5):
        c.tick((v, ybot), (0, 1), length=1.6)
    c.label(((X0 + X1) / 2, ybot - 0.95), "V", pos="below", gap=1)
    for r in (1, 2, 5, 10, 25):
        c.tick((mag(r), ytop), (0, 1))
        c.label((mag(r), ytop), str(r), pos="above", gap=2.6, tick=True)
    c.text(((X0 + X1) / 2, ytop + 1.0), "brightness relative to Polaris", pos="above", gap=1)
    for rank, s in rows:
        y = n - rank if rank <= len(TOP) else 0.2
        polaris = s is POLARIS
        col = "accent" if polaris else "ink"
        c.path([(X0, y), (s["vmag"], y)], color="light", width=style.GRID, dash="dotted")
        k.star(c, (s["vmag"], y), s["vmag"], color=col)
        c.text((X0, y), s["name"], pos="left", gap=3, color=col)
        c.label((X0 - 1.95, y), str(rank), pos="right", gap=0, tick=True, color="muted")
    c.label((X0 - 1.85, 1.2), r"\vdots", pos="center", gap=0, color="muted")
