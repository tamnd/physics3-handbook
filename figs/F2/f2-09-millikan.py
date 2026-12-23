"""F2, Chapter 9, fig:lsq-millikan. Millikan's readings for sodium, 1916, in two stages (sec:lsq-millikan).

Real data, data/Q1/millikan1916 read by _f2_09. (a) The first stage: for each line of mercury the square roots of the
deflections D against the potentials P (MI_FIRST: x = P, y = sqrt(D)), as dots, and its unweighted least-squares line
extended to sqrt(D) = 0, where it crosses at the stopping reading MI_PS (a hollow dot); each set is labelled by its
wavelength in angstrom, MI_NAMES. (b) The second stage: MI_PS against MI_NU14 with bars of MI_UPS (smaller than the
dots) and the weighted line MI_W. (c) The residuals MI_NRES_W in units of MI_UPS, with a dashed zero line. The asserts
check the numbers of the caption and that every point is in its frame.
"""

import math

from _f2_09 import MI_FIRST, MI_NAMES, MI_NPTS, MI_NRES_W, MI_NU14, MI_PS, MI_UPS, MI_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert MI_NAMES == [5461, 4339, 4047, 3650, 3126, 2535] and MI_NPTS == [4, 4, 5, 5, 5, 5]
assert (f"{MI_NU14[0]:.2f}", f"{MI_NU14[-1]:.2f}") == ("5.49", "11.83")
assert (f"{min(MI_NRES_W):.1f}", f"{max(MI_NRES_W):.1f}") == ("-2.3", "1.3")
assert all(abs(f.A + f.B * p) < 1e-12 for f, p in zip(MI_FIRST, MI_PS))
assert max(MI_UPS) < 0.035
PR, DR = (-3.0, 1.0), (0, 12)
assert all(PR[0] < x < PR[1] for f in MI_FIRST for x in f.x) and max(max(f.y) for f in MI_FIRST) < DR[1] - 0.8
assert all(PR[0] < p < PR[1] for p in MI_PS)
NR, VR = (5, 12.5), (-3.0, 2.0)
# where each name goes, clear of the other lines and names; 3650 sits higher, above 3126 and right of 4047
POS = {5461: ("above", 3), 4339: ("above left", 3), 4047: ("above left", 3), 3650: ("above", 14), 3126: ("above", 3),
       2535: ("above right", 3)}
NU = (r"\nu\ (10^{14}\,\mathrm{Hz})")

ALT = ("Three panels of Millikan's readings for sodium. (a) The square root of the deflection D, in mm^1/2, from 0 "
       "to 12, against the potential P in V, from -3 to 1. Six sets of four or five dots, each labelled by its "
       "wavelength, 5461, 4339, 4047, 3650, 3126 and 2535, from left to right. Each set falls steeply to the right, "
       "and its straight line is extended down to the axis, where a hollow dot marks the crossing: at about -2.03, "
       "-1.46, -1.29, -0.89, -0.33 and +0.60 V. (b) The stopping reading P_s in V, from -2.5 to 1, against the "
       "frequency nu in units of 10^14 Hz, from 5 to 12.5. Six dots, from -2.03 V at 5.49 to +0.60 V at 11.83, lie "
       "on a straight rising line; their bars are smaller than the dots. (c) The residuals of (b) in units of their "
       "uncertainties, from -3 to 2, against the same frequencies, with a dashed line at 0. The six dots are at "
       "+0.78, -0.73, -2.33, +1.33, +0.13 and -0.01.")


def first(c):
    f = ph.Frame(c, PR, DR, box=(0, 0, 2.4, 1.9))
    f.axes("P", r"\sqrt{D}", "V", "mm^{1/2}", xticks=(-3, -2, -1, 0, 1), yticks=(0, 5, 10), grid=False, over=0.12)
    for fit, p, name in zip(MI_FIRST, MI_PS, MI_NAMES):
        x0 = min(fit.x)
        c.segment(f(x0, fit.at(x0)), f(p, 0), color="accent", width=style.VECTOR)
        for x, y in zip(fit.x, fit.y):
            f.point(x, y, color="ink", r=1.5)
        f.point(p, 0, color="accent", hollow=True, r=2.0)
        top = max(fit.y)
        pos, gap = POS[name]
        c.label(f(fit.x[fit.y.index(top)], top), str(name), pos=pos, gap=gap)


def second(c):
    f = ph.Frame(c, NR, (-2.5, 1.0), box=(0, 0, 1.6, 1.9))
    f.axes("", r"P_\mathrm{s}", "", "V", xticks=(6, 8, 10, 12), yticks=(-2, -1, 0, 1), grid=False,
           over=0.12)
    f.curve(MI_W.at, NR[0], NR[1], color="accent", width=style.VECTOR)
    f.errorbars(MI_NU14, MI_PS, yerr=MI_UPS, color="ink", r=1.8, cap=3.0)
    c.label(f(sum(NR) / 2, -2.5), NU, pos="below", gap=14)    # the x name below the ticks: the panel is narrow


def third(c):
    f = ph.Frame(c, NR, VR, box=(0, 0, 1.6, 1.9))
    f.axes("", "d/u", "", "", xticks=(6, 8, 10, 12), yticks=(-3, -2, -1, 0, 1, 2), grid=False,
           over=0.12)
    c.segment(f(NR[0], 0), f(NR[1], 0), color="muted", width=style.CTRL, dash="dashed")
    for x, v in zip(MI_NU14, MI_NRES_W):
        f.point(x, v, color="accent", r=2.0)
    c.label(f(sum(NR) / 2, VR[0]), NU, pos="below", gap=14)


@figure("f2-09-millikan", size=(5.3, 2.3), panels=3, share=False, ratios=(1.9, 1, 1), alt=ALT)
def millikan(a, b, c):
    first(a)
    second(b)
    third(c)
    assert all(VR[0] < v < VR[1] for v in MI_NRES_W) and math.isfinite(MI_W.B)
