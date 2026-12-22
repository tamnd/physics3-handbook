"""F2, Chapter 6, fig:prp-lab-results. The simulated readings of the tree-height lab (_f2_06.LAB_TH and LAB, from
random.Random(20261306)); nothing here was measured.

(a) The five simulated sightings at each distance, 8, 15 and 40 m, as dots against the distance (spread sideways by
1.3 m so that equal readings stay apart), with the mean angle as a short line. (b) The three heights
H = h_e + d tan(theta) with error bars of +-u_c against the distance: 16.80 m at 8 m, 16.59 m at 15 m and 16.33 m at
40 m; the true height of the simulation, 16.50 m, is a dashed line. (c) The contributions u_i(H) at each distance as
grouped bars: the eye height h_e, the distance d and the angle theta. The asserts check the numbers of the caption.
"""

from _f2_06 import LAB, LAB_D, LAB_TH, TOP_TRUE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

COLS = ("series1", "series2", "series3")
NAMES = (r"h_\mathrm{e}", "d", r"\theta")
assert LAB_D == (8.0, 15.0, 40.0) and all(len(t) == 5 for t in LAB_TH) and TOP_TRUE == 16.5
assert [f"{r['H']:.2f}" for r in LAB] == ["16.80", "16.59", "16.33"]
assert all(abs(r["th"] - sum(t) / 5) < 1e-12 for r, t in zip(LAB, LAB_TH, strict=True))
assert all(abs(r["H"] - TOP_TRUE) < 2.2 * r["u"] for r in LAB)
assert max(max(r["parts"]) for r in LAB) < 0.3 and min(min(t) for t in LAB_TH) > 15 and max(max(t) for t in LAB_TH) < 65

ALT = ("Three panels of simulated data. (a) Angles theta in degrees, from 0 to 70, against the distance d in m from "
       "0 to 45: five dots near 62 degrees at 8 m, five near 45 degrees at 15 m and five near 20 degrees at 40 m, "
       "each group with a short line at its mean. (b) Heights H in m, from 15.6 to 17.4, against d: dots with error "
       "bars at 16.80 at 8 m, 16.59 at 15 m and 16.33 at 40 m, and a dashed level line at 16.50 labelled true. The "
       "bar at 40 m is the longest. (c) Grouped bars of u_i(H) in m, from 0 to 0.3, at 8, 15 and 40 m, three bars "
       "each for h_e, d and theta: h_e is 0.02 at each distance; d falls from 0.055 to 0.011; theta is 0.158, 0.139 "
       "and 0.268.")


def sightings(c):
    f = ph.Frame(c, (0, 45), (0, 70), box=(0, 0, 1.45, 1.9))
    f.axes("d", r"\theta", "m", r"{}^\circ", xticks=(0, 20, 40), yticks=(0, 20, 40, 60), grid=False, over=0.1)
    for d, ths, r in zip(LAB_D, LAB_TH, LAB, strict=True):
        for k, t in enumerate(ths):
            c.point(f(d + 1.3 * (k - 2), t), color="muted", r=1.2)
        c.segment(f(d - 4, r["th"]), f(d + 4, r["th"]), color="ink", width=style.CURVE)
    c.label(f(45, 40), r"\text{simulated}", pos="left", gap=0, size="footnotesize")


def heights(c):
    y0, y1 = 15.6, 17.4
    f = ph.Frame(c, (0, 45), (y0, y1), box=(0, 0, 1.45, 1.9))
    yt = (15.6, 16.0, 16.4, 16.8, 17.2)
    f.axes("d", "H", "m", "m", xticks=(0, 20, 40), yticks=yt, yticklabels=[f"{y:.1f}" for y in yt], grid=False,
           over=0.1)
    c.segment(f(0, TOP_TRUE), f(45, TOP_TRUE), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0, TOP_TRUE), r"\text{true}", pos="below right", color="ink", gap=3, size="footnotesize")
    f.errorbars(list(LAB_D), [r["H"] for r in LAB], yerr=[r["u"] for r in LAB], color="ink", r=1.8)
    for r, side in zip(LAB, ("above right", "above right", "left"), strict=True):
        c.label(f(r["d"], r["H"]), f"{r['H']:.2f}", pos=side, gap=4, size="footnotesize")


def parts(c):
    f = ph.Frame(c, (0, 3), (0, 0.3), box=(0, 0, 1.45, 1.9))
    f.axes("", r"u_i(H)", "", "m", xticks=(0.5, 1.5, 2.5), xticklabels=[f"{d:.0f}\\ \\mathrm{{m}}" for d in LAB_D],
           yticks=(0, 0.1, 0.2, 0.3), grid=False, over=(0.0, 0.1))
    w = 0.24
    for i, r in enumerate(LAB):
        for j, v in enumerate(r["parts"]):
            x = i + 0.5 + (j - 1) * w
            c.polygon([f(x - w / 2, 0), f(x + w / 2, 0), f(x + w / 2, v), f(x - w / 2, v)], color=COLS[j],
                      width=style.CTRL, fill=COLS[j])
    for j, lab in enumerate(NAMES):
        c.label(f(1.3, 0.25 - 0.035 * j), lab, pos="right", color=COLS[j], gap=0, size="footnotesize")


@figure("f2-06-lab-results", size=(FULL, 2.5), panels=3, alt=ALT)
def lab_results(a, b, c):
    sightings(a)
    heights(b)
    parts(c)
