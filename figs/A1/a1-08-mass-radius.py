"""A1, Chapter 8, fig:hrd-mass-radius. Radius against mass, both on log scales, for the 190 stars of the detached
eclipsing binaries of Torres, Andersen and Gimenez (2010) (data/A1/eclipsing-binaries). Each star has its error bars in
both coordinates, sigma_log = sigma / (x ln 10). Filled dots: the 180 stars of the main sequence (log g >= 3.5 and not
pre-main-sequence, binaries() of _a1_08); hollow circles: the 4 stars of low gravity and the 6 contracting stars. The
cross is the Sun. The labels name the extremes quoted in sec:hrd-binary-masses: CM Dra B (0.214 M_sun, 0.240 R_sun),
V3903 Sgr A (27.27 M_sun, 8.09 R_sun) and the two giants of OGLE 051019 (about 3.2 M_sun, 20 and 26 R_sun). The labels
of CM Dra and V3903 Sgr A sit in empty parts of the graph, with short leaders to their dots.

The program checks the slope of log R against log M for the stars of the main sequence, 0.67, and the median errors of
the mass and of the radius, 1.0 and 1.1 percent.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

S = t.binaries()
MS = [r for r in S if r["ms"]]
OFF = [r for r in S if not r["ms"]]
assert len(S) == 190 and len(MS) == 180 and len(OFF) == 10
SLOPE = t.lsq([math.log10(r["mass"]) for r in MS], [math.log10(r["radius"]) for r in MS])
assert abs(SLOPE[0] - 0.671) < 0.002
assert abs(np.median([r["mass_error"] / r["mass"] for r in S]) - 0.010) < 0.001
assert abs(np.median([r["radius_error"] / r["radius"] for r in S]) - 0.011) < 0.001
LN10 = math.log(10)
MT = [0.2, 0.5, 1, 2, 5, 10, 20]
RT = [0.2, 0.5, 1, 2, 5, 10, 20]

ALT = ("A graph of radius against mass, both in solar units on log scales, the mass from 0.2 to 30 and the radius "
       "from 0.2 to 30. The filled dots of the main sequence form a narrow band rising from 0.24 solar radii at 0.21 "
       "solar masses, the stars of CM Draconis, to 8 solar radii at 27 solar masses, V3903 Sagittarii A. The radius "
       "grows a little more slowly than the mass. The Sun, a cross at 1 and 1, lies in the band. A few hollow circles "
       "lie above the band: the two giants of OGLE 051019 at about 3 solar masses and 20 to 26 solar radii, and some "
       "stars still contracting. Most error bars are smaller than the dots.")


def lg(x: float) -> float:
    return math.log10(x)


@figure("a1-08-mass-radius", size=(4.25, 3.4), aspect="auto", alt=ALT)
def mass_radius(c):
    f = ph.Frame(c, (lg(0.15), lg(35)), (lg(0.15), lg(35)), box=(0.0, 0.0, 3.6, 3.0))
    f.axes(r"M/M_\odot", r"R/R_\odot", "", "", xticks=[lg(x) for x in MT], xticklabels=[str(x) for x in MT],
           yticks=[lg(x) for x in RT], yticklabels=[str(x) for x in RT], grid=False, over=(0.2, 0.15))
    for group, hollow, col in ((MS, False, "series1"), (OFF, True, "series2")):
        xs = [lg(r["mass"]) for r in group]
        ys = [lg(r["radius"]) for r in group]
        f.errorbars(xs, ys, yerr=[r["radius_error"] / (r["radius"] * LN10) for r in group],
                    xerr=[r["mass_error"] / (r["mass"] * LN10) for r in group], color=col, r=1.3, cap=1.5,
                    hollow=hollow)
    p = f(0, 0)
    c.path([p + (-0.07, 0), p + (0.07, 0)], color="ink", width=style.VECTOR)
    c.path([p + (0, -0.07), p + (0, 0.07)], color="ink", width=style.VECTOR)
    c.text(p, "Sun", pos="below right", gap=4, size="footnotesize", halo=True)
    # each name sits in an empty part of the graph, at (mass, radius) of the label, with a short leader to its dot
    named = {("CM Dra", "B"): ("CM Dra", "right", (0.30, 0.19)),
             ("V3903 Sgr", "A"): ("V3903 Sgr A", "above", (20.0, 15.0)),
             ("OGLE 051019", "A"): ("OGLE 051019", "left", None)}
    assert all(any((r["system"], r["component"]) == k for r in S) for k in named)
    for r in S:
        key = (r["system"], r["component"])
        if key in named:
            lab, pos, at = named[key]
            p = f(lg(r["mass"]), lg(r["radius"]))
            if at is None:
                c.text(p, lab, pos=pos, gap=4, size="footnotesize", halo=True)
                continue
            q = f(lg(at[0]), lg(at[1]))
            u = (q - p) / np.hypot(*(q - p))
            c.path([p + 0.05 * u, q], color="ink", width=style.CTRL)
            c.text(q, lab, pos=pos, gap=1.5, size="footnotesize", halo=True)
