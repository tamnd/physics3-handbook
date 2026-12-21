"""F3, Chapter 2, fig:ser-period-series. The series of the period against the exact period, and their errors.

The exact ratio T/T0 is 1/AGM(1, cos(theta0/2)) (@eq:ser-period-agm); s2 = 1 + theta0^2/16 and s4 = s2 +
11 theta0^4/3072 are the series of @eq:ser-period-series, theta0 in radians. The table of the text (10 to 90 degrees)
is asserted, and at 120 degrees the three are 1.3729, 1.2742 and 1.3431, at 170 degrees 2.4394, 1.5502 and 1.8277
(asserted). (a) T/T0 against theta0 from 0 to 180 degrees: exact solid (to 179 degrees), s2 dashed, s4 dash-dot,
T = T0 dotted. (b) The relative error (exact - series)/exact in percent on a log scale from 1e-4 to 100. The curves
cross the 1 percent line (accent) at 73.9 degrees (s2) and 106.0 degrees (s4), and the 0.1 percent line at 42
and 73 degrees (asserted, as the text says). The text's limits of T = T0, 7.2 and 22.8 degrees for 0.1 and 1 percent,
are those of (T - T0)/T0 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph


def exact(deg):
    a, b = np.ones_like(np.asarray(deg, float)), np.cos(np.radians(deg) / 2)
    for _ in range(40):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return 1 / a


def s2(deg):
    return 1 + np.radians(deg) ** 2 / 16


def s4(deg):
    return s2(deg) + 11 * np.radians(deg) ** 4 / 3072


def relerr(s, deg):
    return 100 * (exact(deg) - s(deg)) / exact(deg)


def cross(g, lo, hi):
    """The root of g between lo and hi, by bisection."""
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


TABLE = {10: (1.001907, 1.001904, 1.001907), 30: (1.017409, 1.017135, 1.017404),
         60: (1.073182, 1.068539, 1.072845), 90: (1.180341, 1.154213, 1.176012)}
for d, row in TABLE.items():
    assert [round(float(fn(d)), 6) for fn in (exact, s2, s4)] == list(row)
assert [round(float(fn(120)), 4) for fn in (exact, s2, s4)] == [1.3729, 1.2742, 1.3431]
assert [round(float(fn(170)), 4) for fn in (exact, s2, s4)] == [2.4394, 1.5502, 1.8277]
C2, C4 = cross(lambda d: relerr(s2, d) - 1, 30, 150), cross(lambda d: relerr(s4, d) - 1, 30, 150)
assert round(C2, 1) == 73.9 and round(C4, 1) == 106.0
assert round(cross(lambda d: relerr(s2, d) - 0.1, 10, 150)) == 42
assert round(cross(lambda d: relerr(s4, d) - 0.1, 10, 150)) == 73
assert round(cross(lambda d: exact(d) - 1.001, 1, 90), 1) == 7.2
assert round(cross(lambda d: exact(d) - 1.01, 1, 90), 1) == 22.8
assert float(exact(179)) < 4

DEG = np.linspace(0.5, 179, 358)
DEGS = np.linspace(0, 180, 361)
STYLES = ((s2, "dashed", "\\theta_0^2"), (s4, "dash dot", "\\theta_0^4"))

ALT = ("Two graphs against the amplitude theta 0 from 0 to 180 degrees. (a) The ratio T over T 0. The exact period, "
       "solid, starts at 1, rises slowly, and shoots up near 180 degrees. The series to theta 0 squared, dashed, and "
       "to theta 0 to the fourth, dash-dotted, follow it up to about 60 and 90 degrees and then stay below "
       "it, ending near 1.6 and 2.0. A dotted line at 1 is T = T 0. (b) The relative error of the two series in "
       "percent on a log scale from 10 to the minus 4 up to 100. Both errors rise with the amplitude, the second "
       "series lower than the first. A horizontal line at 1 percent crosses them at 74 and 106 degrees, marked with "
       "dots.")


@figure("f3-02-period-series", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def period_series(a, b):
    xt, xl = [0, 45, 90, 135, 180], ["0", "45^\\circ", "90^\\circ", "135^\\circ", "180^\\circ"]
    f = ph.Frame(a, (0, 180), (0.75, 4.0), box=(0, 0, 2.5, 2.3))
    f.axes("\\theta_0", "T/T_0", xticks=xt, xticklabels=xl, yticks=[1, 2, 3, 4])
    a.segment(f(0, 1), f(180, 1), color="ink", width=style.VECTOR, dash="dotted")
    a.label(f(150, 1), "T = T_0", pos="below", gap=3)
    for s, dash, name in STYLES:
        f.curve(s, 0, 180, color="ink", width=style.VECTOR, dash=dash)
        a.label(f(180, float(s(180))), name, pos="right", gap=3)
    f.curve((DEG, exact(DEG)), color="ink", width=style.CURVE)
    a.text(f(165, float(exact(165))), "exact", pos="left", gap=4)
    a.caption = "the period"

    g = ph.Frame(b, (0, 180), (-4, 2), box=(0, 0, 2.5, 2.3))
    g.axes("\\theta_0", "", xticks=xt, xticklabels=xl, yticks=[-4, -3, -2, -1, 0, 1, 2],
           yticklabels=["10^{-4}", "", "10^{-2}", "", "1", "", "100"])
    b.label(g(0, 2) + (0, 0.25), "(\\%)", pos="right", gap=4)
    for (s, dash, name), (at, pos) in zip(STYLES, ((40, "above left"), (150, "below right")), strict=True):
        ly = np.log10(relerr(s, DEGS[1:]))
        keep = ly >= -4
        g.curve((DEGS[1:][keep], ly[keep]), color="ink", width=style.CURVE, dash=dash)
        b.label(g(at, math.log10(float(relerr(s, at)))), name, pos=pos, gap=3)
    b.segment(g(0, 0), g(180, 0), color="accent", width=style.VECTOR)
    b.label(g(180, 0), "1\\%", pos="right", color="accent", gap=3)
    for x0 in (C2, C4):
        g.point(x0, 0, color="accent", r=2.2)
    b.label(g(C2, 0), "74^\\circ", pos="above left", color="accent", gap=3)
    b.label(g(C4, 0), "106^\\circ", pos="below right", color="accent", gap=3)
    b.caption = "the relative error"
