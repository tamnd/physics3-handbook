"""F1, Chapter 4, fig:dan-kepler. The periods of the eight planets and of the four large moons of Jupiter against the
semi-major axes of their orbits (data/F1/nasa-planets), on log-log axes, in km and days. The lines are the fits by
least squares to the logarithms, of slope 1.498 and 1.5002. The line of the planets is drawn again, dashed, at the sizes
of the orbits of the moons, where it lies under the line of the moons.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_04 import M_ICPT, M_SLOPE, MOON_NAMES, MOONS, P_ICPT, P_SLOPE, PLANET_NAMES, PLANETS

XR, YR = (1e5, 1e10), (0.01, 1e5)          # km, days
NAMED = {"Mercury": "below right", "Earth": "below right", "Jupiter": "below right", "Neptune": "below right",
         "Io": "above left", "Callisto": "above left"}


def line(icpt, slope, a_km):
    """The fitted period in days at a in km."""
    return 10 ** (icpt + slope * math.log10(a_km * 1e3)) / 86400


ALT = ("A graph on log axes of the period in days, from 0.01 to 10 to the 5 up, against the size of the orbit in "
       "kilometres, from 10 to the 5 to 10 to the 10 across. Eight dots in the accent, from Mercury to Neptune, "
       "lie on a straight line in the accent marked planets, slope 3/2. Four black dots, from Io to Callisto, "
       "lie on a black line of the same slope at the left, marked moons of Jupiter at its right end. Under the "
       "line of the moons, over the same sizes of orbit, a dashed line in the accent continues the planet line, "
       "parallel to the line of the moons and below it.")


@figure("f1-04-kepler", size=(FULL, 2.9), alt=ALT)
def kepler(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.3), logx=True, logy=True)
    xt, xl = log_ticks(5, 10)
    yt, yl = log_ticks(-2, 5)
    f.axes(xlabel="a (km)", ylabel="T (days)", xticks=xt, yticks=yt, xticklabels=xl, yticklabels=yl)
    c.path([f(5e7, line(P_ICPT, P_SLOPE, 5e7)), f(6e9, line(P_ICPT, P_SLOPE, 6e9))], color="accent", width=1.0)
    c.path([f(2.5e5, line(P_ICPT, P_SLOPE, 2.5e5)), f(2.5e6, line(P_ICPT, P_SLOPE, 2.5e6))], color="accent",
           width=0.8, dash="dashed")
    c.path([f(2.5e5, line(M_ICPT, M_SLOPE, 2.5e5)), f(2.5e6, line(M_ICPT, M_SLOPE, 2.5e6))], color="ink", width=1.0)
    for name, (a, t) in zip(PLANET_NAMES, PLANETS):
        f.mark(a / 1e3, t / 86400, color="accent", r=2.0)
        if name in NAMED:
            c.text(f(a / 1e3, t / 86400), name, pos=NAMED[name], gap=4)
    for name, (a, t) in zip(MOON_NAMES, MOONS):
        f.mark(a / 1e3, t / 86400, color="ink", r=2.0)
        if name in NAMED:
            c.text(f(a / 1e3, t / 86400), name, pos=NAMED[name], gap=4)
    c.text(f(2e8, line(P_ICPT, P_SLOPE, 2e8)), "planets, slope 3/2", pos="above left", gap=8, color="accent")
    c.text(f(2.5e6, line(M_ICPT, M_SLOPE, 2.5e6)), "moons of Jupiter", pos="right", gap=4)
