"""F4, Chapter 9, fig:lgd-precession. The turn of an orbit plane by the bulge of the Earth, eq:lgd-precession.

(a) A sketch in the orthographic view (view() of _f4_09b) from latitude 15 degrees: the Earth as an ellipse with its
flattening drawn 40 times too large (1/298.26 x 40, so the polar radius is 0.866 of the equatorial one), its axis,
its equator (thin) and a circular orbit of radius 1.6 Earth radii at the inclination i = 50 degrees (accent; dashed
where it runs behind the Earth). The ascending node is marked Omega, and an arrow along the equator shows its drift
to the west, as for every orbit with i < 90 degrees. (b) The rate dOmega/dt = -(3/2) n J2 (R/a)^2 cos(i) in degrees
a day against i from 0 to 180 degrees, with GM = 3.986004e14 m^3/s^2, R = 6378.137 km and J2 = 1.0826e-3, for
circular orbits 800 km up (accent; the factor (3/2) n J2 (R/a)^2 is 6.589 degrees a day, asserted) and 400 km up
(dashed, 8.053). The thin line is 0.98565 degrees a day, one turn in a year of 365.2422 days; the 800 km orbit meets
it at i = 98.60 degrees (dot, asserted).
"""

import math

import numpy as np
from _f4_09b import view

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GM, R, J2 = 3.986004e14, 6378.137e3, 1.0826e-3


def factor(h):
    a = R + h
    n = math.sqrt(GM / a ** 3)
    return math.degrees(1.5 * n * J2 * (R / a) ** 2) * 86400


K8, K4 = factor(800e3), factor(400e3)
SUN = 360 / 365.2422
I_SUN = math.degrees(math.acos(-SUN / K8))
assert round(K8, 3) == 6.589 and round(K4, 3) == 8.053 and round(SUN, 5) == 0.98565 and round(I_SUN, 2) == 98.60
INC = np.linspace(0, 180, 361)

FLAT = 40 / 298.26
assert round(1 - FLAT, 3) == 0.866
D, U, V = view(15.0, -20.0)
I0, OM = math.radians(50), math.radians(-60)
NODE = np.array([math.cos(OM), math.sin(OM), 0.0])
PERP = np.array([-math.sin(OM) * math.cos(I0), math.cos(OM) * math.cos(I0), math.sin(I0)])

ALT = ("(a) A flattened Earth with its axis and equator, and a tilted circular orbit round it, highlighted, dashed "
       "where it passes behind; the point where the orbit crosses the equator going north is marked Omega, and an "
       "arrow along the equator shows that point drifting west. (b) The turning rate of the orbit plane in degrees a "
       "day against the inclination from 0 to 180 degrees: two curves shaped like minus cosine, from about -6.6 "
       "(800 km, highlighted) and -8.1 (400 km, dashed) at 0 degrees through zero at 90 degrees to the same values "
       "with a plus sign at 180. A thin level line at 0.98565 meets the 800 km curve at 98.60 degrees, marked by "
       "a dot.")


def flat(p):
    return float(p @ U), float(p @ V)


@figure("f4-09-precession", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def precession(a, b):
    f = ph.Frame(a, (-1.9, 1.9), (-1.7, 1.9), box=(0, 0, 1.8, 1.7))
    t = np.linspace(0, 2 * math.pi, 241)
    # the outline of the flattened Earth seen from 15 degrees: the ellipse of half-axes 1 and the apparent polar
    # radius (cos^2 15 (1 - FLAT)^2 + sin^2 15)^(1/2)
    pol = math.sqrt((math.cos(math.radians(15)) * (1 - FLAT)) ** 2 + math.sin(math.radians(15)) ** 2)
    a.path([f(math.cos(s), pol * math.sin(s)) for s in t], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    back = math.atan2(-D[1], -D[0])
    eq = [np.array([math.cos(back + s), math.sin(back + s), 0.0]) for s in t]
    a.path([f(*flat(p)) for p in eq if p @ D >= 0], color="ink", width=style.CONSTR)
    top = flat(np.array([0, 0, 1 - FLAT]))
    a.path([f(top[0], top[1]), f(top[0], top[1] + 0.55)], color="ink", width=style.CTRL, arrow="->")
    orbit = [1.6 * (math.cos(s) * NODE + math.sin(s) * PERP) for s in t]

    def hidden(p):
        x, y = flat(p)
        return p @ D < 0 and x * x + (y / pol) ** 2 < 1

    run, dash = [], None
    for p in orbit:
        h = hidden(p)
        if dash is not None and h != dash:
            a.path([f(*q) for q in run], color="accent", width=style.CURVE, dash="dashed" if dash else "solid")
            run = run[-1:]
        run.append(flat(p))
        dash = h
    a.path([f(*q) for q in run], color="accent", width=style.CURVE, dash="dashed" if dash else "solid")
    nx, ny = flat(1.6 * NODE)
    a.point(f(nx, ny), color="ink", r=1.7)
    a.label(f(nx, ny), "\\Omega", pos="below", gap=3)
    w = [np.array([math.cos(OM - s), math.sin(OM - s), 0.0]) * 1.6 for s in np.linspace(0.12, 0.6, 30)]
    a.path([f(*flat(p)) for p in w], color="ink", width=style.CTRL, arrow="->")
    a.caption = "the orbit and its node"

    g = ph.Frame(b, (0, 180), (-9, 9), box=(0, 0, 2.0, 1.6))
    g.axes("i", "\\dot\\Omega", "{}^\\circ", "{}^\\circ/\\mathrm{day}", xticks=[0, 90, 180], yticks=[-8, -4, 0, 4, 8],
           grid=False)
    b.path([g(0, 0), g(180, 0)], color="light", width=style.GRID)
    b.path([g(0, SUN), g(180, SUN)], color="ink", width=style.CONSTR)
    g.curve((INC, -K4 * np.cos(np.radians(INC))), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((INC, -K8 * np.cos(np.radians(INC))), color="accent", width=style.CURVE)
    b.point(g(I_SUN, SUN), color="ink", r=1.7)
    b.label(g(I_SUN, SUN), "98.60^\\circ", pos="below right", size="small", gap=3, halo=True)
    b.label(g(150, -K8 * math.cos(math.radians(150))), "800\\,\\mathrm{km}", pos="below right", size="small", gap=2)
    b.label(g(130, -K4 * math.cos(math.radians(130))), "400\\,\\mathrm{km}", pos="above left", size="small", gap=2)
    b.caption = "the rate against the tilt"
