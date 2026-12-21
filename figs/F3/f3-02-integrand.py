"""F3, Chapter 2, fig:ser-integrand. The integrand of @eq:ser-period-integral and its mean, T/T0.

1/sqrt(1 - kappa^2 sin^2 phi) for phi from 0 to pi/2, with kappa = sin(theta0/2) = 0.2588, 0.7071 and 0.9659 for
theta0 = 30, 90 and 150 degrees (asserted); the three curves are solid, thinner for a smaller amplitude. They start at
1 and end at 1/cos(theta0/2) = 1.0353, 1.4142 and 3.8637 (asserted). The mean of each curve over the interval, by
Gauss-Legendre quadrature with 64 points, is the ratio T/T0: 1.017409, 1.180341 and 1.762204, the same as 1/AGM(1,
cos(theta0/2)) of @eq:ser-period-agm (asserted). The means are the accent lines, labelled 1.017, 1.180 and 1.762.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

AMPS = (30.0, 90.0, 150.0)
WIDTHS = (0.6, 0.9, style.CURVE)
LABEL_AT = ((0.95, "below"), (1.12, "above left"), (1.27, "above left"))
HALF_PI = math.pi / 2


def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def integrand(kappa, phi):
    return 1 / np.sqrt(1 - kappa ** 2 * np.sin(phi) ** 2)


XG, WG = np.polynomial.legendre.leggauss(64)
PHIG = HALF_PI * (XG + 1) / 2

KAPPAS = [math.sin(math.radians(a) / 2) for a in AMPS]
MEANS = [float(np.sum(WG * integrand(k, PHIG)) / 2) for k in KAPPAS]
assert [round(k, 4) for k in KAPPAS] == [0.2588, 0.7071, 0.9659]
assert [round(float(integrand(k, HALF_PI)), 4) for k in KAPPAS] == [1.0353, 1.4142, 3.8637]
assert [round(m, 6) for m in MEANS] == [1.017409, 1.180341, 1.762204]
for a, m in zip(AMPS, MEANS, strict=True):
    assert abs(m - 1 / agm(1.0, math.cos(math.radians(a) / 2))) < 1e-9

ALT = ("A graph against phi from 0 to pi over 2 of the integrand 1 over the root of 1 minus kappa squared sin squared "
       "phi, for the amplitudes 30, 90 and 150 degrees. All three curves start at 1 and rise to the right. The curve "
       "for 30 degrees stays nearly flat and ends at 1.04; the curve for 90 degrees ends at 1.41; the curve for 150 "
       "degrees stays low for a while and then rises steeply to 3.86. A horizontal line across each curve marks its "
       "mean, the ratio T over T 0: 1.017, 1.180 and 1.762.")


@figure("f3-02-integrand", size=(4.5, 2.9), alt=ALT)
def integrand_fig(c):
    f = ph.Frame(c, (0, HALF_PI), (0.7, 4.0), box=(0, 0, 3.6, 2.8))
    f.axes("\\varphi", "", xticks=[0, HALF_PI / 4, HALF_PI / 2, 3 * HALF_PI / 4, HALF_PI],
           xticklabels=["0", "", "\\pi/4", "", "\\pi/2"], yticks=[1, 2, 3, 4], over=(0.45, 0.25))
    for a, k, m, w, (x, pos) in zip(AMPS, KAPPAS, MEANS, WIDTHS, LABEL_AT, strict=True):
        c.segment(f(0, m), f(HALF_PI, m), color="accent", width=style.VECTOR)
        c.label(f(HALF_PI, m), f"{m:.3f}", pos="right", color="accent", gap=3)
        f.curve(lambda p, k=k: integrand(k, p), 0, HALF_PI, color="ink", width=w)
        c.label(f(x, integrand(k, x)), f"\\theta_0 = {a:.0f}^\\circ", pos=pos, gap=3)
