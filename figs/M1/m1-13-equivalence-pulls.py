"""M1, Chapter 13, fig:equivalence-pulls. The analysis of lab:equivalence-tests (data/M1/equivalence-tests).
(a) The bound on |eta| (|eta| + 2 sigma for a measured eta) against the year, 1922 to 2022, on a log scale, with the
straight line fitted to log10 of the bound by least squares with equal weights: the slope is -0.0513 +- 0.0070 a
year, 0.51 +- 0.07 orders of magnitude a decade. (b) The pull eta/sigma of the five tests that measured eta, with
the band from -2 to 2."""

import csv
import math
import os

from phb.figlib import FULL, figure, style, tint

from _m1_13 import DATA, Frame, lstsq

ALT = ("Two graphs. Left: the bound on the size of eta against the year from 1922 to 2022, on a logarithmic scale "
       "from ten to the minus 8 to ten to the minus 15, with seven points and a straight line fitted to them that "
       "falls by about half an order of magnitude each decade. The point of 1972 lies well below the line, and the "
       "points of 2008 and 2012 above it. Right: the pull, eta over sigma, of the five tests that measured eta, "
       "shown as points with the year; a shaded band runs from minus 2 to 2, and all five points lie in it, between "
       "minus 0.6 and 1.3.")

SHORT = {"eotvos1922": "1922", "roll1964": "1964", "braginsky1972": "1972", "schlamminger2008": "2008",
         "williams2012": "2012", "touboul2017": "2017", "touboul2022": "2022"}


def rows():
    path = os.path.join(DATA, "equivalence-tests", "extract", "tests.csv")
    with open(path) as f:
        return list(csv.DictReader(f))


DATA_ROWS = [r for r in rows() if int(r["year"]) >= 1900]
BOUNDS = [(int(r["year"]), float(r["bound"]) if r["bound"] else abs(float(r["eta"])) + 2 * float(r["sigma"]))
          for r in DATA_ROWS]
PULLS = [(int(r["year"]), float(r["eta"]) / float(r["sigma"])) for r in DATA_ROWS if r["eta"]]
(C0, SLOPE), (_, SLOPE_S) = lstsq([[1.0, y] for y, _ in BOUNDS], [math.log10(b) for _, b in BOUNDS])
assert len(BOUNDS) == 7 and abs(SLOPE + 0.0513) < 0.00005 and abs(SLOPE_S - 0.0070) < 0.00005
RES = [math.log10(b) - (C0 + SLOPE * y) for y, b in BOUNDS]
assert [round(r, 2) for r in RES] == [0.23, 0.20, -0.95, 0.53, 0.67, -0.17, -0.51], RES
assert [round(p, 2) for _, p in PULLS] == [1.3, 0.17, -0.62, -0.08, -0.56]


@figure("m1-13-equivalence-pulls", size=(FULL, 2.4), panels=2, ratios=(1.4, 1), share=False, alt=ALT)
def pulls(a, b):
    f = Frame(a, (1910, 2030), (-16, -7), (0.0, 0.0, 4.6, 3.0))
    yt = [-15, -13, -11, -9, -7]
    f.axes(xlabel="\\text{year}", ylabel="\\text{bound on }|\\eta|", xticks=[1920, 1950, 1980, 2010], xat=-16,
           yat=1910, yticks=yt, yticklabels=[f"10^{{{k}}}" for k in yt])
    a.path([f(1915, C0 + SLOPE * 1915), f(2028, C0 + SLOPE * 2028)], color="ink", width=style.CTRL, dash="dashed")
    for (y, bd), r in zip(BOUNDS, DATA_ROWS):
        a.point(f(y, math.log10(bd)), color="accent", r=2.2)
    for key, pos in (("braginsky1972", "below"), ("schlamminger2008", "above left"), ("williams2012", "above right")):
        y, bd = next((yy, bb) for (yy, bb), r in zip(BOUNDS, DATA_ROWS) if r["key"] == key)
        a.label(f(y, math.log10(bd)), SHORT[key], pos=pos, size="footnotesize", gap=3)
    a.caption = "the bound against the year"
    g = Frame(b, (1955, 2030), (-3, 3), (0.0, 0.0, 3.0, 3.0))
    g.axes(xlabel="\\text{year}", ylabel="\\eta/\\sigma", xticks=[1960, 1990, 2020], yticks=[-3, -2, -1, 0, 1, 2, 3],
           xat=-3, yat=1955, grid=False)
    b.path([g(1955, -2), g(2030, -2), g(2030, 2), g(1955, 2)], color=None, closed=True, fill=tint("accent", 0.88),
           layer=0)
    b.path([g(1955, 0), g(2030, 0)], color="muted", width=style.CONSTR)
    for y, p in PULLS:
        b.point(g(y, p), color="accent", r=2.2)
    b.caption = "the pulls"
