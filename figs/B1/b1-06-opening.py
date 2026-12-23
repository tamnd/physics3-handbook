"""B1, Chapter 6, fig:cok-opening, the opening. Three model eggs of 60 g cut in half after 3, 6 and 9 minutes in water
at 100 °C, from 4 °C: spheres of radius R = 2.43 cm with D = 1.5e-7 m^2/s (_b1_06, sec:cok-egg). The shaded layer is
the part above 63 °C, from the series of eq:cok-sphere-series; the dashed circle is the edge of the yolk at 0.70 R.
The number under each egg is the temperature at its centre. The asserts check the radius, tau = 398 s and the
centre temperatures 6, 27 and 51 °C."""

import math

from phb.figlib import figure

from _b1_06 import YOLK, radius, sphere, tau

M, T0, TW, TSET = 60.0, 4.0, 100.0, 63.0
R = 100 * radius(M)
TAU = tau(M)
assert round(R, 2) == 2.43 and round(TAU) == 398
MINUTES = (3, 6, 9)


def temp(rf, s):
    return TW + (T0 - TW) * sphere(rf, s)


def r_set(s):
    """r / R where the temperature is TSET; 0 when the centre is above it."""
    if temp(0.0, s) >= TSET:
        return 0.0
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if temp(mid, s) < TSET:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


CENTRE = [temp(0.0, 60 * m / TAU) for m in MINUTES]
assert [round(t) for t in CENTRE] == [6, 27, 51]
RSET = [r_set(60 * m / TAU) for m in MINUTES]
assert [round(r, 2) for r in RSET] == [0.79, 0.63, 0.41]


def disc(r, n=144):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


ALT = ("Three circles of the same size side by side, the halves of three eggs after 3, 6 and 9 minutes. In each, a "
       "shaded ring along the edge marks the part above 63 °C, and a dashed circle inside marks the edge of the yolk. "
       "After 3 minutes the ring is thin, about a fifth of the radius. After 6 minutes it has passed inside the "
       "dashed circle. After 9 minutes it covers more than half of the radius. Under the eggs, the temperature at the "
       "centre is 6 °C, 27 °C and 51 °C.")


@figure("b1-06-opening", size=(5.3, 2.0), panels=3, alt=ALT)
def opening(a, b, c):
    for cv, m, tc, rs in zip((a, b, c), MINUTES, CENTRE, RSET):
        cv.region(disc(R), color="accent", k=0.55)
        cv.region(disc(rs * R), color="white", k=0.0)
        cv.circle((0, 0), R, color="ink", width=1.0)
        cv.circle((0, 0), YOLK * R, color="ink", width=0.6, dash="dashed")
        cv.point((0, 0), r=1.4)
        cv.label((0, -R), rf"T_\mathrm{{c}} = \text{{{tc:.0f} °C}}", pos="below", gap=4)
        cv.caption = f"{m} min"
        cv.view(-1.05 * R, 1.05 * R, -1.45 * R, 1.05 * R)
