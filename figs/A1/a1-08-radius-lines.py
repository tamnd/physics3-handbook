"""A1, Chapter 8, fig:hrd-radius-lines. The diagram as luminosity against effective temperature, both on log scales,
with the temperature growing to the left. The dots joined by a line are the mean dwarfs of Pecaut and Mamajek (2013),
from O3 V to M8 V (DWARFS of _a1_08). The grey lines hold the stars of one radius, from 0.01 to 1000 solar radii, by
L = 4 pi R^2 sigma T^4 (eq:str-luminosity-radius): log L = 2 log R + 4 log T + constant, so each is a straight line
of slope -4 in this frame (L rises as T rises, to the left).

The named stars: the Sun (5772 K, 1 L_sun), Sirius A and Sirius B (Bond et al. 2017), Rigel (Przybilla et al. 2006,
table 3: 12 000 K, log L = 5.34) and Betelgeuse (3650 K, Levesque et al. 2005, with the luminosity of
ex:hrd-betelgeuse-luminosity, about 1.05e5 L_sun).

The program checks that each named star sits near the line of its own radius: Sirius B between 0.001 and 0.01 R_sun
lines (0.0081), Sirius A near 1.7, Rigel near 108, Betelgeuse near 800.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(50000), math.log10(2200)), (-4.5, 6.2)
BOX = (0.0, 0.0, 3.9, 3.3)
RADII = (0.001, 0.01, 0.1, 1, 10, 100, 1000)
TT = (40000, 20000, 10000, 5000, 3000)

B = t.betelgeuse()
STARS = [("Sun", t.T_SUN, 1.0, "below left"),
         ("Sirius A", t.SIRIUS_A["teff"], t.SIRIUS_A["lum"], "above right"),
         ("Sirius B", t.SIRIUS_B["teff"], t.SIRIUS_B["lum"], "right"),
         ("Rigel", t.RIGEL["teff"], 10 ** t.RIGEL["logl"], "right"),
         ("Betelgeuse", t.BETELGEUSE["teff"], B["lum"], "left")]
assert 0.0079 < t.radius(t.SIRIUS_B["lum"], t.SIRIUS_B["teff"]) < 0.0083
assert 1.68 < t.radius(t.SIRIUS_A["lum"], t.SIRIUS_A["teff"]) < 1.74
assert 100 < t.radius(10 ** t.RIGEL["logl"], t.RIGEL["teff"]) < 118
assert 780 < B["r"] < 840 and 1.0e5 < B["lum"] < 1.1e5

ALT = ("A graph of luminosity in solar units, on a log scale from 0.0001 at the bottom to a million at the top, against "
       "temperature on a log scale from 50 000 kelvin at the left to 2200 kelvin at the right. Seven grey parallel "
       "lines run from upper left to lower right, labelled 0.001, 0.01, 0.1, 1, 10, 100 and 1000 solar radii from the "
       "lower left to the upper right. A chain of blue dots, the main sequence, runs from hot bright stars at the upper "
       "left near 10 solar radii down to cool faint stars at the lower right near 0.1 solar radii. The Sun sits on it at "
       "5772 kelvin on the line of 1 solar radius, and Sirius A a little above it at 9845 kelvin. Sirius B sits far "
       "below at 25 000 kelvin, between the 0.001 and 0.01 lines. Rigel sits high at 12 000 kelvin near 100 solar "
       "radii, and Betelgeuse at the top right, at 3650 kelvin, near 1000 solar radii.")


def clip(r: float) -> list[tuple[float, float]]:
    """The two ends in the frame of the line of radius r (R_sun): y = log L = 2 log r + 4 (x - log T_sun)."""
    a = 2 * math.log10(r) - 4 * math.log10(t.T_SUN)
    pts = []
    for x in XR:
        y = a + 4 * x
        if YR[0] <= y <= YR[1]:
            pts.append((x, y))
    for y in YR:
        x = (y - a) / 4
        if min(XR) <= x <= max(XR):
            pts.append((x, y))
    return sorted(set(pts), reverse=True)[:2]


@figure("a1-08-radius-lines", size=(4.25, 3.6), aspect="auto", alt=ALT)
def radius_lines(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"L/L_\odot", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[-4, -2, 0, 2, 4, 6],
           yticklabels=[r"10^{-4}", r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}"], grid=False, over=(0.2, 0.15))
    for r in RADII:
        ends = clip(r)
        c.path([f(*p) for p in ends], color="muted", width=style.CONSTR)
        lab = {0.001: "0.001", 0.01: "0.01", 0.1: "0.1"}.get(r, str(int(r)))
        lo = min(ends, key=lambda p: p[1])
        side = abs(lo[0] - XR[1]) < 1e-9
        c.label(f(*lo), rf"{lab}\,R_\odot", pos="right" if side else "above right", size="footnotesize",
                color="muted", gap=2 if side else 1, halo=not side)
    ms = [(math.log10(d["teff"]), d["logl"]) for d in t.dwarfs()]
    c.path([f(*p) for p in ms], color="series1", width=style.VECTOR)
    for p in ms:
        c.point(f(*p), color="series1", r=1.2)
    c.text(f(math.log10(12500), 1.75), "main sequence", pos="left", gap=3, size="footnotesize", halo=True)
    for name, temp, lum, pos in STARS:
        p = f(math.log10(temp), math.log10(lum))
        c.point(p, color="ink", r=1.9)
        c.text(p, name, pos=pos, gap=3, size="footnotesize", halo=True)
