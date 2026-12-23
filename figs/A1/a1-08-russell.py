"""A1, Chapter 8, fig:hrd-russell. The diagram in the manner of Russell (1914): absolute magnitude M_V against
spectral class. Filled dots: the stars of the 10 parsec sample (Reyle et al. 2021) with a V magnitude and a type
from O to M; the brown dwarfs (L, T, Y) and the white dwarfs (types D), whose spectral types do not fit the scale of
O to M, are left out. Hollow circles: the bright stars, Orion and the Big Dipper of Hipparcos (van Leeuwen 2007),
with their Hipparcos types, without Dubhe (see fig:hrd-luminosity-classes). Both from data/A1/nearby-stars;
M_V = V - 5 log10(d / 10 pc) with d = 1/parallax.

The program checks what the text reads from the figure: of the near stars, most are M dwarfs fainter than M_V = 8,
and 95 percent of the near stars (226 of 237) lie within 2 mag of the line of the mean dwarfs of Pecaut and
Mamajek (2013), so the near stars make one band; the bright stars spread far above it, up to M_V = -7.2 (Alnilam).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (5.0, 67.0), (20.5, -9.5)
BOX = (0.0, 0.0, 4.2, 3.3)


def placed(r: dict):
    sp = t.spectral(str(r["sptype"]).removeprefix("sd").removeprefix("d"))
    if sp is None or sp[1] is None or r["vmag"] == "" or r["plx_mas"] == "":
        return None
    return t.class_x(sp[0], sp[1]), t.absolute(r["vmag"], r["plx_mas"])


NEAR = [p for r in t.nearby() if t.kind(r) in ("AK", "M") and (p := placed(r)) is not None]
SEEN = {}
for g in ("bright", "orion", "dipper"):
    for r in t.hipparcos(g):
        if r["name"] not in SEEN and r["name"] != "Dubhe" and (p := placed(r)) is not None:
            SEEN[r["name"]] = p
BRIGHT = list(SEEN.values())
MS = [(t.class_x(d["spt"][0], float(d["spt"][1:-1])), d["mv"]) for d in t.dwarfs()]


def ms_at(x: float) -> float:
    for (x0, y0), (x1, y1) in zip(MS, MS[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return MS[-1][1]


M_FAINT = sum(1 for x, y in NEAR if x >= 60 and y > 8)
assert M_FAINT > len(NEAR) / 2, (M_FAINT, len(NEAR))
assert sum(abs(y - ms_at(x)) < 2 for x, y in NEAR) >= 0.95 * len(NEAR)
assert -7.5 < min(y for _, y in BRIGHT) < -7

ALT = ("A graph of absolute magnitude, from 20.5 at the bottom to minus 9.5 at the top, against spectral class from "
       "O at the left to M at the right. Filled blue dots for the stars within 10 parsecs form one narrow band that "
       "falls from Vega near magnitude 0.6 at class A down to magnitude 19.6 at late M, crowded at M with "
       "magnitudes from 8 to 19.6. Hollow amber circles for the brightest stars of the sky sit partly on the "
       "upper end of this band and partly far above it, at magnitudes 0 to minus 7, from class O to M. "
       "A solid dark line, the mean main sequence, runs along the middle of the band of dots.")


@figure("a1-08-russell", size=(4.25, 3.5), aspect="auto", alt=ALT)
def russell(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes("", r"M_V", "", "", xticks=[10, 20, 30, 40, 50, 60], xticklabels=["B", "A", "F", "G", "K", "M"],
           yticks=[-5, 0, 5, 10, 15, 20], over=(0.2, 0.15))
    for x, y in NEAR:
        c.point(f(x, y), color="series1", r=1.5)
    for x, y in BRIGHT:
        c.point(f(x, y), color="series2", r=2.0, hollow=True)
    c.path([f(x, y) for x, y in MS if XR[0] <= x <= XR[1] and YR[1] <= y <= YR[0]], color="ink",
           width=style.VECTOR)
    c.text(f(30.0, 11.0), "main sequence", pos="right", gap=0, size="footnotesize", halo=True)
    c.text(f(50.0, -3.0), "giants", pos="right", gap=2, size="footnotesize", halo=True)
    for k, (words, col, hollow) in enumerate((("within 10 pc", "series1", False),
                                              ("the brightest in the sky", "series2", True))):
        p = f(8.0, 13.5 + 2.0 * k)
        c.point(p, color=col, r=2.0 if hollow else 1.5, hollow=hollow)
        c.text(p, words, pos="right", gap=4, size="footnotesize")
