"""A1, Chapter 11, fig:hub-ladder. The rungs of the distance ladder on one scale of distance, from radar in the Solar
System to the fundamental plane of galaxies at 800 Mpc. Each row is one method. The thick bar runs over the middle
90 percent of its distances (5th to 95th percentile) and the thin line from the nearest to the farthest.

The rows: radar of Venus, 1 - a to 1 + a au with a = 0.723 au (data/A1/planet-orbits); the Gaia DR3 parallaxes of
the 230 Cepheids of the Galaxy with parallax at least ten times its error (data/A1/cepheids-gaia, cepheids() of
_a1_11); and the methods of the galaxies of Cosmicflows-4 (tully2023), from the table cf4-methods.csv of
data/A1/cf4-hubble: Cepheids, type Ia supernovae, the tip of the red giant branch, water masers, surface brightness
fluctuations, the Tully-Fisher relation and the fundamental plane. The arrows show which rung fixes the zero point of
which: the astronomical unit is the base line of parallax, the parallaxes calibrate Cepheids, and Cepheids and the
tip of the red giant branch calibrate the supernovae.

The program checks the ranges that the text gives: Cepheids by parallax from 0.71 to 8.8 kpc, Cepheid galaxies to
80 Mpc, supernovae from 4.2 to 488 Mpc, the fundamental plane to 804 Mpc, and the counts of each method.
"""

import math
import os

import numpy as np

from phb.figlib import BACK, figure, style
from phb.figlib import physics as ph

from _a1_11 import ROOT, cepheids, cf4_methods, rows

PC_AU = 206264.806             # au in a parsec
VENUS = {r["planet"]: r for r in rows(os.path.join(ROOT, "data", "A1", "planet-orbits", "extract",
                                                      "planet-orbits.csv"))}["Venus"]["a_au"]
RADAR = (1 - VENUS, 1 + VENUS)  # au, Venus nearest and farthest, on circles
PLX = np.array([r["d"] for r in cepheids()])
CF4 = {r["method"]: r for r in cf4_methods()}
assert len(PLX) == 230 and (round(PLX.min()), round(PLX.max(), -2)) == (710, 8800)
assert [round(RADAR[0], 2), round(RADAR[1], 2)] == [0.28, 1.72]
assert [int(CF4[m]["n"]) for m in ("ceph", "snIa", "trgb", "mas", "sbf", "tf", "fp")] == \
    [69, 1004, 446, 6, 469, 12222, 42223]
assert (CF4["ceph"]["d_max"], CF4["snIa"]["d_min"], CF4["snIa"]["d_max"], CF4["fp"]["d_max"]) == \
    (80.43, 4.23, 488.2, 803.9)


def mpc(m: str) -> tuple:
    """(min, p05, p95, max) of the CF4 method m, in parsecs."""
    r = CF4[m]
    return tuple(1e6 * r[k] for k in ("d_min", "d_p05", "d_p95", "d_max"))


R0, R1 = RADAR[0] / PC_AU, RADAR[1] / PC_AU
P = np.percentile(PLX, [5, 95])
# (name, (min, p05, p95, max) in pc, colour, the side of the name), from the bottom row to the top
RUNGS = [("radar of Venus", (R0, R0, R1, R1), "series1", "right"),
         ("Gaia parallaxes of Cepheids", (PLX.min(), P[0], P[1], PLX.max()), "series1", "left"),
         ("Cepheids", mpc("ceph"), "series1", "left"),
         ("type Ia supernovae", mpc("snIa"), "series1", "left"),
         ("tip of the red giant branch", mpc("trgb"), "series2", "left"),
         ("water masers", mpc("mas"), "series2", "left"),
         ("surface brightness fluctuations", mpc("sbf"), "series2", "left"),
         ("Tully-Fisher relation", mpc("tf"), "series2", "left"),
         ("fundamental plane", mpc("fp"), "series2", "left")]
STEP, BAR = 0.25, 0.045
XR, YR = (-6.5, 9.5), (-0.5, len(RUNGS) - 0.3)
# (from row, at pc, to row, at pc): the zero point of the upper rung comes from the lower one
ARROWS = [(0, R1, 1, PLX.min()), (1, PLX.max(), 2, 5e4), (2, 2.5e7, 3, 2.5e7), (4, 8e6, 3, 8e6)]

ALT = ("A chart of distance on a logarithmic scale, from a millionth of a parsec to a billion parsecs, with nine "
       "horizontal bars stacked like the rungs of a ladder. At the bottom left a short bar, radar of Venus, covers "
       "0.3 to 1.7 astronomical units. Above it the Gaia parallaxes of Cepheids cover 0.7 to 9 kiloparsecs. Then "
       "come Cepheids in other galaxies, to 80 megaparsecs, and type Ia supernovae, from 4 to 490 megaparsecs. "
       "Arrows lead from each of these rungs to the next. Five more bars above, the tip of the red giant branch, "
       "water masers, surface brightness fluctuations, the Tully-Fisher relation and the fundamental plane, reach "
       "from under a megaparsec to 800 megaparsecs. Dashed lines mark 1 astronomical unit, 1 kiloparsec and 1 "
       "megaparsec.")


@figure("a1-11-ladder", size=(4.25, 2.8), aspect="auto", alt=ALT)
def plot(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 4.0, STEP * (YR[1] - YR[0])))
    ticks = [-6, -3, 0, 3, 6, 9]
    f.axes("", "", xticks=ticks, xticklabels=[rf"10^{{{t}}}" for t in ticks], yticks=[], grid=False,
           over=(0.12, 0.0))
    c.label(f(XR[1], YR[0]) + (0.12, 0), r"d\ (\mathrm{pc})", pos="below right", gap=3, size="footnotesize")
    for name, x in (("1 au", math.log10(1 / PC_AU)), ("1 kpc", 3.0), ("1 Mpc", 6.0)):
        c.path([f(x, YR[0]), f(x, YR[1])], color="light", width=style.GRID, dash="dashed", layer=BACK)
        c.text(f(x, YR[1]), name, pos="above", gap=2, size="footnotesize")
    for j, (name, (lo, p5, p95, hi), col, side) in enumerate(RUNGS):
        a, b = f(math.log10(lo), j), f(math.log10(hi), j)
        c.path([a, b], color=col, width=style.CTRL)
        q0, q1 = f(math.log10(p5), j), f(math.log10(p95), j)
        c.rounded_rect(q0[0], q0[1] - BAR, max(q1[0], q0[0] + 0.03), q1[1] + BAR, r=0.02, color=col,
                       width=style.CTRL, fill=col)
        if side == "left":
            c.text(a, name, pos="left", gap=3, size="footnotesize")
        else:
            c.text(b, name, pos="right", gap=3, size="footnotesize")
    for j0, x0, j1, x1 in ARROWS:
        p0, p1 = f(math.log10(x0), j0), f(math.log10(x1), j1)
        s = 1 if j1 > j0 else -1
        c.arrow(p0 + (0, s * 1.4 * BAR), p1 - (0, s * 1.4 * BAR), color="ink", width=style.CTRL)
    k = f(-6.2, 7.6)
    c.arrow(k, k + (0.3, 0), color="ink", width=style.CTRL)
    c.text(k + (0.36, 0), "calibrates", pos="right", gap=0, size="footnotesize")

