"""A1, Chapter 4, fig:tel-telescopes-spectrum. Eight telescopes on one axis of wavelength, from 1 am to 10 m on a log
scale: five in space above the dotted line, three on the ground below it. Each bar spans the band of the telescope;
its label gives the mirror (or dish), the year of launch or first light, and the orbit or the site.

The bands, mirrors, years and orbits are those of _a1_04.SPACE and _a1_04.GROUND: Fermi LAT from below 20 MeV to
more than 300 GeV (atwood2009), Chandra from 0.08 to 10 keV (weisskopf2002), Hubble from 115 to 2500 nm
(nasahubble2026), JWST from 0.6 to 28 um (gardner2023), Herschel from 55 to 671 um (pilbratt2010), Rubin from 320 to
1050 nm (ivezic2019, noirlab2025), ALMA from 0.3 to 10 mm (wootten2009, eso2013) and FAST from 70 MHz to 3 GHz
(nan2011, jiang2019). The shaded columns are the windows of fig:tel-atmos-opacity: dark where the air is clear (300
nm to 1 um, 1 cm to 20 m), light where it is partly clear from a high, dry site (the infrared windows from 1 to 25
um, and 0.3 to 10 mm). Schematic edges.
"""

import math

import _a1_04 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X0, X1 = -18.0, 1.0
CLEAR = [(-6.52, -6.0), (-2.0, 1.0)]
PARTLY = [(-6.0, -4.6), (-3.52, -2.0)]
SPACE_ROWS = (9, 8, 7, 6, 5)
GROUND_ROWS = (3, 2, 1)
LABEL_LEFT = {"Herschel", "Rubin", "ALMA", "FAST"}
L = math.log10

# every ground telescope works inside a window of the air; every space telescope reaches outside the clear windows
for _, (a, b), *_ in k.GROUND:
    assert any(lo - 0.05 <= L(a) and L(b) <= hi + 0.05 for lo, hi in CLEAR + PARTLY), (a, b)
assert round(L(k.SPACE[0][1][0]), 1) == -17.4 and round(L(k.GROUND[2][1][1]), 2) == 0.63


def words(row) -> str:
    name, _, aperture, year, place, _ = row
    return ", ".join(s for s in (f"{name} {aperture}".strip(), str(year), place) if s)


ALT = ("A chart with a log axis of wavelength from 1 attometre to 10 metres, and the bands gamma, X-ray, ultraviolet, "
       "visible, infrared and radio along the top. Shaded columns mark where the air lets light through: dark from "
       "300 nanometres to 1 micrometre and from 1 centimetre to 20 metres, light for the partly clear infrared and "
       "millimetre windows. Above a dotted line, five telescopes in space are drawn as bars over their bands: Fermi "
       "LAT, launched 2008, orbit 565 km, in the gamma rays; Chandra, 1999, an orbit out to 140 000 km, in the "
       "X-rays; Hubble, 2.4 m, 1990, 483 km, from the ultraviolet to the near infrared; JWST, 6.5 m, 2021, at L2, "
       "in the infrared; Herschel, 3.5 m, 2009, at L2, in the far infrared. Below the line, three telescopes on the "
       "ground, each inside a window: Rubin, 8.4 m, 2025, Cerro Pachon, in the optical; ALMA, 66 dishes, 2013, "
       "5000 m, in the millimetre window; FAST, 500 m, 2016, Guizhou, in the radio window.")


@figure("a1-04-telescopes-spectrum", size=(FULL, 3.2), aspect="auto", alt=ALT)
def telescopes_spectrum(c):
    f = ph.Frame(c, (X0, X1), (0, 10.6))
    f.axes(r"\lambda", "", "", "", xticks=[-18, -15, -12, -9, -6, -3, 0],
           xticklabels=[r"1\,\mathrm{am}", r"1\,\mathrm{fm}", r"1\,\mathrm{pm}", r"1\,\mathrm{nm}", r"1\,\mu\mathrm{m}",
                        r"1\,\mathrm{mm}", r"1\,\mathrm{m}"], yticks=[], grid=False, over=(0.5, 0))
    for spans, kk in ((CLEAR, 0.72), (PARTLY, 0.87)):
        for a, b in spans:
            c.region([f(a, 0), f(b, 0), f(b, 9.8), f(a, 9.8)], color="series3", k=kk)
    # the bands along the top
    y0 = 10.0
    c.path([f(X0, y0), f(X1, y0)], color="muted", width=style.CONSTR)
    bands = [(X0, -11.0, "gamma"), (-11.0, -8.0, "X-ray"), (-8.0, -6.4, "UV"), (-6.15, -3.0, "infrared"),
             (-3.0, X1, "radio")]
    for a, b, name in bands:
        c.path([f(a, y0 - 0.15), f(a, y0 + 0.15)], color="muted", width=style.CONSTR)
        c.text(f((a + b) / 2, y0), name, pos="above", gap=2)
    c.path(f.pts([-6.4, -6.15], [y0, y0]), color="series3", width=3.0)
    # space above the dotted line, ground below
    c.path([f(X0, 4.0), f(X1, 4.0)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(X0, 5.6), "in space", pos="right", gap=2, color="mutedtext")
    c.text(f(X0, 3.0), "on the ground", pos="right", gap=2, color="mutedtext")
    for rows, ys, col in ((k.SPACE, SPACE_ROWS, "series1"), (k.GROUND, GROUND_ROWS, "series1")):
        for row, y in zip(rows, ys):
            a, b = row[1]
            c.path([f(L(a), y), f(L(b), y)], color=col, width=4.0)
            left = row[0] in LABEL_LEFT
            c.text(f(L(a), y) if left else f(L(b), y), words(row), pos="left" if left else "right", gap=3,
                   halo=True)
    # the key of the shading
    for x, kk, name in ((-17.7, 0.72, "air clear"), (-13.5, 0.87, "partly clear")):
        c.region([f(x, 0.75), f(x + 0.5, 0.75), f(x + 0.5, 1.25), f(x, 1.25)], color="series3", k=kk, edge="muted",
                 width=style.CONSTR)
        c.text(f(x + 0.5, 1.0), name, pos="right", gap=2)
