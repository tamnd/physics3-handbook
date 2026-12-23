"""A1, Chapter 10, fig:mwy-wheel. Three ways a disk could turn, all at 230 km/s at the Sun (8.2 kpc): a solid wheel,
the planets around a point mass, and the Milky Way.

Schematic curves, from 0 to 25 kpc. A solid wheel turns as one body, v = V0 R / R0, so its speed grows with R; it is
drawn to 400 km/s, at 14.3 kpc. Orbits around a point mass (as the planets around the Sun) have v = V0 (R0 / R)^(1/2),
drawn from 400 km/s, at 2.7 kpc; at 25 kpc this gives 132 km/s. The Milky Way, the accent curve, rises in the inner few
kiloparsecs and then stays flat, v = 230 km/s (1 - exp(-R / 1.5 kpc)) / (1 - exp(-R0 / 1.5 kpc)), the shape of the
model of fig:mwy-exr-hi scaled to give 230 km/s at R0. A disk of stars and gas that turns as a solid wheel would keep
its spiral arms; the Milky Way turns differentially, faster in angle near the centre, like the planets, but not with
their falling speeds.
"""

import math

from _a1_10 import R0, V0
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

VMAX = 400.0
R_WHEEL = R0 * VMAX / V0
R_KEP = R0 * (V0 / VMAX) ** 2
K = 1 - math.exp(-R0 / 1.5)


def wheel(r):
    return V0 * r / R0


def kepler(r):
    return V0 * math.sqrt(R0 / r)


def flat(r):
    return V0 * (1 - math.exp(-r / 1.5)) / K


assert abs(wheel(R0) - V0) < 1e-9 and abs(kepler(R0) - V0) < 1e-9 and abs(flat(R0) - V0) < 1e-9
assert round(R_WHEEL, 1) == 14.3 and round(R_KEP, 1) == 2.7 and round(kepler(25)) == 132 and round(flat(25)) == 231

ALT = ("A sketch of three rotation curves, the speed from 0 to 400 kilometres per second against the distance from "
       "the centre from 0 to 25 kiloparsecs, all passing through 230 kilometres per second at the Sun, at 8.2 "
       "kiloparsecs. A straight line from the origin, for a solid wheel, climbs to 400 at 14 kiloparsecs. A dashed "
       "curve for a point mass, as the planets around the Sun, falls from 400 at 3 kiloparsecs to 132 at 25. The "
       "curve of the Milky Way rises steeply in the first few kiloparsecs and then stays flat at 230 out to 25 "
       "kiloparsecs.")


@figure("a1-10-wheel", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def wheel_curves(c):
    f = ph.Frame(c, (0, 26), (0, 400), box=(0.0, 0.0, 3.4, 2.1))
    f.axes("R", "v", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 100, 200, 300, 400],
           over=(0.12, 0.12))
    f.curve(wheel, 0, R_WHEEL, color="ink", width=style.CURVE)
    f.curve(kepler, R_KEP, 25.5, color="ink", width=style.CURVE, dash="dashed")
    f.curve(flat, 0, 25.5, color="accent", width=style.CURVE)
    c.point(f(R0, V0), color="ink", hollow=True, r=2.6)
    c.text(f(9.3, 196), "Sun", pos="below", gap=0)
    c.text(f(12.5, wheel(12.5)), "solid wheel", pos="left", gap=5)
    c.text(f(19, kepler(19)), "point mass", pos="above right", gap=2)
    c.text(f(19, flat(19)), "Milky Way", pos="above", gap=3, color="accent")
