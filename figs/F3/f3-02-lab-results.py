"""F3, Chapter 2, fig:ser-lab-results. The simulated readings of @lab:ser-big-swing against the exact period.

The five times of three periods at each amplitude are those of the table of the lab. Their means over 3 and standard
deviations over 3 sqrt(5) give T = 1.9081(12), 1.9169(17), 1.9639(12), 2.0436(8) and 2.1619(14) s (asserted to the
digits of the table). A weighted fit of T = T0 + B theta0^2 to the three smallest amplitudes gives T0 = 1.9036(11) s,
B = 0.1233(36) s, B/T0 = 0.0648 and g = 9.805 m/s^2 (asserted). With T0 = 1.9036 s the exact period
T0/AGM(1, cos(theta0/2)) is 1.9072, 1.9182, 1.9633, 2.0429 and 2.1653 s and the series T0(1 + theta0^2/16) is 1.9072,
1.9181, 1.9616, 2.0341 and 2.1355 s (asserted). (a) T against theta0 with the exact period (solid), the series
(dashed) and T0 (accent); the timing bars, 1 to 2 ms, are smaller than the dots. (b) The measured minus the exact
period, +0.9, -1.3, +0.6, +0.7 and -3.4 ms from the printed values (asserted; +0.8, -1.3, +0.7, +0.7 and -3.5 from
the unrounded ones), with the timing bars; the grey band is +-(dT/dtheta0) 2 degrees, 1.5 ms at 10, 6 ms at 40 and
15 ms at 80 degrees (asserted), from the slope of the exact curve at every angle.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TIMES = {10: (5.721, 5.733, 5.733, 5.717, 5.717), 20: (5.746, 5.758, 5.754, 5.763, 5.733),
         40: (5.904, 5.888, 5.896, 5.888, 5.883), 60: (6.133, 6.138, 6.125, 6.125, 6.133),
         80: (6.487, 6.479, 6.500, 6.487, 6.475)}
TH = np.array(sorted(TIMES), dtype=float)
T = np.array([np.mean(TIMES[k]) / 3 for k in TIMES])
DT = np.array([np.std(TIMES[k], ddof=1) / (3 * math.sqrt(5)) for k in TIMES])
assert np.allclose(np.round(T, 4), (1.9081, 1.9169, 1.9639, 2.0436, 2.1619), atol=1e-9)
assert np.allclose(np.round(DT, 4), (0.0012, 0.0017, 0.0012, 0.0008, 0.0014), atol=1e-9)

# the weighted fit of T = T0 + B theta0^2 to the printed T and u(T) at 10, 20 and 40 degrees; chi^2 is 1.44 for the
# printed values and 1.31 for the unrounded ones, where B is 0.1234
A = np.vstack([np.ones(3), np.radians(TH[:3]) ** 2]).T
TP, DTP = np.round(T[:3], 4), np.round(DT[:3], 4)
W = np.diag(DTP ** -2)
COV = np.linalg.inv(A.T @ W @ A)
FIT = COV @ A.T @ W @ TP
CHI2 = float(((A @ FIT - TP) / DTP) @ ((A @ FIT - TP) / DTP))
assert round(FIT[0], 4) == 1.9036 and round(math.sqrt(COV[0, 0]), 4) == 0.0011
assert round(FIT[1], 4) == 0.1233 and round(math.sqrt(COV[1, 1]), 4) == 0.0036 and 1.25 < CHI2 < 1.45
assert round(FIT[1] / FIT[0], 4) == 0.0648 and round(4 * math.pi ** 2 * 0.900 / FIT[0] ** 2, 3) == 9.805
T0 = 1.9036                                     # s, as the text prints it


def agm(a, b):
    while abs(a - b) > 1e-15:
        a, b = 0.5 * (a + b), math.sqrt(a * b)
    return a


def exact(deg):
    return T0 / agm(1.0, math.cos(math.radians(deg) / 2))


def series(deg):
    return T0 * (1 + math.radians(deg) ** 2 / 16)


def band(deg):
    """The change of the exact period for a change of 2 degrees in the release angle (s)."""
    return (exact(deg + 1e-3) - exact(deg - 1e-3)) / 2e-3 * 2.0


EX = np.array([exact(t) for t in TH])
assert np.allclose(np.round(EX, 4), (1.9072, 1.9182, 1.9633, 2.0429, 2.1653), atol=1e-9)
assert np.allclose(np.round([series(t) for t in TH], 4), (1.9072, 1.9181, 1.9616, 2.0341, 2.1355), atol=1e-9)
DIFF = 1000 * (np.round(T, 4) - np.round(EX, 4))                # the differences of the printed values, as the text
assert np.allclose(DIFF, (0.9, -1.3, 0.6, 0.7, -3.4), atol=1e-9)
assert np.allclose(np.round(1000 * (T - EX), 1), (0.8, -1.3, 0.7, 0.7, -3.5), atol=1e-9)   # unrounded
assert round(1000 * band(10), 1) == 1.5 and round(1000 * band(40)) == 6 and round(1000 * band(80)) == 15

ALT = ("Simulated readings, two graphs. (a) The period T, in seconds from 1.88 to 2.26, against the amplitude theta 0 "
       "from 0 to 90 degrees. A horizontal line in the accent colour marks T0 = 1.9036 s. A solid curve, the exact "
       "period, rises from T0 ever faster to 2.25 s at 90 degrees; a dashed curve, the series T0 times 1 plus theta 0 "
       "squared over 16, follows it to 40 degrees and then falls below it, to 2.14 s at 80 degrees. The five measured "
       "points, at 10, 20, 40, 60 and 80 degrees, lie on the solid curve; their error bars are smaller than the dots. "
       "(b) The measured period minus the exact period, in milliseconds from minus 18 to 18, against theta 0. A grey "
       "band, from the uncertainty of 2 degrees in the release angle, widens from 0 at 0 degrees to about 15 "
       "milliseconds each way at 80 degrees. The five points, plus 0.9, minus 1.3, plus 0.6, plus 0.7 and minus 3.4 "
       "milliseconds, with error bars of 1 to 2 milliseconds, lie near the zero line, well inside the band.")


@figure("f3-02-lab-results", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0, 90), (1.88, 2.26), box=(0, 0, 3.2, 2.4))
    f.axes("\\theta_0", "T", "^\\circ", "s", xticks=[0, 20, 40, 60, 80], yticks=[1.9, 2.0, 2.1, 2.2], over=0.25)
    a.segment(f(0, T0), f(90, T0), color="accent", width=style.VECTOR)
    a.label(f(90, T0), "T_0", pos="above left", color="accent", gap=2)
    f.curve(exact, 0, 90, color="ink", width=style.CURVE)
    f.curve(series, 0, 90, color="ink", width=style.VECTOR, dash="dashed")
    f.errorbars(TH, T, yerr=DT, cap=0, r=2.0)
    a.text(f(52, exact(52)), "exact", pos="above left", size="footnotesize", gap=3)
    a.label(f(66, series(66)), "T_0(1 + \\theta_0^2/16)", pos="below right", gap=6)
    a.text(f(2, 2.24), "simulated readings", pos="right", size="footnotesize", gap=0)
    a.caption = "the period"

    g = ph.Frame(b, (0, 90), (-18, 18), box=(0, 0, 2.6, 2.4))
    g.axes("\\theta_0", "T - T_\\mathrm{exact}", "^\\circ", "ms", xticks=[0, 20, 40, 60, 80],
           yticks=[-15, -10, -5, 0, 5, 10, 15], over=0.25)
    xs = np.linspace(0, 90, 91)
    w = np.array([1000 * band(t) for t in xs])
    b.region(np.vstack([g.pts(xs, w), g.pts(xs[::-1], -w[::-1])]), color="ink", k=0.86)
    b.segment(g(0, 0), g(90, 0), color="ink", width=style.VECTOR)
    g.errorbars(TH, DIFF, yerr=1000 * DT, cap=2.0, r=2.0)
    b.label(g(66, 1000 * band(66)), "\\pm 2^\\circ", pos="above left", color="mutedtext", gap=2)
    b.caption = "measured minus exact"
