"""A1, Chapter 8, fig:hrd-luminosity-classes. Absolute magnitude M_V against spectral type for the bright stars,
Orion and the Big Dipper of data/A1/nearby-stars (Hipparcos, van Leeuwen 2007), by luminosity class: V (and IV-V),
IV, III, II and I (Ia, Iab, Ib). M_V = V - 5 log10(d / 10 pc) with d = 1/parallax and no correction for dust; the
bars span the parallax plus and minus its standard error where they are longer than the mark. The spectral type is
the one of the Hipparcos catalogue; stars with no luminosity class (Sirius, Capella, Meissa, Alioth) are left out,
and so is Dubhe, whose type F7V comp is that of a composite spectrum: its colour B-V = 1.07 (hoffleit1991) is that
of a K star, not of an F dwarf.
The line is the main sequence of Pecaut and Mamajek (2013), M_V of the mean dwarfs, and the cross the Sun (G2 V,
M_V = 4.81, ex:dst-sun-absolute).

The program checks the order of the text: at a given spectral type, class I lies above III and III above V: every
supergiant is brighter than M_V = -4, every star of class V lies within 1.6 mag of the line of the mean dwarfs, and
the giants of class III of types G and K (Arcturus, Aldebaran, Pollux) lie between M_V = -1 and +1.5.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (5.0, 65.0), (9.0, -9.5)
BOX = (0.0, 0.0, 4.0, 3.2)
SEEN = set()
STARS = []
for group in ("bright", "orion", "dipper"):
    for r in t.hipparcos(group):
        if r["name"] == "Dubhe":
            continue
        if r["name"] in SEEN:
            continue
        SEEN.add(r["name"])
        sp = t.spectral(r["sptype"])
        if sp is None or sp[1] is None or sp[2] is None:
            continue
        r["x"] = t.class_x(sp[0], sp[1])
        r["lc"] = t.lum_group(sp[2])
        r["mv"] = t.absolute(r["vmag"], r["plx_mas"])
        STARS.append(r)

MARK = {"V": ("series1", False, 1.6), "IV": ("series1", True, 1.8), "III": ("series2", False, 1.8),
        "II": ("series2", True, 2.0), "I": ("series4", False, 2.2)}
NAMES = {"Rigel": "left", "Deneb": "right", "Betelgeuse": "above left", "Arcturus": "above left",
         "Aldebaran": "right", "Vega": "below left", "Spica": "below left", "Canopus": "right"}
MS = [(t.class_x(d["spt"][0], float(d["spt"][1:-1])), d["mv"]) for d in t.dwarfs()]


def ms_at(x: float) -> float:
    for (x0, y0), (x1, y1) in zip(MS, MS[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    raise ValueError(x)


assert {r["name"] for r in STARS} >= {"Rigel", "Deneb", "Betelgeuse", "Arcturus", "Vega"}
assert all(r["mv"] < -4 for r in STARS if r["lc"] == "I")
assert all(abs(r["mv"] - ms_at(r["x"])) < 1.6 for r in STARS if r["lc"] == "V")
assert all(-1 < r["mv"] < 1.5 for r in STARS if r["lc"] == "III" and r["x"] >= 40)

ALT = ("A graph of absolute magnitude, from 9 at the bottom to minus 9.5 at the top, against spectral type from O5 at "
       "the left to M5 at the right. A blue line, the main sequence, falls from magnitude minus 5 at O5 to about 10 "
       "at M2. Filled blue dots for class V stars such as Vega and Spica sit on the line. Amber dots for the giants "
       "of class III sit above the line: Arcturus and Aldebaran near magnitude minus 0.5 at K2 and K5, where the "
       "line is at 6 to 7. Purple dots for the supergiants of class I sit at the top, between minus 5 and minus 9: "
       "Rigel at B8, Deneb at A2, Canopus at F0 and Betelgeuse at M2. A cross marks the Sun on the line at G2.")


@figure("a1-08-luminosity-classes", size=(4.25, 3.5), aspect="auto", alt=ALT)
def luminosity_classes(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes("", r"M_V", "", "", xticks=[10, 20, 30, 40, 50, 60], xticklabels=["B0", "A0", "F0", "G0", "K0", "M0"],
           yticks=[-8, -4, 0, 4, 8], over=(0.2, 0.15))
    c.path([f(x, y) for x, y in MS if XR[0] <= x <= XR[1] and YR[1] <= y <= YR[0]], color="series1",
           width=style.VECTOR)
    for r in STARS:
        col, hollow, rad = MARK[r["lc"]]
        mid = (r["x"], r["mv"])
        hi = t.absolute(r["vmag"], r["plx_mas"] + r["e_plx_mas"])
        lo = t.absolute(r["vmag"], r["plx_mas"] - r["e_plx_mas"])
        if abs(f(r["x"], hi)[1] - f(r["x"], lo)[1]) > 0.08:
            t.bar(c, f(r["x"], lo), f(r["x"], hi), color=col)
        c.point(f(*mid), color=col, r=rad, hollow=hollow)
        if r["name"] in NAMES:
            c.text(f(*mid), r["name"], pos=NAMES[r["name"]], gap=3.5, size="footnotesize", halo=True)
    sun = f(t.class_x("G", 2), t.M_V_SUN)
    c.path([sun + (-0.06, -0.06), sun + (0.06, 0.06)], color="ink", width=style.VECTOR)
    c.path([sun + (-0.06, 0.06), sun + (0.06, -0.06)], color="ink", width=style.VECTOR)
    c.text(sun, "Sun", pos="below left", gap=3, size="footnotesize")
    for k, (lc, words) in enumerate((("I", "I, supergiants"), ("II", "II, bright giants"), ("III", "III, giants"),
                                     ("IV", "IV, subgiants"), ("V", "V, main sequence"))):
        col, hollow, rad = MARK[lc]
        p = f(7.0, 3.6 + 1.25 * k)
        c.point(p, color=col, r=rad, hollow=hollow)
        c.text(p, words, pos="right", gap=4, size="footnotesize")
