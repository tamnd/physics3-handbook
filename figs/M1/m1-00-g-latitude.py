"""M1, front matter, fig:m1-g-latitude. The acceleration of free fall at sea level as a function of latitude.

The curve is the normal gravity of the WGS 84 ellipsoid, the formula of Somigliana:
g(phi) = g_e (1 + k sin^2 phi) / sqrt(1 - e^2 sin^2 phi), with g_e = 9.7803253359 m/s², k = 0.00193185265241 and
e^2 = 0.00669437999013 (NIMA TR8350.2, 2000). The program checks the value at the pole, g_p = 9.8321849378 m/s², and
marks the latitude where the curve meets g_n = 9.80665 m/s², and three cities of the volume.
"""

import math

from phb.figlib import FULL, figure

GE, K, E2, GP, GN = 9.7803253359, 0.00193185265241, 0.00669437999013, 9.8321849378, 9.80665


def g(deg):
    s2 = math.sin(math.radians(deg)) ** 2
    return GE * (1 + K * s2) / math.sqrt(1 - E2 * s2)


assert abs(g(90) - GP) < 1e-9
lo, hi = 0.0, 90.0
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if g(mid) < GN else (lo, mid)
PHI_N = lo
assert 45.0 < PHI_N < 45.6
CITIES = [("Ho Chi Minh City", 10.78), ("Hanoi", 21.03), ("Paris", 48.85)]

ALT = ("A graph of the acceleration of free fall at sea level against latitude, from 0 to 90 degrees. The curve "
       "rises from 9.780 metres per second squared at the equator to 9.832 at the poles, like the square of the "
       "sine of the latitude. A dashed line marks the standard value 9.80665, which the curve meets near 45 "
       "degrees. Ho Chi Minh City, Hanoi and Paris are marked on the curve.")

SX, SY, Y0 = 0.06, 100.0, 9.775     # canvas units: 1 degree is 0.06, 0.01 m/s² is 1


@figure("m1-00-g-latitude", size=(FULL, 2.6), aspect="auto", alt=ALT)
def latitude(c):
    P = lambda d, v: (d * SX, (v - Y0) * SY)
    c.axes(0, 90 * SX, 0, (9.835 - Y0) * SY, xlabel=r"\text{latitude} / {}^\circ", ylabel=r"g / (\mathrm{m/s^2})",
           xticks=[d * SX for d in range(0, 91, 15)], yticks=[(v - Y0) * SY for v in (9.78, 9.79, 9.80, 9.81, 9.82, 9.83)],
           xticklabels=[str(d) for d in range(0, 91, 15)], yticklabels=["9.78", "9.79", "9.80", "9.81", "9.82", "9.83"],
           grid=True)
    c.curve([P(d / 4, g(d / 4)) for d in range(0, 361)], color="accent")
    c.segment(P(0, GN), P(90, GN), color="muted", dash="dashed", width=0.6)
    c.label(P(90, GN), r"g_\mathrm{n}", pos="right", color="muted")
    c.point(P(PHI_N, GN), color="muted")
    for name, d in CITIES:
        c.point(P(d, g(d)), color="ink")
        c.text(P(d, g(d)), name, pos="below right" if name == "Ho Chi Minh City" else "above left", size="small")
