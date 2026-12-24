"""A1, Chapter 11, fig:hub-h0-history. The Hubble constant as it was measured from 1927 to 2023, each value from the
abstract or the page of its paper (data/A1/h0-2022). The dots are values from the distance ladder, the squares from
the cosmic microwave background with a model of the universe (Chapter 12). (a) All 14 values on a logarithmic
scale, from Lemaitre's 625 and Hubble's 500 down to the 50 to 100 of the 1970s. (b) Since 1995, with error bars:
the bands are the Planck value of 2018, 67.4 +- 0.5, and the SH0ES value of 2022, 73.04 +- 1.04 (riess2022).

The program checks the numbers of the text: 14 values, 12 from the ladder and 2 from the background, the first 625
and the last 74.6, the gap of 5.64 km/s/Mpc between SH0ES and Planck, 4.9 times the error of the difference, and
0.175 mag as 5 log10 of their ratio.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import h0_values

H = h0_values()
LAD = [r for r in H if r["kind"] == "ladder"]
CMB = [r for r in H if r["kind"] == "cmb"]
PL = next(r for r in H if r["ref"] == "planck2020")
SH = next(r for r in H if r["ref"] == "riess2022")
assert (len(H), len(LAD), len(CMB), H[0]["h0"], H[-1]["h0"]) == (14, 12, 2, 625, 74.6)
GAP = SH["h0"] - PL["h0"]
assert round(GAP, 2) == 5.64 and round(GAP / math.hypot(SH["err"], PL["err"]), 1) == 4.9
assert round(5 * math.log10(SH["h0"] / PL["h0"]), 3) == 0.175


def err(r) -> float:
    return 0.0 if r["err"] == "" else float(r["err"])


def mark(c, p, kind: str):
    """A dot for the ladder, a square for the background."""
    if kind == "ladder":
        c.point(p, color="series1", r=1.9)
    else:
        s = 0.03
        c.polygon([p + (-s, -s), p + (s, -s), p + (s, s), p + (-s, s)], fill="series2", color="series2",
                  width=style.CTRL)


ALT = ("Two graphs of the Hubble constant against the year. (a) From 1920 to 2030 on a logarithmic scale from 40 to "
       "800: two dots near 600 in 1927 and 1929 and one at 560 in 1931, then a drop to 75 in 1958, values of 50 and "
       "100 in the late 1970s, and a cluster between 67 and 75 after 2000. (b) From 1995 to 2025, from 60 to 80, "
       "with error bars: a lower band at 67.4 for Planck and an upper band at 73 for SH0ES. The two squares from the "
       "cosmic background, 2013 and 2018, sit in the lower band; the ladder dots of 2011, 2016, 2022 and 2023 sit "
       "in the upper band, and the value of 2019, 69.8, lies between them.")


@figure("a1-11-h0-history", size=(4.25, 2.4), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, (1920, 2030), (math.log10(40), math.log10(800)), box=(0.0, 0.0, 1.7, 2.0))
    ticks = [50, 100, 200, 500]
    f.axes("", "H_0", "", "km/s/Mpc", xticks=[1920, 1960, 2000], yticks=[math.log10(t) for t in ticks],
           yticklabels=[str(t) for t in ticks], grid=False, over=(0.1, 0.1))
    for r in H:
        mark(c, f(r["year"], math.log10(r["h0"])), r["kind"])
    c.text(f(1920, math.log10(800)) + (0.0, 0.25), "(a)", pos="right", gap=0, size="footnotesize")

    g = ph.Frame(c, (1995, 2025), (60, 80), box=(2.35, 0.0, 4.05, 2.0))
    g.axes("", "", "", "", xticks=[2000, 2010, 2020], yticks=[60, 65, 70, 75, 80], grid=False, over=(0.1, 0.1))
    for r, col in ((PL, "series2"), (SH, "series1")):
        lo, hi = r["h0"] - err(r), r["h0"] + err(r)
        c.region([g(1995, lo), g(2025, lo), g(2025, hi), g(1995, hi)], color=col, k=0.8)
    for r in H:
        if r["year"] < 1995:
            continue
        g.errorbars([r["year"]], [r["h0"]], yerr=[err(r)], color="ink", r=0.0, cap=2.0)
        mark(c, g(r["year"], r["h0"]), r["kind"])
    c.text(g(1995, 80) + (0.0, 0.25), "(b)", pos="right", gap=0, size="footnotesize")
    c.text(g(1997, PL["h0"]), "Planck", pos="right", gap=0, size="footnotesize")
    c.text(g(1997, SH["h0"]), "SH0ES", pos="right", gap=0, size="footnotesize")
    c.point(g(2005.5, 63.4), color="series1", r=1.9)
    c.text(g(2007, 63.4), "distance ladder", pos="right", gap=0, size="footnotesize")
    mark(c, g(2005.5, 61.4), "cmb")
    c.text(g(2007, 61.4), "microwave background", pos="right", gap=0, size="footnotesize")
